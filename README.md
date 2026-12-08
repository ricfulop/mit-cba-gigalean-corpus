# MIT CBA GigaLean Corpus (GitHub LFS Mirror)

Full Lean 4 source archive (`.lean` files + `lean-toolchain` / `lakefile.*` / `formalization.yaml`) for the repositories indexed by **[MIT CBA GigaLean](https://github.com/ricfulop/mit-cba-gigalean)**.

- **Updated UTC:** `2026-12-08T06:42:19Z`
- **Mirrored Lean 4 Archives:** `337` active bundles across `343` Lean 4 repositories
- **Indexed `.lean` Files:** `1,583,017`
- **Total Compressed LFS Bundle Size:** `7015.05 MiB` (`6.85 GiB`)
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
| `AxiomMath/CFSG` | 229,751 | 472.42 MiB | `b74053fd` | `bundles/AxiomMath__CFSG.tar.gz` |
| `openai/math` | 191,855 | 344.81 MiB | `231fff3d` | `bundles/openai__math.tar.gz` |
| `CocoSgt/riemann-hypothesis-lean` | 174,793 | 224.24 MiB | `7cbf7a0c` | `bundles/CocoSgt__riemann-hypothesis-lean.tar.gz` |
| `lefttosolve2/open-math-agents` | 119,884 | 683.30 MiB | `fb04bac8` | `bundles/lefttosolve2__open-math-agents.tar.gz` |
| `AxiomMath/LeanEval-solutions` | 89,563 | 257.67 MiB | `88fe48fb` | `bundles/AxiomMath__LeanEval-solutions.tar.gz` |
| `google-deepmind/formal-papers` | 84,024 | 883.03 MiB | `e40841e3` | `bundles/google-deepmind__formal-papers.tar.gz` |
| `LeanPool/lean-pool` | 75,695 | 229.86 MiB | `31d0a617` | `bundles/LeanPool__lean-pool.tar.gz` |
| `AxiomMath/Stacks` | 64,216 | 198.72 MiB | `0fda2261` | `bundles/AxiomMath__Stacks.tar.gz` |
| `TauCetiProject/TauCeti` | 62,456 | 168.48 MiB | `f98bd9c3` | `bundles/TauCetiProject__TauCeti.tar.gz` |
| `anthropics/fermats-last-theorem` | 60,478 | 186.21 MiB | `6e837e75` | `bundles/anthropics__fermats-last-theorem.tar.gz` |
| `google-deepmind/formal-papers-2026` | 42,257 | 405.18 MiB | `74af66e0` | `bundles/google-deepmind__formal-papers-2026.tar.gz` |
| `google-deepmind/formal-papers-2025` | 37,162 | 354.36 MiB | `6ef2753c` | `bundles/google-deepmind__formal-papers-2025.tar.gz` |
| `google-deepmind/formal-papers-2024` | 35,266 | 345.14 MiB | `8c34f76d` | `bundles/google-deepmind__formal-papers-2024.tar.gz` |
| `google-deepmind/formal-papers-2023` | 30,950 | 296.13 MiB | `1e0b6083` | `bundles/google-deepmind__formal-papers-2023.tar.gz` |
| `anthropics/FlashProve` | 29,566 | 75.15 MiB | `9e2bdd8f` | `bundles/anthropics__FlashProve.tar.gz` |
| `google-deepmind/formal-papers-2022` | 26,624 | 252.00 MiB | `d343daaa` | `bundles/google-deepmind__formal-papers-2022.tar.gz` |
| `google-deepmind/formal-papers-2021` | 24,077 | 231.65 MiB | `004978f6` | `bundles/google-deepmind__formal-papers-2021.tar.gz` |
| `cslib-community/cslib-frontier` | 19,601 | 68.46 MiB | `647ea2c2` | `bundles/cslib-community__cslib-frontier.tar.gz` |
| `isitsolved/lean-receipts` | 10,150 | 15.58 MiB | `33588d74` | `bundles/isitsolved__lean-receipts.tar.gz` |
| `google-deepmind/code-verification` | 9,582 | 96.56 MiB | `4cdd81c5` | `bundles/google-deepmind__code-verification.tar.gz` |
| `opencompl/lean-mlir` | 9,449 | 1.99 MiB | `b8c4a771` | `bundles/opencompl__lean-mlir.tar.gz` |
| `leanprover-community/mathlib4` | 9,375 | 23.02 MiB | `9f5e3ee2` | `bundles/leanprover-community__mathlib4.tar.gz` |
| `leanprover/lean4` | 8,546 | 9.98 MiB | `08bd312e` | `bundles/leanprover__lean4.tar.gz` |
| `anthropics/formal-math` | 6,480 | 18.45 MiB | `6bb031d7` | `bundles/anthropics__formal-math.tar.gz` |
| `TensorLean/TensorLean.proof` | 6,349 | 490.40 MiB | `948dc9e9` | `bundles/TensorLean__TensorLean.proof.tar.gz` |
| `QudeLeap/Lean-QuantumAlg` | 6,307 | 8.52 MiB | `971dc8be` | `bundles/QudeLeap__Lean-QuantumAlg.tar.gz` |
| `google-deepmind/formal-papers-2020` | 5,694 | 55.42 MiB | `836e7da9` | `bundles/google-deepmind__formal-papers-2020.tar.gz` |
| `AxiomMath/DedekindZetaZeroFree` | 5,528 | 10.17 MiB | `15f9d0d3` | `bundles/AxiomMath__DedekindZetaZeroFree.tar.gz` |
| `plby/Erdos90` | 5,271 | 14.12 MiB | `2062b0e6` | `bundles/plby__Erdos90.tar.gz` |
| `physical-superintelligence/oqp-batch-2026` | 5,230 | 12.95 MiB | `e5dd29ca` | `bundles/physical-superintelligence__oqp-batch-2026.tar.gz` |
| `LionSR/TNLean` | 4,251 | 13.33 MiB | `b00980b4` | `bundles/LionSR__TNLean.tar.gz` |
| `Pauli-Group/Hegemon` | 4,027 | 9.66 MiB | `b3a9582e` | `bundles/Pauli-Group__Hegemon.tar.gz` |
| `emberian/dregg` | 3,656 | 31.67 MiB | `83908efd` | `bundles/emberian__dregg.tar.gz` |
| `argumentcomputer/ix` | 3,510 | 16.80 MiB | `5cb57613` | `bundles/argumentcomputer__ix.tar.gz` |
| `Verified-zkEVM/evm-asm` | 3,120 | 9.23 MiB | `7e65e4d0` | `bundles/Verified-zkEVM__evm-asm.tar.gz` |
| `openai/NavierStokesAndEuler` | 2,659 | 6.23 MiB | `f9e8bc5b` | `bundles/openai__NavierStokesAndEuler.tar.gz` |
| `AxiomMath/erh-totally-real` | 2,613 | 18.45 MiB | `c578e9b1` | `bundles/AxiomMath__erh-totally-real.tar.gz` |
| `google-deepmind/formal-papers-2019` | 2,581 | 25.38 MiB | `3345dc9d` | `bundles/google-deepmind__formal-papers-2019.tar.gz` |
| `LionSR/QICLean` | 2,466 | 7.84 MiB | `04add4b4` | `bundles/LionSR__QICLean.tar.gz` |
| `Verified-zkEVM/VCVio` | 2,359 | 5.90 MiB | `a26a3c6e` | `bundles/Verified-zkEVM__VCVio.tar.gz` |
| `AxiomMath/MMP` | 2,269 | 25.64 MiB | `53e5ba1a` | `bundles/AxiomMath__MMP.tar.gz` |
| `google-deepmind/formal-conjectures` | 2,230 | 2.08 MiB | `599cfdfc` | `bundles/google-deepmind__formal-conjectures.tar.gz` |
| `strata-org/Strata` | 2,181 | 8.83 MiB | `0a2e0806` | `bundles/strata-org__Strata.tar.gz` |
| `Verified-zkEVM/ArkLib` | 1,822 | 4.95 MiB | `30b8a9bb` | `bundles/Verified-zkEVM__ArkLib.tar.gz` |
| `google-deepmind/formal-papers-2018` | 1,794 | 17.20 MiB | `e4ec360a` | `bundles/google-deepmind__formal-papers-2018.tar.gz` |
| `leanprover-community/physlib` | 1,752 | 4.07 MiB | `d0fd6654` | `bundles/leanprover-community__physlib.tar.gz` |
| `AxiomMath/CFSG-applications` | 1,751 | 111.89 MiB | `15cab20a` | `bundles/AxiomMath__CFSG-applications.tar.gz` |
| `lsernau/grh-lean` | 1,601 | 10.33 MiB | `72fead10` | `bundles/lsernau__grh-lean.tar.gz` |
| `lean-dojo/TorchLean` | 1,464 | 5.60 MiB | `71f513f8` | `bundles/lean-dojo__TorchLean.tar.gz` |
| `Verilean/sparkle` | 1,377 | 2.89 MiB | `636ff38e` | `bundles/Verilean__sparkle.tar.gz` |
| `google-deepmind/cryptids` | 1,347 | 14.49 MiB | `272ee417` | `bundles/google-deepmind__cryptids.tar.gz` |
| `teorth/equational_theories` | 1,347 | 1.19 MiB | `3cd33898` | `bundles/teorth__equational_theories.tar.gz` |
| `haimengzhao/quantum-oracle-sketching` | 1,319 | 2.00 MiB | `f9989f0b` | `bundles/haimengzhao__quantum-oracle-sketching.tar.gz` |
| `AxiomMath/RamanujanPetersson` | 1,261 | 2.56 MiB | `dd91d581` | `bundles/AxiomMath__RamanujanPetersson.tar.gz` |
| `longfellow-zk/longfellow-zk` | 1,214 | 2.57 MiB | `fde2947a` | `bundles/longfellow-zk__longfellow-zk.tar.gz` |
| `google-deepmind/formal-papers-2017` | 1,196 | 11.48 MiB | `0683f27b` | `bundles/google-deepmind__formal-papers-2017.tar.gz` |
| `google-deepmind/formal-papers-2015` | 1,110 | 10.91 MiB | `f1140588` | `bundles/google-deepmind__formal-papers-2015.tar.gz` |
| `TauCetiProject/TauCetiRoadmap` | 1,085 | 5.24 MiB | `e3d2722d` | `bundles/TauCetiProject__TauCetiRoadmap.tar.gz` |
| `Verified-zkEVM/PolyFun` | 1,082 | 2.22 MiB | `e75f9106` | `bundles/Verified-zkEVM__PolyFun.tar.gz` |
| `LFDT-Nightstream/SuperNeo-deprecated` | 1,052 | 2.08 MiB | `96fddfbc` | `bundles/LFDT-Nightstream__SuperNeo-deprecated.tar.gz` |
| `alpha-squared-labs/Lean-Goldbach` | 1,026 | 11.29 MiB | `a6bda044` | `bundles/alpha-squared-labs__Lean-Goldbach.tar.gz` |
| `google-deepmind/formal-papers-2014` | 1,012 | 9.83 MiB | `4a734ab6` | `bundles/google-deepmind__formal-papers-2014.tar.gz` |
| `AxiomMath/Weil` | 980 | 2.31 MiB | `27cdb204` | `bundles/AxiomMath__Weil.tar.gz` |
| `google-deepmind/formal-papers-2016` | 963 | 9.05 MiB | `86e21204` | `bundles/google-deepmind__formal-papers-2016.tar.gz` |
| `leanprover-community/riemann-hypothesis` | 816 | 7.83 MiB | `ff0f2329` | `bundles/leanprover-community__riemann-hypothesis.tar.gz` |
| `google-deepmind/formal-papers-2012` | 728 | 6.74 MiB | `bb9de96c` | `bundles/google-deepmind__formal-papers-2012.tar.gz` |
| `google-deepmind/formal-papers-2013` | 726 | 6.77 MiB | `75d5e89d` | `bundles/google-deepmind__formal-papers-2013.tar.gz` |
| `Verified-zkEVM/CompPoly` | 676 | 1.45 MiB | `5f57cef6` | `bundles/Verified-zkEVM__CompPoly.tar.gz` |
| `google-deepmind/formal-papers-2010` | 658 | 6.54 MiB | `51564705` | `bundles/google-deepmind__formal-papers-2010.tar.gz` |
| `MachinaIO/mxx` | 607 | 3.06 MiB | `1ddf8d93` | `bundles/MachinaIO__mxx.tar.gz` |
| `dwrensha/compfiles` | 569 | 1.76 MiB | `22f11a38` | `bundles/dwrensha__compfiles.tar.gz` |
| `lecopivo/SciLean` | 568 | 0.59 MiB | `95f8119a` | `bundles/lecopivo__SciLean.tar.gz` |
| `dalek-cryptography/curve25519-dalek` | 560 | 0.84 MiB | `015e476f` | `bundles/dalek-cryptography__curve25519-dalek.tar.gz` |
| `lambdaclass/concrete` | 528 | 3.74 MiB | `9c6d25c7` | `bundles/lambdaclass__concrete.tar.gz` |
| `verse-lab/veil` | 509 | 0.95 MiB | `b1128cc5` | `bundles/verse-lab__veil.tar.gz` |
| `AxiomMath/ClusterAlgebras` | 505 | 6.66 MiB | `c597eceb` | `bundles/AxiomMath__ClusterAlgebras.tar.gz` |
| `ByteDance-Seed/Seed-Prover` | 503 | 0.68 MiB | `38c59ceb` | `bundles/ByteDance-Seed__Seed-Prover.tar.gz` |
| `yangky11/miniF2F-lean4` | 492 | 0.03 MiB | `5746b7d6` | `bundles/yangky11__miniF2F-lean4.tar.gz` |
| `leanprover/verso` | 491 | 0.74 MiB | `b9736f99` | `bundles/leanprover__verso.tar.gz` |
| `google-deepmind/formal-papers-2009` | 489 | 4.59 MiB | `3a9c8002` | `bundles/google-deepmind__formal-papers-2009.tar.gz` |
| `isitsolved/journal` | 457 | 0.25 MiB | `52e9bf53` | `bundles/isitsolved__journal.tar.gz` |
| `google-deepmind/formal-papers-2011` | 454 | 4.32 MiB | `57dc3db1` | `bundles/google-deepmind__formal-papers-2011.tar.gz` |
| `Verilean/hesper` | 442 | 1.14 MiB | `38fba720` | `bundles/Verilean__hesper.tar.gz` |
| `Verified-zkEVM/leanerVM` | 436 | 1.54 MiB | `4bdd4e5a` | `bundles/Verified-zkEVM__leanerVM.tar.gz` |
| `AxiomMath/Mordell` | 432 | 1.51 MiB | `56788499` | `bundles/AxiomMath__Mordell.tar.gz` |
| `AxiomMath/PrimeGapsLib` | 420 | 0.84 MiB | `1faa7b14` | `bundles/AxiomMath__PrimeGapsLib.tar.gz` |
| `leanprover-community/lean-liquid` | 412 | 0.80 MiB | `ee479587` | `bundles/leanprover-community__lean-liquid.tar.gz` |
| `lean-ja/lean-by-example` | 411 | 0.34 MiB | `186f21b8` | `bundles/lean-ja__lean-by-example.tar.gz` |
| `rhovision-org/quantum-logical-framework` | 410 | 1.28 MiB | `a95334f1` | `bundles/rhovision-org__quantum-logical-framework.tar.gz` |
| `okcontract/zean` | 382 | 0.39 MiB | `68f76f88` | `bundles/okcontract__zean.tar.gz` |
| `leanprover/cslib` | 381 | 0.57 MiB | `573984db` | `bundles/leanprover__cslib.tar.gz` |
| `Verilean/ember` | 380 | 1.27 MiB | `af120eb7` | `bundles/Verilean__ember.tar.gz` |
| `leanprover/lean-eval-leaderboard` | 372 | 0.31 MiB | `49faf27c` | `bundles/leanprover__lean-eval-leaderboard.tar.gz` |
| `reilabs/lampe` | 366 | 0.36 MiB | `3d7668f7` | `bundles/reilabs__lampe.tar.gz` |
| `QECLean/bb-distance-lean` | 351 | 21.59 MiB | `a83cafad` | `bundles/QECLean__bb-distance-lean.tar.gz` |
| `leanprover-community/iris-lean` | 350 | 0.85 MiB | `75ee3f3d` | `bundles/leanprover-community__iris-lean.tar.gz` |
| `tinyobjloader/tinyobjloader` | 346 | 0.79 MiB | `16978301` | `bundles/tinyobjloader__tinyobjloader.tar.gz` |
| `AxiomMath/AreaLaw2D` | 335 | 1.37 MiB | `7768136b` | `bundles/AxiomMath__AreaLaw2D.tar.gz` |
| `Verified-zkEVM/clean` | 335 | 1.05 MiB | `f8b5502a` | `bundles/Verified-zkEVM__clean.tar.gz` |
| `Th0rgal/orb` | 333 | 3.08 MiB | `39a69175` | `bundles/Th0rgal__orb.tar.gz` |
| `FormalizedFormalLogic/Foundation` | 327 | 0.66 MiB | `1a233b4f` | `bundles/FormalizedFormalLogic__Foundation.tar.gz` |
| `google-deepmind/formal-papers-2008` | 314 | 2.92 MiB | `22f29345` | `bundles/google-deepmind__formal-papers-2008.tar.gz` |
| `siddhartha-gadgil/LeanAide` | 313 | 0.49 MiB | `856babc4` | `bundles/siddhartha-gadgil__LeanAide.tar.gz` |
| `ufmg-smite/lean-smt` | 287 | 0.23 MiB | `253c9233` | `bundles/ufmg-smite__lean-smt.tar.gz` |
| `leanprover-community/batteries` | 285 | 0.34 MiB | `647da92a` | `bundles/leanprover-community__batteries.tar.gz` |
| `leanprover/reference-manual` | 283 | 1.27 MiB | `97eb0936` | `bundles/leanprover__reference-manual.tar.gz` |
| `starkware-libs/formal-proofs` | 278 | 0.67 MiB | `d0dd8279` | `bundles/starkware-libs__formal-proofs.tar.gz` |
| `ricfulop/fuzzy-null-cone-gravity` | 276 | 7.93 MiB | `1dcaa9a6` | `bundles/ricfulop__fuzzy-null-cone-gravity.tar.gz` |
| `ImperialCollegeLondon/FLT` | 271 | 0.65 MiB | `9b206551` | `bundles/ImperialCollegeLondon__FLT.tar.gz` |
| `blueshift-gg/xark` | 268 | 2.94 MiB | `666558a9` | `bundles/blueshift-gg__xark.tar.gz` |
| `google-deepmind/formal-imo` | 262 | 0.09 MiB | `a85d84b9` | `bundles/google-deepmind__formal-imo.tar.gz` |
| `mo271/Zeta5` | 253 | 2.01 MiB | `7fe73676` | `bundles/mo271__Zeta5.tar.gz` |
| `leanprover-community/aesop` | 250 | 0.20 MiB | `b6c08e4a` | `bundles/leanprover-community__aesop.tar.gz` |
| `TauCetiProject/TauCetiRoadmapJobs` | 239 | 0.77 MiB | `b37d61ad` | `bundles/TauCetiProject__TauCetiRoadmapJobs.tar.gz` |
| `AlexKontorovich/PrimeNumberTheoremAnd` | 235 | 1.66 MiB | `471f10c8` | `bundles/AlexKontorovich__PrimeNumberTheoremAnd.tar.gz` |
| `loganrjmurphy/LeanEuclid` | 235 | 0.07 MiB | `33a72c0f` | `bundles/loganrjmurphy__LeanEuclid.tar.gz` |
| `Verified-zkEVM/riscv-zkvm` | 226 | 0.52 MiB | `b878729f` | `bundles/Verified-zkEVM__riscv-zkvm.tar.gz` |
| `QECLean/QECLean` | 216 | 0.39 MiB | `47876ae4` | `bundles/QECLean__QECLean.tar.gz` |
| `leanprover/LNSym` | 214 | 0.37 MiB | `9dbef107` | `bundles/leanprover__LNSym.tar.gz` |
| `Verilean/lean-tea` | 206 | 0.59 MiB | `fe035733` | `bundles/Verilean__lean-tea.tar.gz` |
| `leanprover-community/NNG4` | 182 | 0.07 MiB | `e32d568d` | `bundles/leanprover-community__NNG4.tar.gz` |
| `ImperialCollegeLondon/formalising-mathematics-2024` | 176 | 0.18 MiB | `c4cfdc64` | `bundles/ImperialCollegeLondon__formalising-mathematics-2024.tar.gz` |
| `TensorLean/TensorLean` | 176 | 3.47 MiB | `2f70cfcd` | `bundles/TensorLean__TensorLean.tar.gz` |
| `leanprover-community/con-nf` | 171 | 0.32 MiB | `73f4033c` | `bundles/leanprover-community__con-nf.tar.gz` |
| `leanprover/human-eval-lean` | 169 | 0.14 MiB | `ebb161b8` | `bundles/leanprover__human-eval-lean.tar.gz` |
| `b-mehta/formalising-mathematics-notes` | 163 | 0.19 MiB | `ebc946c9` | `bundles/b-mehta__formalising-mathematics-notes.tar.gz` |
| `VCA-EPFL/graphiti` | 150 | 0.28 MiB | `6fde142e` | `bundles/VCA-EPFL__graphiti.tar.gz` |
| `gaearon/conway-refinement` | 146 | 0.31 MiB | `860ddaf6` | `bundles/gaearon__conway-refinement.tar.gz` |
| `verse-lab/velvet` | 143 | 0.28 MiB | `ce0dc5c4` | `bundles/verse-lab__velvet.tar.gz` |
| `pandaman64/lean-regex` | 138 | 0.16 MiB | `b268c97d` | `bundles/pandaman64__lean-regex.tar.gz` |
| `leanprover-community/duper` | 134 | 0.23 MiB | `0958200f` | `bundles/leanprover-community__duper.tar.gz` |
| `leanprover/nerodia` | 134 | 0.08 MiB | `2d8ed9f1` | `bundles/leanprover__nerodia.tar.gz` |
| `fpvandoorn/carleson` | 129 | 0.54 MiB | `cda88b75` | `bundles/fpvandoorn__carleson.tar.gz` |
| `midspiral/LemmaScript` | 125 | 0.04 MiB | `f68e257b` | `bundles/midspiral__LemmaScript.tar.gz` |
| `leanprover-community/lean-auto` | 123 | 0.41 MiB | `1b07c5c0` | `bundles/leanprover-community__lean-auto.tar.gz` |
| `leanprover/KLR` | 123 | 0.27 MiB | `7ccd18c1` | `bundles/leanprover__KLR.tar.gz` |
| `lambdaclass/vr1cs_lean` | 122 | 0.25 MiB | `b8ead21c` | `bundles/lambdaclass__vr1cs_lean.tar.gz` |
| `leanprover-community/import-graph` | 117 | 0.12 MiB | `8ed31b17` | `bundles/leanprover-community__import-graph.tar.gz` |
| `fpvandoorn/LeanCourse24` | 116 | 0.13 MiB | `db3b3f07` | `bundles/fpvandoorn__LeanCourse24.tar.gz` |
| `digama0/lean4lean` | 113 | 0.56 MiB | `23fd0341` | `bundles/digama0__lean4lean.tar.gz` |
| `Hayata-Yamasaki-Group/lean-quantum` | 109 | 0.26 MiB | `a1256b75` | `bundles/Hayata-Yamasaki-Group__lean-quantum.tar.gz` |
| `teorth/analysis` | 109 | 0.46 MiB | `554b68e7` | `bundles/teorth__analysis.tar.gz` |
| `leanprover/SampCert` | 108 | 0.13 MiB | `a2c53bb5` | `bundles/leanprover__SampCert.tar.gz` |
| `argumentcomputer/yatima` | 106 | 0.15 MiB | `d9f20f51` | `bundles/argumentcomputer__yatima.tar.gz` |
| `NyxFoundation/nyxis` | 103 | 0.31 MiB | `df5c9ac7` | `bundles/NyxFoundation__nyxis.tar.gz` |
| `google-deepmind/formal-putnam-like` | 97 | 0.03 MiB | `636c2d46` | `bundles/google-deepmind__formal-putnam-like.tar.gz` |
| `AxiomMath/ZetaZerosV2` | 96 | 0.31 MiB | `1d7edeb4` | `bundles/AxiomMath__ZetaZerosV2.tar.gz` |
| `Timeroot/Lean-QuantumInfo` | 94 | 0.43 MiB | `56e83a92` | `bundles/Timeroot__Lean-QuantumInfo.tar.gz` |
| `scottnarmstrong/DeGiorgi` | 94 | 0.45 MiB | `4c1b3077` | `bundles/scottnarmstrong__DeGiorgi.tar.gz` |
| `AxiomMath/RogersRamanujan` | 92 | 0.10 MiB | `dd2ad2fe` | `bundles/AxiomMath__RogersRamanujan.tar.gz` |
| `AxiomMath/CFSGCorollary` | 91 | 0.18 MiB | `22c642fc` | `bundles/AxiomMath__CFSGCorollary.tar.gz` |
| `plclub/sf-in-lean` | 90 | 0.68 MiB | `712dd01e` | `bundles/plclub__sf-in-lean.tar.gz` |
| `verse-lab/Lentil` | 90 | 0.14 MiB | `8626b0e6` | `bundles/verse-lab__Lentil.tar.gz` |
| `leanprover-community/mathematics_in_lean` | 89 | 0.07 MiB | `cff01285` | `bundles/leanprover-community__mathematics_in_lean.tar.gz` |
| `ProofOfKeags/btc-verified` | 87 | 0.14 MiB | `d16a5c32` | `bundles/ProofOfKeags__btc-verified.tar.gz` |
| `aeyakovenko/lean-svm` | 87 | 0.96 MiB | `d27a8bfa` | `bundles/aeyakovenko__lean-svm.tar.gz` |
| `Verified-zkEVM/rust-lean` | 86 | 0.07 MiB | `49a83d2a` | `bundles/Verified-zkEVM__rust-lean.tar.gz` |
| `google-deepmind/superhuman` | 82 | 1.01 MiB | `cec5818b` | `bundles/google-deepmind__superhuman.tar.gz` |
| `uwdb/Cosette` | 81 | 0.07 MiB | `7a951aa3` | `bundles/uwdb__Cosette.tar.gz` |
| `VerifiedQC/Lean-QEC` | 80 | 0.16 MiB | `3ecc5028` | `bundles/VerifiedQC__Lean-QEC.tar.gz` |
| `teorth/sendov` | 80 | 0.40 MiB | `1ddea92d` | `bundles/teorth__sendov.tar.gz` |
| `algebraic-dev/http` | 78 | 0.03 MiB | `49de3c39` | `bundles/algebraic-dev__http.tar.gz` |
| `tuxxy/sqdh-list-research` | 76 | 0.11 MiB | `4e0e67ed` | `bundles/tuxxy__sqdh-list-research.tar.gz` |
| `dharmatech/lean-machine` | 75 | 0.13 MiB | `23873132` | `bundles/dharmatech__lean-machine.tar.gz` |
| `jessealama/thales` | 75 | 0.22 MiB | `3c719132` | `bundles/jessealama__thales.tar.gz` |
| `thefundamentaltheor3m/Sphere-Packing-Lean` | 75 | 0.14 MiB | `7a41cfe8` | `bundles/thefundamentaltheor3m__Sphere-Packing-Lean.tar.gz` |
| `teorth/pfr` | 74 | 0.25 MiB | `33488bff` | `bundles/teorth__pfr.tar.gz` |
| `google-deepmind/alphaproof-nexus-results` | 71 | 0.46 MiB | `0647711a` | `bundles/google-deepmind__alphaproof-nexus-results.tar.gz` |
| `vihdzp/combinatorial-games` | 69 | 0.23 MiB | `2e1ece35` | `bundles/vihdzp__combinatorial-games.tar.gz` |
| `mo271/FormalBook` | 68 | 0.48 MiB | `7df264a4` | `bundles/mo271__FormalBook.tar.gz` |
| `google-deepmind/formal-quantum-computation` | 67 | 0.19 MiB | `489edc70` | `bundles/google-deepmind__formal-quantum-computation.tar.gz` |
| `NethermindEth/EVMYulLean` | 66 | 0.08 MiB | `047f6307` | `bundles/NethermindEth__EVMYulLean.tar.gz` |
| `QECLean/mitten-distance-lean` | 66 | 0.79 MiB | `affa3623` | `bundles/QECLean__mitten-distance-lean.tar.gz` |
| `cmu-l3/llmlean` | 66 | 0.07 MiB | `dd16b8c8` | `bundles/cmu-l3__llmlean.tar.gz` |
| `leanprover-community/lean-perfectoid-spaces` | 66 | 0.12 MiB | `95a6520c` | `bundles/leanprover-community__lean-perfectoid-spaces.tar.gz` |
| `leanprover-community/sphere-eversion` | 65 | 0.17 MiB | `33ab3d62` | `bundles/leanprover-community__sphere-eversion.tar.gz` |
| `leanprover-community/lean4game` | 64 | 0.06 MiB | `8bbd34e7` | `bundles/leanprover-community__lean4game.tar.gz` |
| `BoltonBailey/formal-snarks-project` | 60 | 0.12 MiB | `4661ae3b` | `bundles/BoltonBailey__formal-snarks-project.tar.gz` |
| `lambdaclass/supertensor_lean` | 57 | 0.26 MiB | `0c90e588` | `bundles/lambdaclass__supertensor_lean.tar.gz` |
| `PatrickMassot/verbose-lean4` | 55 | 0.11 MiB | `ea52f4bf` | `bundles/PatrickMassot__verbose-lean4.tar.gz` |
| `tydeu/lean4-alloy` | 55 | 0.05 MiB | `be37dab9` | `bundles/tydeu__lean4-alloy.tar.gz` |
| `Clap-lang/clap-lean` | 52 | 0.96 MiB | `c1a92e78` | `bundles/Clap-lang__clap-lean.tar.gz` |
| `alexkeizer/QPFTypes` | 52 | 0.05 MiB | `5b5dd4f8` | `bundles/alexkeizer__QPFTypes.tar.gz` |
| `lean-machines-central/lean-machines` | 50 | 0.06 MiB | `9f1f001f` | `bundles/lean-machines-central__lean-machines.tar.gz` |
| `leanprover/doc-gen4` | 50 | 0.08 MiB | `3a97c5d2` | `bundles/leanprover__doc-gen4.tar.gz` |
| `sdiehl/zero-to-qed` | 50 | 0.08 MiB | `ddc2866a` | `bundles/sdiehl__zero-to-qed.tar.gz` |
| `leanprover-community/ProofWidgets4` | 49 | 0.06 MiB | `5ba14dbf` | `bundles/leanprover-community__ProofWidgets4.tar.gz` |
| `leanprover/verso-slides` | 47 | 0.09 MiB | `53800513` | `bundles/leanprover__verso-slides.tar.gz` |
| `leanprover/comparator` | 46 | 0.02 MiB | `865edc14` | `bundles/leanprover__comparator.tar.gz` |
| `avigad/mathematics_in_lean_source` | 45 | 0.19 MiB | `645b5a4d` | `bundles/avigad__mathematics_in_lean_source.tar.gz` |
| `leanprover/LeanInk` | 45 | 0.03 MiB | `799e0fa7` | `bundles/leanprover__LeanInk.tar.gz` |
| `leonardoalt/evm-smith` | 45 | 0.19 MiB | `14711eef` | `bundles/leonardoalt__evm-smith.tar.gz` |
| `T-Brick/lean-wasm` | 44 | 0.06 MiB | `c4606a39` | `bundles/T-Brick__lean-wasm.tar.gz` |
| `zizorobotics/pvsnp` | 44 | 0.24 MiB | `070b9714` | `bundles/zizorobotics__pvsnp.tar.gz` |
| `optsuite/optlib` | 43 | 0.17 MiB | `5da27c5f` | `bundles/optsuite__optlib.tar.gz` |
| `GaloisInc/zkLean` | 42 | 0.04 MiB | `014fa397` | `bundles/GaloisInc__zkLean.tar.gz` |
| `dselsam/certigrad` | 41 | 0.08 MiB | `c9a06e93` | `bundles/dselsam__certigrad.tar.gz` |
| `leanprover/Pantograph` | 41 | 0.08 MiB | `6479c9bb` | `bundles/leanprover__Pantograph.tar.gz` |
| `Roasbeef/finneycurves` | 39 | 1.21 MiB | `41a059df` | `bundles/Roasbeef__finneycurves.tar.gz` |
| `fraware/leanverifier` | 39 | 0.04 MiB | `b04208be` | `bundles/fraware__leanverifier.tar.gz` |
| `verse-lab/loom` | 38 | 0.09 MiB | `78928abc` | `bundles/verse-lab__loom.tar.gz` |
| `yuma-mizuno/lean-math-workshop` | 38 | 0.09 MiB | `b442ce16` | `bundles/yuma-mizuno__lean-math-workshop.tar.gz` |
| `AxiomMath/ZetaZeros` | 37 | 0.08 MiB | `4bcaf70e` | `bundles/AxiomMath__ZetaZeros.tar.gz` |
| `ShangtongZhang/rl-theory-in-lean` | 36 | 0.07 MiB | `fec0b5d1` | `bundles/ShangtongZhang__rl-theory-in-lean.tar.gz` |
| `leanprover/verso-templates` | 35 | 0.02 MiB | `64ae35bc` | `bundles/leanprover__verso-templates.tar.gz` |
| `leanprover-community/mathlib-phrasebook` | 34 | 0.05 MiB | `888c7719` | `bundles/leanprover-community__mathlib-phrasebook.tar.gz` |
| `Verilean/xeus-lean` | 33 | 0.11 MiB | `3206fada` | `bundles/Verilean__xeus-lean.tar.gz` |
| `konne88/functorio` | 33 | 0.07 MiB | `d4d09d0c` | `bundles/konne88__functorio.tar.gz` |
| `emilyriehl/infinity-cosmos` | 32 | 0.05 MiB | `d5b7e3ca` | `bundles/emilyriehl__infinity-cosmos.tar.gz` |
| `libdither/disp` | 32 | 0.34 MiB | `5dcbcd04` | `bundles/libdither__disp.tar.gz` |
| `inQWIRE/LeanQuantum` | 31 | 0.02 MiB | `44fc4eb1` | `bundles/inQWIRE__LeanQuantum.tar.gz` |
| `jongwony/epistemic-protocols` | 31 | 0.04 MiB | `9c7fb8c6` | `bundles/jongwony__epistemic-protocols.tar.gz` |
| `ShirleyLIYuxin/Lean4PHYS` | 30 | 0.04 MiB | `cae90192` | `bundles/ShirleyLIYuxin__Lean4PHYS.tar.gz` |
| `astrainfinita/Algorithm` | 30 | 0.05 MiB | `69286ae2` | `bundles/astrainfinita__Algorithm.tar.gz` |
| `GasStationManager/SafeVerify` | 28 | 0.02 MiB | `b291b588` | `bundles/GasStationManager__SafeVerify.tar.gz` |
| `PatrickMassot/GlimpseOfLean` | 28 | 0.08 MiB | `7dc81691` | `bundles/PatrickMassot__GlimpseOfLean.tar.gz` |
| `Verilean/mechproof` | 28 | 0.04 MiB | `71ea7ce7` | `bundles/Verilean__mechproof.tar.gz` |
| `leanprover-community/plausible` | 28 | 0.04 MiB | `10a034bc` | `bundles/leanprover-community__plausible.tar.gz` |
| `leanprover-community/quote4` | 28 | 0.03 MiB | `7a1919c7` | `bundles/leanprover-community__quote4.tar.gz` |
| `chasenorman/CanonicalLean` | 27 | 0.04 MiB | `7f5dcd9e` | `bundles/chasenorman__CanonicalLean.tar.gz` |
| `mistralai/LeanstralSafeVerify` | 27 | 0.01 MiB | `fb9c583e` | `bundles/mistralai__LeanstralSafeVerify.tar.gz` |
| `AxiomMath/Putnam2025` | 26 | 0.10 MiB | `2653cded` | `bundles/AxiomMath__Putnam2025.tar.gz` |
| `leanprover-community/add-combi` | 26 | 0.04 MiB | `e9e0a67d` | `bundles/leanprover-community__add-combi.tar.gz` |
| `argumentcomputer/Megaparsec.lean` | 25 | 0.03 MiB | `8fe9efef` | `bundles/argumentcomputer__Megaparsec.lean.tar.gz` |
| `lean-dojo/LeanCopilot` | 25 | 0.02 MiB | `ee9eb62c` | `bundles/lean-dojo__LeanCopilot.tar.gz` |
| `leanprover-community/repl` | 25 | 0.02 MiB | `7cd717a5` | `bundles/leanprover-community__repl.tar.gz` |
| `leanprover-community/tutorials4` | 25 | 0.05 MiB | `201d65c5` | `bundles/leanprover-community__tutorials4.tar.gz` |
| `Paper-Proof/paperproof` | 23 | 0.03 MiB | `86dd2b80` | `bundles/Paper-Proof__paperproof.tar.gz` |
| `leanprover-community/lean4-metaprogramming-book` | 23 | 0.08 MiB | `efd4d4eb` | `bundles/leanprover-community__lean4-metaprogramming-book.tar.gz` |
| `openai/ten-proofs` | 23 | 2.97 MiB | `94bc0feb` | `bundles/openai__ten-proofs.tar.gz` |
| `YaelDillies/cam-combi` | 22 | 0.02 MiB | `844be46b` | `bundles/YaelDillies__cam-combi.tar.gz` |
| `argumentcomputer/Wasm.lean` | 22 | 0.04 MiB | `454172e1` | `bundles/argumentcomputer__Wasm.lean.tar.gz` |
| `atharhive/Mina` | 22 | 0.03 MiB | `d78bc2b6` | `bundles/atharhive__Mina.tar.gz` |
| `medovina/natural_lean` | 22 | 0.07 MiB | `23127703` | `bundles/medovina__natural_lean.tar.gz` |
| `BasisResearch/lean.py` | 21 | 0.04 MiB | `0291e942` | `bundles/BasisResearch__lean.py.tar.gz` |
| `duckki/quantum-computing-lean` | 21 | 0.02 MiB | `127ace2f` | `bundles/duckki__quantum-computing-lean.tar.gz` |
| `leanprover-community/flt-regular` | 21 | 0.04 MiB | `e66a0cf8` | `bundles/leanprover-community__flt-regular.tar.gz` |
| `leanprover/TensorLib` | 21 | 0.09 MiB | `37a8d1e3` | `bundles/leanprover__TensorLib.tar.gz` |
| `nateberkopec/rack-proof` | 21 | 0.16 MiB | `f92ead45` | `bundles/nateberkopec__rack-proof.tar.gz` |
| `verse-lab/lean-ssr` | 21 | 0.03 MiB | `4ed25fe6` | `bundles/verse-lab__lean-ssr.tar.gz` |
| `google-deepmind/formal-papers-2007` | 20 | 0.11 MiB | `c3fc6cb0` | `bundles/google-deepmind__formal-papers-2007.tar.gz` |
| `rami3l/PLFaLean` | 20 | 0.05 MiB | `f36a8a17` | `bundles/rami3l__PLFaLean.tar.gz` |
| `Verilean/gungnir-operator` | 19 | 0.06 MiB | `3cfae110` | `bundles/Verilean__gungnir-operator.tar.gz` |
| `eric-wieser/lean-matrix-cookbook` | 19 | 0.02 MiB | `99ecc4bd` | `bundles/eric-wieser__lean-matrix-cookbook.tar.gz` |
| `google-deepmind/debate` | 19 | 0.04 MiB | `de3a6e50` | `bundles/google-deepmind__debate.tar.gz` |
| `leanprover/SHerLOC` | 19 | 0.02 MiB | `1d5ed5e9` | `bundles/leanprover__SHerLOC.tar.gz` |
| `siddhartha-gadgil/Saturn` | 19 | 0.03 MiB | `3811a9dd` | `bundles/siddhartha-gadgil__Saturn.tar.gz` |
| `Halley-Lab/hee` | 18 | 0.01 MiB | `87871a50` | `bundles/Halley-Lab__hee.tar.gz` |
| `argumentcomputer/LSpec` | 18 | 0.05 MiB | `b12338b6` | `bundles/argumentcomputer__LSpec.tar.gz` |
| `google-deepmind/formal-papers-2001` | 17 | 0.21 MiB | `6370156a` | `bundles/google-deepmind__formal-papers-2001.tar.gz` |
| `nomeata/loogle` | 17 | 0.03 MiB | `9f11169a` | `bundles/nomeata__loogle.tar.gz` |
| `sdiehl/kitty-cats` | 17 | 0.01 MiB | `81d93fa6` | `bundles/sdiehl__kitty-cats.tar.gz` |
| `dwrensha/animate-lean-proofs` | 16 | 0.02 MiB | `587735b4` | `bundles/dwrensha__animate-lean-proofs.tar.gz` |
| `leanprover/lean4checker` | 16 | 0.01 MiB | `91a7f0e8` | `bundles/leanprover__lean4checker.tar.gz` |
| `openai/cdc-lean` | 16 | 0.06 MiB | `577e9d9e` | `bundles/openai__cdc-lean.tar.gz` |
| `google-deepmind/formal-papers-2006` | 15 | 0.17 MiB | `156c85db` | `bundles/google-deepmind__formal-papers-2006.tar.gz` |
| `hanwenzhu/LeanArchitect` | 15 | 0.02 MiB | `9ff18aab` | `bundles/hanwenzhu__LeanArchitect.tar.gz` |
| `sneeker/heresy` | 15 | 0.21 MiB | `a700cf81` | `bundles/sneeker__heresy.tar.gz` |
| `BruceLoveLee000/erdos-lean-proofs` | 14 | 0.13 MiB | `80247e42` | `bundles/BruceLoveLee000__erdos-lean-proofs.tar.gz` |
| `frenzymath/jixia` | 14 | 0.02 MiB | `3a950848` | `bundles/frenzymath__jixia.tar.gz` |
| `kim-em/lean-training-data` | 14 | 0.02 MiB | `d5d682a6` | `bundles/kim-em__lean-training-data.tar.gz` |
| `kmill/LeanTeX` | 14 | 0.02 MiB | `d66db458` | `bundles/kmill__LeanTeX.tar.gz` |
| `reilabs/proven-zk` | 14 | 0.02 MiB | `fd156e1a` | `bundles/reilabs__proven-zk.tar.gz` |
| `verilog-proof/VerilLean` | 14 | 0.05 MiB | `d13650b8` | `bundles/verilog-proof__VerilLean.tar.gz` |
| `AndrasKovacs/smalltt` | 13 | 0.95 MiB | `ea99b0f4` | `bundles/AndrasKovacs__smalltt.tar.gz` |
| `AxiomMath/IMO2026` | 13 | 0.09 MiB | `c5a6a089` | `bundles/AxiomMath__IMO2026.tar.gz` |
| `Timeroot/ComputableReal` | 13 | 0.04 MiB | `61221e0d` | `bundles/Timeroot__ComputableReal.tar.gz` |
| `google-deepmind/formal-papers-2005` | 13 | 0.17 MiB | `7b983807` | `bundles/google-deepmind__formal-papers-2005.tar.gz` |
| `FibonacciAi/pnp-lean` | 12 | 0.02 MiB | `b75efe5e` | `bundles/FibonacciAi__pnp-lean.tar.gz` |
| `dwrensha/Chess.lean` | 12 | 0.02 MiB | `4f0c2887` | `bundles/dwrensha__Chess.lean.tar.gz` |
| `google-deepmind/formal-papers-2004` | 12 | 0.12 MiB | `c79c569b` | `bundles/google-deepmind__formal-papers-2004.tar.gz` |
| `Verilean/eproof` | 11 | 0.02 MiB | `fe2d4e1f` | `bundles/Verilean__eproof.tar.gz` |
| `Verilean/retype` | 11 | 0.02 MiB | `a14434aa` | `bundles/Verilean__retype.tar.gz` |
| `google-deepmind/formal-papers-2000` | 11 | 0.12 MiB | `bf31da00` | `bundles/google-deepmind__formal-papers-2000.tar.gz` |
| `matthunz/circuitlib` | 11 | 0.02 MiB | `29a1d820` | `bundles/matthunz__circuitlib.tar.gz` |
| `vihdzp/rubik-lean4` | 11 | 0.04 MiB | `b8a5a09c` | `bundles/vihdzp__rubik-lean4.tar.gz` |
| `JOSHCLUNE/LeanHammer` | 10 | 0.04 MiB | `93ab54b6` | `bundles/JOSHCLUNE__LeanHammer.tar.gz` |
| `satnam6502/bird-meertens` | 10 | 0.07 MiB | `64d238c0` | `bundles/satnam6502__bird-meertens.tar.gz` |
| `google-deepmind/formal-papers-1990s` | 9 | 0.12 MiB | `cc99db48` | `bundles/google-deepmind__formal-papers-1990s.tar.gz` |
| `google-deepmind/formal-papers-2002` | 9 | 0.09 MiB | `330f9da3` | `bundles/google-deepmind__formal-papers-2002.tar.gz` |
| `Verilean/lean-tea-meta` | 8 | 0.02 MiB | `2ecdf20a` | `bundles/Verilean__lean-tea-meta.tar.gz` |
| `google-deepmind/formal-papers-1980s` | 8 | 0.05 MiB | `d38d5229` | `bundles/google-deepmind__formal-papers-1980s.tar.gz` |
| `kongtou20070406/proofline` | 8 | 0.04 MiB | `bab4f214` | `bundles/kongtou20070406__proofline.tar.gz` |
| `leanprover-community/LeanSearchClient` | 8 | 0.01 MiB | `ea7f49df` | `bundles/leanprover-community__LeanSearchClient.tar.gz` |
| `math-inc/strongpnt` | 8 | 0.26 MiB | `2f5835c3` | `bundles/math-inc__strongpnt.tar.gz` |
| `AxiomMath/AgreeToDisagree` | 7 | 0.02 MiB | `22f70edc` | `bundles/AxiomMath__AgreeToDisagree.tar.gz` |
| `kmill/lean4-raytracer` | 7 | 0.01 MiB | `205143b3` | `bundles/kmill__lean4-raytracer.tar.gz` |
| `model-checking/rust-lean-models` | 7 | 0.05 MiB | `ce44f026` | `bundles/model-checking__rust-lean-models.tar.gz` |
| `leanprover-community/lean4web` | 6 | 0.01 MiB | `65748d82` | `bundles/leanprover-community__lean4web.tar.gz` |
| `rkirov/category-theory-in-context-lean` | 6 | 0.01 MiB | `cae97fae` | `bundles/rkirov__category-theory-in-context-lean.tar.gz` |
| `stepchowfun/proofs` | 6 | 0.02 MiB | `d61d3506` | `bundles/stepchowfun__proofs.tar.gz` |
| `AxiomMath/gdm-formal-conjectures` | 5 | 0.01 MiB | `7944bd15` | `bundles/AxiomMath__gdm-formal-conjectures.tar.gz` |
| `GasStationManager/LeanTool` | 5 | 0.03 MiB | `1a4b5ef1` | `bundles/GasStationManager__LeanTool.tar.gz` |
| `dwrensha/tryAtEachStep` | 5 | 0.01 MiB | `8f80e610` | `bundles/dwrensha__tryAtEachStep.tar.gz` |
| `google-deepmind/formal-papers-1940s` | 5 | 0.08 MiB | `4c629031` | `bundles/google-deepmind__formal-papers-1940s.tar.gz` |
| `google-deepmind/formal-papers-2003` | 5 | 0.04 MiB | `c2841de8` | `bundles/google-deepmind__formal-papers-2003.tar.gz` |
| `leanprover/lean4-cli` | 5 | 0.02 MiB | `ede83ee5` | `bundles/leanprover__lean4-cli.tar.gz` |
| `math-inc/FrontierMathOpen-Hypergraphs` | 5 | 0.06 MiB | `0f5a301e` | `bundles/math-inc__FrontierMathOpen-Hypergraphs.tar.gz` |
| `wellecks/ntptutorial` | 5 | 0.01 MiB | `80f56388` | `bundles/wellecks__ntptutorial.tar.gz` |
| `AxiomMath/partial-regularity` | 4 | 0.04 MiB | `90e9fef3` | `bundles/AxiomMath__partial-regularity.tar.gz` |
| `Verilean/lean-tea-chuhan` | 4 | 0.02 MiB | `f25e1422` | `bundles/Verilean__lean-tea-chuhan.tar.gz` |
| `google-deepmind/formal-papers-1930s` | 4 | 0.04 MiB | `bc0b757b` | `bundles/google-deepmind__formal-papers-1930s.tar.gz` |
| `leanprover-community/doc-gen` | 4 | 0.01 MiB | `cf3d101a` | `bundles/leanprover-community__doc-gen.tar.gz` |
| `mirefek/lean-tactic-programming-guide` | 4 | 0.03 MiB | `a6c1b880` | `bundles/mirefek__lean-tactic-programming-guide.tar.gz` |
| `riccardobrasca/flt3` | 4 | 0.01 MiB | `e7f8239d` | `bundles/riccardobrasca__flt3.tar.gz` |
| `ulfjack/ryu` | 4 | 0.01 MiB | `4c0618b0` | `bundles/ulfjack__ryu.tar.gz` |
| `wellecks/llmstep` | 4 | 0.01 MiB | `88f4107d` | `bundles/wellecks__llmstep.tar.gz` |
| `google-deepmind/formal-papers-1950s` | 3 | 0.04 MiB | `af772a0f` | `bundles/google-deepmind__formal-papers-1950s.tar.gz` |
| `AxiomMath/dead-ends` | 2 | 0.04 MiB | `80fc9124` | `bundles/AxiomMath__dead-ends.tar.gz` |
| `AxiomMath/fel-polynomial` | 2 | 0.02 MiB | `0d2b549f` | `bundles/AxiomMath__fel-polynomial.tar.gz` |
| `AxiomMath/lattice-triangle` | 2 | 0.07 MiB | `102f7c7e` | `bundles/AxiomMath__lattice-triangle.tar.gz` |
| `AxiomMath/parity-differential` | 2 | 0.01 MiB | `2b7f3531` | `bundles/AxiomMath__parity-differential.tar.gz` |
| `AxiomMath/quadratic-dinv` | 2 | 0.03 MiB | `0cf4aefe` | `bundles/AxiomMath__quadratic-dinv.tar.gz` |
| `AxiomMath/ramanujan-tau-misses-primes` | 2 | 0.05 MiB | `58669f75` | `bundles/AxiomMath__ramanujan-tau-misses-primes.tar.gz` |
| `Sanexxxx777/ProofForge` | 2 | 0.01 MiB | `4c07d6fa` | `bundles/Sanexxxx777__ProofForge.tar.gz` |
| `dwrensha/lean4-maze` | 2 | 0.01 MiB | `fb7e61cb` | `bundles/dwrensha__lean4-maze.tar.gz` |
| `google-deepmind/formal-papers-1600s` | 2 | 0.03 MiB | `975a5188` | `bundles/google-deepmind__formal-papers-1600s.tar.gz` |
| `google-deepmind/formal-papers-1900s` | 2 | 0.02 MiB | `29b8066b` | `bundles/google-deepmind__formal-papers-1900s.tar.gz` |
| `google-deepmind/formal-papers-1910s` | 2 | 0.02 MiB | `4ece1f8d` | `bundles/google-deepmind__formal-papers-1910s.tar.gz` |
| `haruhisa-enomoto/mathlib4-all-tactics` | 2 | 0.00 MiB | `13430836` | `bundles/haruhisa-enomoto__mathlib4-all-tactics.tar.gz` |
| `hirosassa/lean-verify` | 2 | 0.00 MiB | `36f07761` | `bundles/hirosassa__lean-verify.tar.gz` |
| `lean-dojo/LeanDojo` | 2 | 0.01 MiB | `7a9f600b` | `bundles/lean-dojo__LeanDojo.tar.gz` |
| `leanprover-community/LeanProject` | 2 | 0.01 MiB | `a8514698` | `bundles/leanprover-community__LeanProject.tar.gz` |
| `math-inc/ZkLinalg` | 2 | 0.03 MiB | `ba8d295c` | `bundles/math-inc__ZkLinalg.tar.gz` |
| `openai/LongGapsBetweenPrimes` | 2 | 0.06 MiB | `03a1190d` | `bundles/openai__LongGapsBetweenPrimes.tar.gz` |
| `openai/PrimeGaps186` | 2 | 1.95 MiB | `61340d0b` | `bundles/openai__PrimeGaps186.tar.gz` |
| `InternLM/InternLM-Math` | 1 | 0.01 MiB | `eaead17b` | `bundles/InternLM__InternLM-Math.tar.gz` |
| `James-Hanson/junk-theorems-in-lean` | 1 | 0.01 MiB | `ad06d7d3` | `bundles/James-Hanson__junk-theorems-in-lean.tar.gz` |
| `andrejbauer/formalized-mathematics-in-lean` | 1 | 0.00 MiB | `eeb5dbcd` | `bundles/andrejbauer__formalized-mathematics-in-lean.tar.gz` |
| `google-deepmind/formal-papers-1500s` | 1 | 0.02 MiB | `b004af66` | `bundles/google-deepmind__formal-papers-1500s.tar.gz` |
| `google-deepmind/formal-papers-1700s` | 1 | 0.02 MiB | `8633ae19` | `bundles/google-deepmind__formal-papers-1700s.tar.gz` |
| `google-deepmind/formal-papers-1800s` | 1 | 0.02 MiB | `d139ab7d` | `bundles/google-deepmind__formal-papers-1800s.tar.gz` |
| `google-deepmind/formal-papers-1920s` | 1 | 0.02 MiB | `d2be8f87` | `bundles/google-deepmind__formal-papers-1920s.tar.gz` |
| `google-deepmind/formal-papers-1960s` | 1 | 0.01 MiB | `71ff313c` | `bundles/google-deepmind__formal-papers-1960s.tar.gz` |
| `google-deepmind/formal-papers-1970s` | 1 | 0.02 MiB | `640173bf` | `bundles/google-deepmind__formal-papers-1970s.tar.gz` |
| `google-deepmind/formal-papers-pre1500` | 1 | 0.01 MiB | `70c4fe22` | `bundles/google-deepmind__formal-papers-pre1500.tar.gz` |
| `leanprover/hex` | 1 | 0.01 MiB | `7750a15d` | `bundles/leanprover__hex.tar.gz` |
| `Goedel-LM/Goedel-Prover` | 0 | — | `d80349d9` | `empty_no_lean` |
| `deepseek-ai/DeepSeek-Prover-V2` | 0 | — | `e598a57e` | `empty_no_lean` |
| `harmonic-ai/aristotle` | 0 | — | `b122f1cb` | `empty_no_lean` |
| `mathlib-initiative/formalization.yaml` | 0 | — | `99c678e5` | `empty_no_lean` |
| `ricfulop/mit-cba-gigalean-corpus` | 0 | — | `81357d3f` | `empty_no_lean` |
| `teorth/erdosproblems` | 0 | — | `bfc2381f` | `empty_no_lean` |
