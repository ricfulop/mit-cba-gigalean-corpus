"""Sync Lean 4 source archives (.tar.gz via GitHub LFS) from GigaLean's pinned catalog."""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import shutil
import subprocess
import tempfile
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REPOS_URL = "https://raw.githubusercontent.com/ricfulop/mit-cba-gigalean/main/api/repos.json"
ROOT_META_NAMES = ("lean-toolchain", "lakefile.toml", "lakefile.lean", "formalization.yaml", "README.md", "LICENSE")


def _utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_repos_catalog(source: str) -> list[dict[str, Any]]:
    p = Path(source)
    if p.exists():
        doc = json.loads(p.read_text(encoding="utf-8"))
    else:
        req = urllib.request.Request(source, headers={"User-Agent": "mit-cba-gigalean-corpus"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            doc = json.loads(resp.read().decode("utf-8"))
    return [r for r in doc.get("repositories", []) if r.get("proof_assistant") == "lean4"]


def _build_one_bundle(
    repo: dict[str, Any],
    bundles_dir: Path,
    prev_entry: dict[str, Any] | None,
    *,
    force: bool = False,
) -> dict[str, Any]:
    full_name = repo["full_name"]
    slug = full_name.replace("/", "__")
    bundle_rel = f"bundles/{slug}.tar.gz"
    bundle_path = bundles_dir / f"{slug}.tar.gz"
    target_sha = repo.get("head_sha") or ""
    branch = repo.get("default_branch") or "main"
    formal_files = int(repo.get("formal_files", 0))
    upstream_kb = int(repo.get("upstream_size_kb", 0))

    if formal_files == 0:
        return {
            "full_name": full_name,
            "head_sha": target_sha,
            "bundle": None,
            "bundle_bytes": 0,
            "lean_files": 0,
            "status": "empty_no_lean",
            "updated_at_utc": _utcnow(),
        }

    # Incremental check: rely on manifest SHA + existence of pointer/bundle file on disk (even with lfs: false).
    if (
        not force
        and prev_entry
        and prev_entry.get("head_sha") == target_sha
        and prev_entry.get("bundle") == bundle_rel
        and bundle_path.exists()
    ):
        rec = dict(prev_entry)
        rec["status"] = "cached_sha_hit"
        return rec

    clone_url = f"https://github.com/{full_name}.git"
    use_blobless = upstream_kb > 200_000 and formal_files < 5_000

    with tempfile.TemporaryDirectory(prefix="gcorpus_") as tmpdir:
        tmp = Path(tmpdir)
        clone_cmd = ["git", "clone", "--depth=1", "--single-branch", "--no-checkout", "--branch", branch]
        if use_blobless:
            clone_cmd.append("--filter=blob:none")
        clone_cmd.extend([clone_url, tmpdir])
        res = subprocess.run(clone_cmd, capture_output=True, text=True, timeout=600)
        if res.returncode != 0:
            raise RuntimeError(f"clone failed for {full_name}: {res.stderr.strip()[:180]}")

        actual_sha = subprocess.check_output(["git", "-C", tmpdir, "rev-parse", "HEAD"], text=True).strip()
        tree_paths = set(
            subprocess.check_output(["git", "-C", tmpdir, "ls-tree", "-r", "--name-only", "HEAD"], text=True).splitlines()
        )
        has_lean = any(p.endswith(".lean") for p in tree_paths)
        pathspecs: list[str] = ["*.lean"] if has_lean else []
        for meta_name in ROOT_META_NAMES:
            if meta_name in tree_paths:
                pathspecs.append(meta_name)

        if not pathspecs:
            return {
                "full_name": full_name,
                "head_sha": actual_sha,
                "bundle": None,
                "bundle_bytes": 0,
                "lean_files": 0,
                "status": "no_matching_files",
                "updated_at_utc": _utcnow(),
            }

        out_tmp = tmp.parent / f"{slug}.{actual_sha[:8]}.tar.gz.tmp"
        arch_cmd = ["git", "-C", tmpdir, "archive", "--format=tar.gz", "-o", str(out_tmp), "HEAD", "--", *pathspecs]
        arch = subprocess.run(arch_cmd, capture_output=True, text=True, timeout=600)
        if arch.returncode != 0 or not out_tmp.exists():
            raise RuntimeError(f"git archive failed for {full_name}: {arch.stderr.strip()[:180]}")

        bundle_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(out_tmp), str(bundle_path))

    size_bytes = bundle_path.stat().st_size
    digest = _sha256(bundle_path)
    return {
        "full_name": full_name,
        "head_sha": actual_sha,
        "bundle": bundle_rel,
        "bundle_bytes": size_bytes,
        "lean_files": formal_files,
        "sha256": digest,
        "status": "updated",
        "updated_at_utc": _utcnow(),
    }


def _render_readme(root: Path, manifest: dict[str, Any]) -> None:
    repos = sorted(manifest.get("repos", {}).values(), key=lambda r: (-int(r.get("lean_files", 0)), r["full_name"]))
    total_lean = sum(int(r.get("lean_files", 0)) for r in repos)
    total_bytes = sum(int(r.get("bundle_bytes", 0)) for r in repos)
    active_bundles = sum(1 for r in repos if r.get("bundle"))
    lines = [
        "# MIT CBA GigaLean Corpus (GitHub LFS Mirror)",
        "",
        "Full Lean 4 source archive (`.lean` files + `lean-toolchain` / `lakefile.*` / `formalization.yaml`) for the repositories indexed by **[MIT CBA GigaLean](https://github.com/ricfulop/mit-cba-gigalean)**.",
        "",
        f"- **Updated UTC:** `{manifest.get('updated_at_utc', '')}`",
        f"- **Mirrored Lean 4 Archives:** `{active_bundles}` active bundles across `{len(repos)}` Lean 4 repositories",
        f"- **Indexed `.lean` Files:** `{total_lean:,}`",
        f"- **Total Compressed LFS Bundle Size:** `{total_bytes / (1024 ** 2):.2f} MiB` (`{total_bytes / (1024 ** 3):.2f} GiB`)",
        f"- **CBA Forgejo Pull-Mirror:** `https://forge.cba.mit.edu/ric.fulop/mit-cba-gigalean-corpus`",
        "",
        "## Quick Usage",
        "",
        "Clone selectively without downloading all bundles upfront:",
        "```bash",
        "GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/ricfulop/mit-cba-gigalean-corpus.git",
        "cd mit-cba-gigalean-corpus",
        "",
        "# Pull one repository bundle on demand or use GigaLeanRLMEnv directly:",
        "git lfs pull --include='bundles/ricfulop__fuzzy-null-cone-gravity.tar.gz'",
        "python3 scripts/unpack_corpus.py --only ricfulop/fuzzy-null-cone-gravity",
        "```",
        "",
        "Or pull everything locally (LAN-fast from CBA Forgejo):",
        "```bash",
        "git clone https://forge.cba.mit.edu/ric.fulop/mit-cba-gigalean-corpus.git",
        "```",
        "",
        "## Bundled Repositories",
        "",
        "| Repository | `.lean` Files | Bundle Size | Pinned Head | Bundle |",
        "|---|---:|---:|---|---|",
    ]
    for r in repos:
        sha8 = (r.get("head_sha") or "")[:8] or "n/a"
        sz_mb = f"{int(r.get('bundle_bytes', 0)) / (1024 ** 2):.2f} MiB" if r.get("bundle") else "—"
        bcell = f"`{r['bundle']}`" if r.get("bundle") else f"`{r.get('status', 'empty')}`"
        lines.append(f"| `{r['full_name']}` | {int(r.get('lean_files', 0)):,} | {sz_mb} | `{sha8}` | {bcell} |")
    lines.append("")
    (root / "README.md").write_text("\n".join(lines), encoding="utf-8")


def _write_state_and_commit(root: Path, manifest: dict[str, Any], message: str, push: bool) -> None:
    manifest["updated_at_utc"] = _utcnow()
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    _render_readme(root, manifest)

    st = subprocess.check_output(["git", "-C", str(root), "status", "--porcelain"], text=True).strip()
    if not st:
        return
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", message], check=True)
    if push:
        subprocess.run(["git", "-C", str(root), "push", "origin", "main"], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build & sync Lean 4 Git LFS archives from GigaLean catalog.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--repos-url", default=DEFAULT_REPOS_URL)
    parser.add_argument("--only", action="append", default=None, help="Sync only named owner/repo.")
    parser.add_argument("--max-repos", type=int, default=0, help="Optional cap on changed repos processed per run.")
    parser.add_argument("--max-workers", type=int, default=4)
    parser.add_argument("--commit-every", type=int, default=15, help="Commit & checkpoint every N updated bundles.")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--push", action="store_true", help="Commit & push updates cleanly in batches.")
    parser.add_argument("--commit", action="store_true", help="Commit updates without pushing.")
    args = parser.parse_args()

    root = args.root.resolve()
    bundles_dir = root / "bundles"
    bundles_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = root / "manifest.json"
    manifest: dict[str, Any] = (
        json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest_path.exists()
        else {"updated_at_utc": _utcnow(), "repos": {}}
    )
    prev_map: dict[str, dict[str, Any]] = manifest.setdefault("repos", {})

    lean_repos = _load_repos_catalog(args.repos_url)
    only_set = set(args.only) if args.only else None
    if only_set:
        lean_repos = [r for r in lean_repos if r["full_name"] in only_set]

    # Process cached hits fast, then sort stale repos smallest-first so early batches finish quickly.
    todo: list[dict[str, Any]] = []
    cached = 0
    for r in lean_repos:
        fn = r["full_name"]
        slug = fn.replace("/", "__")
        prev = prev_map.get(fn)
        bpath = bundles_dir / f"{slug}.tar.gz"
        if (
            not args.force
            and prev
            and prev.get("head_sha") == r.get("head_sha")
            and (int(r.get("formal_files", 0)) == 0 or (prev.get("bundle") and bpath.exists()))
        ):
            cached += 1
        else:
            todo.append(r)

    todo.sort(key=lambda r: (int(r.get("upstream_size_kb", 0)), r["full_name"]))
    if args.max_repos > 0:
        todo = todo[: args.max_repos]

    print(f"Lean4 repos={len(lean_repos)} cached={cached} to_update={len(todo)}", flush=True)
    updated_since_ckpt = 0
    errors: list[str] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.max_workers) as ex:
        futs = {ex.submit(_build_one_bundle, r, bundles_dir, prev_map.get(r["full_name"]), force=args.force): r for r in todo}
        for fut in concurrent.futures.as_completed(futs):
            r = futs[fut]
            fn = r["full_name"]
            try:
                rec = fut.result()
                prev_map[fn] = rec
                updated_since_ckpt += 1
                print(
                    f"  OK {fn}: {rec['status']} ({rec['bundle_bytes'] / 1e6:.2f} MB, {rec['lean_files']:,} files)",
                    flush=True,
                )
                if (args.commit or args.push) and args.commit_every > 0 and updated_since_ckpt >= args.commit_every:
                    _write_state_and_commit(
                        root,
                        manifest,
                        f"chore(corpus): sync {updated_since_ckpt} Lean 4 LFS bundle(s)",
                        push=args.push,
                    )
                    updated_since_ckpt = 0
            except Exception as exc:
                errors.append(f"{fn}: {exc}")
                print(f"  ERR {fn}: {exc}", flush=True)

    # Final checkpoint commit / state write
    if args.commit or args.push:
        _write_state_and_commit(
            root,
            manifest,
            "chore(corpus): update Lean 4 LFS corpus manifest",
            push=args.push,
        )
    else:
        manifest["updated_at_utc"] = _utcnow()
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        _render_readme(root, manifest)

    print(f"FINISHED: updated_batch_leftover={updated_since_ckpt}, errors={len(errors)}")
    if errors:
        print("ERRORS:", errors)


if __name__ == "__main__":
    main()
