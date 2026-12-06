# MIT CBA GigaLean Corpus (GitHub LFS Mirror)

Full Lean 4 source archive (`.lean` files + `lean-toolchain` / `lakefile.*` / `formalization.yaml`) for the repositories indexed by **[MIT CBA GigaLean](https://github.com/ricfulop/mit-cba-gigalean)**.

- **Updated UTC:** `2026-12-06T22:09:43Z`
- **Mirrored Lean 4 Archives:** `16` active bundles across `16` Lean 4 repositories
- **Indexed `.lean` Files:** `354`
- **Total Compressed LFS Bundle Size:** `8.67 MiB` (`0.01 GiB`)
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
| `google-deepmind/formal-papers-2007` | 20 | 0.11 MiB | `e2df9586` | `bundles/google-deepmind__formal-papers-2007.tar.gz` |
| `google-deepmind/formal-papers-2006` | 15 | 0.17 MiB | `757af3fa` | `bundles/google-deepmind__formal-papers-2006.tar.gz` |
| `google-deepmind/formal-papers-2005` | 13 | 0.16 MiB | `652a0aa3` | `bundles/google-deepmind__formal-papers-2005.tar.gz` |
| `google-deepmind/formal-papers-2004` | 12 | 0.12 MiB | `7e49e8b8` | `bundles/google-deepmind__formal-papers-2004.tar.gz` |
| `AxiomMath/gdm-formal-conjectures` | 5 | 0.01 MiB | `7944bd15` | `bundles/AxiomMath__gdm-formal-conjectures.tar.gz` |
| `Sanexxxx777/ProofForge` | 2 | 0.01 MiB | `d25b797a` | `bundles/Sanexxxx777__ProofForge.tar.gz` |
| `google-deepmind/formal-papers-1900s` | 2 | 0.02 MiB | `118d8141` | `bundles/google-deepmind__formal-papers-1900s.tar.gz` |
| `google-deepmind/formal-papers-1910s` | 2 | 0.02 MiB | `96058be6` | `bundles/google-deepmind__formal-papers-1910s.tar.gz` |
| `google-deepmind/formal-papers-1500s` | 1 | 0.02 MiB | `a49f5de4` | `bundles/google-deepmind__formal-papers-1500s.tar.gz` |
| `google-deepmind/formal-papers-1700s` | 1 | 0.02 MiB | `b1e3dfc0` | `bundles/google-deepmind__formal-papers-1700s.tar.gz` |
| `google-deepmind/formal-papers-1800s` | 1 | 0.02 MiB | `7857b1c3` | `bundles/google-deepmind__formal-papers-1800s.tar.gz` |
| `google-deepmind/formal-papers-1920s` | 1 | 0.02 MiB | `6e76d892` | `bundles/google-deepmind__formal-papers-1920s.tar.gz` |
| `google-deepmind/formal-papers-1960s` | 1 | 0.01 MiB | `5bd503d0` | `bundles/google-deepmind__formal-papers-1960s.tar.gz` |
| `google-deepmind/formal-papers-1970s` | 1 | 0.02 MiB | `e0f57c34` | `bundles/google-deepmind__formal-papers-1970s.tar.gz` |
| `google-deepmind/formal-papers-pre1500` | 1 | 0.01 MiB | `ff987f67` | `bundles/google-deepmind__formal-papers-pre1500.tar.gz` |
