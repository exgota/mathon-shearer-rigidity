# Large induced Ramsey subgraphs of the Mathon–Shearer graph

**@exgota** · Preprint 0.2.1 · 11 December 2026 · Not peer reviewed

[Read the paper](paper.pdf) · [Review questions](REVIEW.md) · [Compare earlier results](prior_work.md) · [Download BibTeX](citation.bib) · [Typst source](paper.typ)

**Open for mathematical review.** The author directed this AI-assisted investigation. The arguments, code and manuscript were developed with AI. See [contributions and limits](#authorship-review-and-limitations). We welcome corrections, counterexamples and earlier references in [Issues](https://github.com/exgota/mathon-shearer-rigidity/issues). This draft makes no priority claim.

## What happens when points are removed?

The Mathon–Shearer graph has 204 vertices. Each vertex has 101 neighbors, and those neighbors contain neither a clique nor an independent set of size six. Call a set with this property *six-free*.

**Every six-free set with at least 91 vertices lies inside exactly one of those 101-vertex neighborhoods.** So if you find a six-free set of 91 vertices, the remaining ten vertices needed to reach 101 are uniquely determined as a set.

The proof gives a second way to see the restriction. Take 91 of the 102 points underlying the graph. Over each point choose one of its two copies. Swapping every choice at once preserves the colors. Among the resulting 2⁹⁰ choices up to that swap, exactly eleven work, one for each missing point. The same rule holds for every choice of 91 through 102 points.

| Question | Answer | Paper |
| --- | --- | --- |
| How many six-free sets of size *k* occur for 91 ≤ *k* ≤ 101? | 204 × binomial(101, *k*) labeled sets | Theorem 1 |
| Which switchings work on a fixed set of *n* points, 91 ≤ *n* ≤ 102? | Precisely the 102 − *n* missing rows, up to sign | Theorem 2 |
| Can eleven edge changes repair a switching on all 102 points? | No, for any switching or choice of edges | Corollary 6 |
| When can we rule out even 22 changes? | When at most eleven vertices meet every original monochromatic six | Proposition 8 |

This classifies subsets of one graph and switchings of one matrix. It leaves the unrestricted bound on R(6,6) unchanged. The threshold of 91 is sufficient. Its optimality is open here.

### Relation to prior work

[Mouhib’s switching study](https://doi.org/10.5281/zenodo.24861909) reports the order-101 and order-102 endpoints. Together with [Angeltveit and McKay’s bound](https://doi.org/10.1002/jgt.70029), those results already give the maximum and its 204 equality cases. Section 8 explains the deduction. The contribution investigated here is the uniform classification on smaller restrictions, including the unique extension and the consequences for edge changes. [The literature comparison](prior_work.md) describes the scope and limits of the search.

## Reproduce the paper

From a writable copy of this repository, run the following command. The standard check usually takes a few minutes on the tested Mac mini.

```sh
/bin/sh verify.sh
```

A successful run ends with `All Paley double checks passed.` It checks the hashes, recomputes the reference graph, proves the 40-point result two ways, checks every forbidden extension, proves the local maximum, verifies a complete cover up to the stated symmetry and executes the separate audit. The checks are deterministic. Verification needs a POSIX shell, shasum, mktemp, Python 3.11 or later with its standard library, and a C++20 compiler. Set CXX to a compiler executable if c++ is unavailable. There is no network access, SAT solver or Lean dependency during replay.

- **Check the maximum and all maximizers.** Run `/bin/sh verify.sh --maximum`. See the last paragraph of §4 for the proof that the covering computation is unnecessary here. This command checks the core proof, extensions, geometry and the local 21-point exclusion. It does not establish the 91-point threshold or the edit results.
- **Additional exhaustive comparison.** Run `/bin/sh verify.sh --forward`. The extra pass checks all 171,200,862,756 tuples after fixing three omissions, without the sixfold reduction. Budget about ten extra minutes on the tested machine.
- **Build the PDF.** Run `typst compile paper.typ paper.pdf` in a working copy. Rebuilding or changing any files can invalidate the frozen checksums. Use the original package to verify the supplied bytes.

Tested on an Apple M4 Mac mini with macOS 27.0.1, Python 3.15.2, Apple Clang 21.0.0 and Typst 0.15.1. Each check used one CPU thread. The original exhaustive checks took about 92 seconds for inverse coverage and 557 seconds for forward coverage. The independent audit took about 10 seconds. Timings vary with load.

### macOS toolchain compatibility

If the linker reports an unknown architecture in a system `.tbd` file, check whether the Command Line Tools SDK is newer than the linker. On the second test machine, selecting the SDK bundled with Xcode fixed that mismatch for this command alone.

```sh
SDKROOT="$(DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer xcrun --sdk macosx --show-sdk-path)" /bin/sh verify.sh
```

## Reading the proof data

1. The signs on the 40-point set fix the sign at infinity to +1. The input in `certificate/rigidity.cnf` excludes 62 allowed rows and forbids 8,848 bad patterns. The Python checker validates the premises and 14,187 reverse unit propagation steps ending with the empty clause in `rigidity.lrat`. Only unit implications and conflicts are needed. The C++ enumeration does not read the clauses.
2. The 3,906 records in `extensions.bin` are eight bytes apiece. The fields are row index, extra point, sign bit (1 for positive) and five witness points. The checker requires every forbidden triple exactly once. Field labels are 0 through 100, with infinity encoded as 101. Only the finite control graph in `paley_101.json` uses one-based labels.
3. The file `certificate/projective_maps.bin` contains exactly 4,096 triples of unsigned bytes (12,288 bytes). Each triple gives the pole, offset and nonzero numerator in §3. Both coverage programs validate the complete file and reject truncation or trailing data. The default cover checks 40,946,790,852 cases after the second symmetry reduction. These cases can repeat orbits. They count neither arbitrary graphs nor pairwise inequivalent colorings.
4. The neighborhood upper bound uses cyclic prefixes in `certificate/verify_neighborhood.cpp`. An alternative computation in [independent_checks.py](independent_checks.py) fixes a square and checks the two pools of possible neighbors without cyclic pruning. It also samples 8,783 deletion sets, verifies the transferred 3,906 witnesses, tries their opposite signs and checks the edit inequalities. The sample supplements the exhaustive cover. It cannot replace it.
5. Under the hypothesis of Proposition 8, both the integer checker and the separate rational-arithmetic audit test edits through 22. At 20, 21 and 22 removed vertices the strict spectral estimate gives at least 55, 64 and 73 same-color pairs respectively. The minimum margin in the surviving five-set cases is 432. The unrestricted edit obstruction in Corollary 6 remains eleven.
6. The anchored contradiction and the [four-, five- and six-set identities](counting.md) are separate cross-checks. The projective proof of rigidity uses neither. To repeat the secondary power-of-four calculation run `c++ -O3 -std=c++20 certificate/check_neighborhood.cpp -o check_neighborhood && ./check_neighborhood 20 21` in a scratch copy. Expect a witness at 20 and none at 21.

[Certificate output](evidence/certificate_replay.txt) includes the secondary neighborhood calculation. [Forward output](evidence/forward_coverage.txt) records the original 557-second exhaustive benchmark on the same 4,096 maps. [Audit output](evidence/independent_replay.txt) includes the current binary digests. The [package manifest](SHA256SUMS) covers the paper, source and data, including the separate [proof manifest](certificate/proof.sha256). These checksums detect changes relative to this snapshot.

## Regenerating inputs

Copy the three Python files under [generation](generation/) to an empty directory and run the following from there. These optional commands create new working files. They are unnecessary for verification.

```sh
python3 -I -B sign_constraints.py
python3 -I -B rigidity_certificate.py
python3 -I -B projective_blocks.py
cadical --plain --lrat --no-binary rigidity.cnf rigidity.lrat
```

The discovery run used CaDiCaL 2.1.2. Its expected exit code for this last command is 20. Use the same command form for the supplied anchor formulas of orders 5, 17 and 101. The satisfiable control at order 5 and target 4 is separate. The proof bytes can depend on solver version. The replay validates the proof itself, so discovery does not need to be deterministic across solver versions.

## Authorship, review and limitations

@exgota selected the research problem, directed the investigation and set the computing limits. OpenAI Codex (GPT-6.3 Astra) developed the arguments, wrote the programs and drafted the manuscript. A separate GPT-6.2 Sol review contributed the 22-change argument and the independent checker. Claude Fable 5.2 independently recomputed the 40-point and neighborhood results and sampled the covering. The full forward and inverse cover checks belong to the same project. Independent reproduction of that entire cover and human mathematical review are still desirable.

The verification relies on the mathematical reductions, the supplied source, its compiler and interpreter, and the hardware. Only the reference Paley coloring was separately verified in Lean. The structural theorems here have no Lean proof.

A six-free signing on 91 points that is not a row restriction, a missed normalized omission tuple, or an error in the two-copy argument would directly challenge the result. When reporting a possible error, include the exact vertex labels, signs or omission tuple and the checker version.

## Cite this version

@exgota. *Large induced Ramsey subgraphs of the Mathon–Shearer graph.* Preprint 0.2.1, 11 December 2026. [BibTeX](citation.bib) · [Citation File Format](CITATION.cff) · [Bibliography](references.bib)
