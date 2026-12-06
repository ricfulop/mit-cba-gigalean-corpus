"""Unpack bundles/*.tar.gz selectively or in full into unpacked/<owner>/<repo>/."""

from __future__ import annotations

import argparse
import tarfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def unpack_bundle(bundle_path: Path, dest_dir: Path) -> int:
    dest_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    with tarfile.open(bundle_path, "r:gz") as tf:
        tf.extractall(dest_dir, filter="data")
        count = sum(1 for m in tf.getmembers() if m.isfile())
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Unpack MIT CBA GigaLean LFS corpus tarballs.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--only", action="append", default=None, help="Unpack specific owner/repo.")
    parser.add_argument("--dest", type=Path, default=None, help="Destination base dir (default: <root>/unpacked).")
    args = parser.parse_args()

    root = args.root.resolve()
    dest_base = args.dest.resolve() if args.dest else (root / "unpacked")
    only_slugs = {s.replace("/", "__") for s in args.only} if args.only else None

    for bpath in sorted((root / "bundles").glob("*.tar.gz")):
        slug = bpath.name[: -len(".tar.gz")]
        if only_slugs and slug not in only_slugs:
            continue
        if "__" in slug:
            owner, name = slug.split("__", 1)
            target = dest_base / owner / name
        else:
            target = dest_base / slug
        n = unpack_bundle(bpath, target)
        print(f"Unpacked {slug}: {n:,} files -> {target}")


if __name__ == "__main__":
    main()
