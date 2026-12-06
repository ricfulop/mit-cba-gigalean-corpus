# MIT CBA GigaLean Corpus (GitHub LFS Mirror)

Full Lean 4 source archive (`.lean` files + `lean-toolchain` / `lakefile.*` / `formalization.yaml`) for the repositories indexed by **[MIT CBA GigaLean](https://github.com/ricfulop/mit-cba-gigalean)**.

- **Updated UTC:** `2026-12-06T22:08:49Z`
- **Mirrored Lean 4 Archives:** `1` active bundles across `1` Lean 4 repositories
- **Indexed `.lean` Files:** `276`
- **Total Compressed LFS Bundle Size:** `7.93 MiB` (`0.01 GiB`)
- **CBA Forgejo Pull-Mirror:** `https://forge.cba.mit.edu/ric.fulop/mit-cba-gigalean-corpus`

## Quick Usage

Clone selectively without downloading all bundles upfront:
```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/ricfulop/mit-cba-gigalean-corpus.git
cd mit-cba-gigalean-corpus

# Pull one repository bundle on demand or use GigaLeanRLMEnv directly:
git lfs pull --include='bundles/ricfulop__fuzzy-null-cone-gravity.tar.gz'
python3 scripts/unpack_corpus.py --only ricfulop/fuzzy-null-cone-gravity
```

Or pull everything locally (LAN-fast from CBA Forgejo):
```bash
git clone https://forge.cba.mit.edu/ric.fulop/mit-cba-gigalean-corpus.git
```

## Bundled Repositories

| Repository | `.lean` Files | Bundle Size | Pinned Head | Bundle |
|---|---:|---:|---|---|
| `ricfulop/fuzzy-null-cone-gravity` | 276 | 7.93 MiB | `1dcaa9a6` | `bundles/ricfulop__fuzzy-null-cone-gravity.tar.gz` |
