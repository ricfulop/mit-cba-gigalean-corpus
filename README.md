# MIT CBA GigaLean Corpus (GitHub LFS Mirror)

Full Lean 4 source archive (`.lean` files + `lean-toolchain` / `lakefile.*` / `formalization.yaml`) for the repositories indexed by **[MIT CBA GigaLean](https://github.com/ricfulop/mit-cba-gigalean)**.

- **Updated UTC:** `2026-12-06T22:09:47Z`
- **Mirrored Lean 4 Archives:** `29` active bundles across `31` Lean 4 repositories
- **Indexed `.lean` Files:** `756`
- **Total Compressed LFS Bundle Size:** `12.55 MiB` (`0.01 GiB`)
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
| `google-deepmind/formal-papers-2008` | 314 | 2.92 MiB | `f350ee08` | `bundles/google-deepmind__formal-papers-2008.tar.gz` |
| `ricfulop/fuzzy-null-cone-gravity` | 276 | 7.93 MiB | `1dcaa9a6` | `bundles/ricfulop__fuzzy-null-cone-gravity.tar.gz` |
| `google-deepmind/formal-papers-2007` | 20 | 0.11 MiB | `e2df9586` | `bundles/google-deepmind__formal-papers-2007.tar.gz` |
| `google-deepmind/formal-papers-2001` | 17 | 0.21 MiB | `3ee79061` | `bundles/google-deepmind__formal-papers-2001.tar.gz` |
| `google-deepmind/formal-papers-2006` | 15 | 0.17 MiB | `757af3fa` | `bundles/google-deepmind__formal-papers-2006.tar.gz` |
| `BruceLoveLee000/erdos-lean-proofs` | 14 | 0.13 MiB | `80247e42` | `bundles/BruceLoveLee000__erdos-lean-proofs.tar.gz` |
| `google-deepmind/formal-papers-2005` | 13 | 0.16 MiB | `652a0aa3` | `bundles/google-deepmind__formal-papers-2005.tar.gz` |
| `google-deepmind/formal-papers-2004` | 12 | 0.12 MiB | `7e49e8b8` | `bundles/google-deepmind__formal-papers-2004.tar.gz` |
| `google-deepmind/formal-papers-2000` | 11 | 0.12 MiB | `73e6f75e` | `bundles/google-deepmind__formal-papers-2000.tar.gz` |
| `google-deepmind/formal-papers-1990s` | 9 | 0.12 MiB | `b7d574de` | `bundles/google-deepmind__formal-papers-1990s.tar.gz` |
| `google-deepmind/formal-papers-2002` | 9 | 0.09 MiB | `d094cce4` | `bundles/google-deepmind__formal-papers-2002.tar.gz` |
| `google-deepmind/formal-papers-1980s` | 8 | 0.05 MiB | `b1afa630` | `bundles/google-deepmind__formal-papers-1980s.tar.gz` |
| `AxiomMath/gdm-formal-conjectures` | 5 | 0.01 MiB | `7944bd15` | `bundles/AxiomMath__gdm-formal-conjectures.tar.gz` |
| `google-deepmind/formal-papers-1940s` | 5 | 0.08 MiB | `6a915694` | `bundles/google-deepmind__formal-papers-1940s.tar.gz` |
| `google-deepmind/formal-papers-2003` | 5 | 0.04 MiB | `6d15decc` | `bundles/google-deepmind__formal-papers-2003.tar.gz` |
| `google-deepmind/formal-papers-1930s` | 4 | 0.04 MiB | `2c6f4c64` | `bundles/google-deepmind__formal-papers-1930s.tar.gz` |
| `google-deepmind/formal-papers-1950s` | 3 | 0.04 MiB | `246fa7c2` | `bundles/google-deepmind__formal-papers-1950s.tar.gz` |
| `Sanexxxx777/ProofForge` | 2 | 0.01 MiB | `d25b797a` | `bundles/Sanexxxx777__ProofForge.tar.gz` |
| `google-deepmind/formal-papers-1600s` | 2 | 0.03 MiB | `a2533c9e` | `bundles/google-deepmind__formal-papers-1600s.tar.gz` |
| `google-deepmind/formal-papers-1900s` | 2 | 0.02 MiB | `118d8141` | `bundles/google-deepmind__formal-papers-1900s.tar.gz` |
| `google-deepmind/formal-papers-1910s` | 2 | 0.02 MiB | `96058be6` | `bundles/google-deepmind__formal-papers-1910s.tar.gz` |
| `InternLM/InternLM-Math` | 1 | 0.01 MiB | `eaead17b` | `bundles/InternLM__InternLM-Math.tar.gz` |
| `google-deepmind/formal-papers-1500s` | 1 | 0.02 MiB | `a49f5de4` | `bundles/google-deepmind__formal-papers-1500s.tar.gz` |
| `google-deepmind/formal-papers-1700s` | 1 | 0.02 MiB | `b1e3dfc0` | `bundles/google-deepmind__formal-papers-1700s.tar.gz` |
| `google-deepmind/formal-papers-1800s` | 1 | 0.02 MiB | `7857b1c3` | `bundles/google-deepmind__formal-papers-1800s.tar.gz` |
| `google-deepmind/formal-papers-1920s` | 1 | 0.02 MiB | `6e76d892` | `bundles/google-deepmind__formal-papers-1920s.tar.gz` |
| `google-deepmind/formal-papers-1960s` | 1 | 0.01 MiB | `5bd503d0` | `bundles/google-deepmind__formal-papers-1960s.tar.gz` |
| `google-deepmind/formal-papers-1970s` | 1 | 0.02 MiB | `e0f57c34` | `bundles/google-deepmind__formal-papers-1970s.tar.gz` |
| `google-deepmind/formal-papers-pre1500` | 1 | 0.01 MiB | `ff987f67` | `bundles/google-deepmind__formal-papers-pre1500.tar.gz` |
| `Goedel-LM/Goedel-Prover` | 0 | — | `d80349d9` | `empty_no_lean` |
| `mathlib-initiative/formalization.yaml` | 0 | — | `99c678e5` | `empty_no_lean` |
