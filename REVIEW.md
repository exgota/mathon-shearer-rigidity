# Verification

Run from a writable copy of the repository. Requirements are a POSIX shell, `shasum`, `mktemp`, Python 3.11 or later and a C++20 compiler. Set `CXX` to the compiler executable if needed. Verification runs offline and requires no solver.

| Command | Scope |
| --- | --- |
| `/bin/sh verify.sh` | Full verification with symmetry reduction and supplementary checks |
| `/bin/sh verify.sh --forward` | Full verification plus an exhaustive pass without the sixfold reduction |
| `/bin/sh verify.sh --maximum` | Maximum size and all maximizers, omitting the cover and edit conclusions |
| `/bin/sh verify.sh --checksums` | [Package](SHA256SUMS) and [certificate](certificate/proof.sha256) hashes only |

The two full modes end with `All Paley double checks passed.` Allow a few minutes for the default run and about ten additional minutes for the forward pass on an Apple M4 Mac mini.

## Proof checks

- **Lemma 3.** [Direct enumeration](certificate/enumerate_rigidity.cpp) visits 2,852,742 prefixes and leaves 62 signings. The [Python checker](certificate/verify_rigidity.py) checks 8,848 forbidden patterns, excludes the 62 rows, replays 14,187 derivations ending in the empty clause and verifies all 3,906 forbidden extensions. It also counts 36,360 fives and zero sixes per color in the Paley graph.
- **Lemma 4.** The [inverse check](certificate/verify_coverage.cpp) covers 40,946,790,852 normalized tuples, possibly repeating orbits. The [forward check](certificate/check_coverage.cpp) covers all 171,200,862,756 tuples after fixing three of eleven omissions. Both use the same 4,096 maps. Neither establishes coverage for twelve omissions.
- **Lemma 5.** The [prefix search](certificate/verify_neighborhood.cpp) checks 1,800 red fours, 960 blue fives and 1,439,729 branching nodes. The [second search](certificate/check_neighborhood.cpp) must find a set of size 20 and exclude size 21. Both run by default.
- **Proposition 8.** The [geometry checker](certificate/verify_geometry.py) verifies the neighborhood maps, clique incidences and edit inequalities. The 22-change bound requires a set of at most eleven vertices meeting every original monochromatic six.

The [separate checks](independent_checks.py) include a neighborhood search without cyclic pruning, a rational check of the edit inequalities and a sample of 8,783 deletion sets. The sample supplements the exhaustive cover. The [one-vertex obstruction](certificate/verify_anchor.py) and [counting identities](counting.md) are additional checks outside the rigidity proof.

[Archived certificate run](evidence/certificate_replay.txt) · [Forward pass](evidence/forward_coverage.txt) · [Separate checks](evidence/independent_replay.txt) · [Prior work](prior_work.md)

The logs record the original runs. The default replay now checks the reported pattern, prefix, clique and branching counts and runs both neighborhood searches. The proof inputs and both coverage programs are unchanged.

## Data formats

Field labels run from 0 through 100. Infinity is 101. Only `paley_101.json` uses one-based labels.

- `extensions.bin` contains eight-byte records giving the row, extra point, sign bit (1 for positive) and five witness labels.
- `projective_maps.bin` contains 4,096 three-byte records giving the pole, offset and nonzero numerator in §3 of the [paper](paper.pdf).
- `rigidity.cnf` fixes the sign at infinity to +1. Variable *i* + 1 represents a positive sign at point *i*. The proof is in `rigidity.lrat`.

## Build the paper

Build separately to preserve the supplied PDF and bibliography checksums.

```sh
mkdir -p build
cp paper.tex references.bib build/
(cd build && latexmk -pdf -halt-on-error paper.tex)
```

Alternatively, in `build/`, run `pdflatex paper.tex`, `bibtex paper` and `pdflatex paper.tex` twice more.

Run `python3 -I prepare_archives.py` at the repository root to verify the supplied files and create the arXiv source and Zenodo verification archives in `dist/`.

## Regenerate inputs (optional)

Copy the three scripts in [generation](generation/) to an empty directory. From that directory run

```sh
python3 -I -B sign_constraints.py
python3 -I -B rigidity_certificate.py
python3 -I -B projective_blocks.py
cadical --plain --lrat --no-binary rigidity.cnf rigidity.lrat
```

CaDiCaL 2.1.2 returns 20 for the unsatisfiable formula. Use the same command form for the anchor formulas of orders 5, 17 and 101. Proof bytes may vary by solver version.
