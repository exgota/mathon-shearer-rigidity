# Questions for reviewers

Thank you for reading [the preprint](paper.pdf). A check of a single step would be useful. Please open an [issue](https://github.com/exgota/mathon-shearer-rigidity/issues) with the section, your reasoning and, if relevant, the exact counterexample or program output. Indicate which version you read and whether you used the supplied code, a separate calculation or a hand argument.

The claim concerns the **fixed 204-vertex Mathon–Shearer graph**. A set is six-free if it has neither a clique nor an independent set of size six. The proposed classification leaves the unrestricted Ramsey bound unchanged.

## Where a gap would matter most

1. **Coverage in Lemma 4.** Can every omission pattern be normalized as claimed? Does the sixfold reduction work without assuming closure of the finite map list under that symmetry? Both exhaustive programs came from this project. An independent implementation or a missed tuple would be particularly useful.
2. **Both copies of a point.** Does §4 correctly bound these sets by 84? Does the proof establish uniqueness of the extending open red neighborhood as well as existence?
3. **Earlier work.** Section 8 explains how the cases of order 101 and 102 already give the maximum and its equality cases. Is there a prior result implying the classification on 91–100 points, or either edge-edit bound? The [literature comparison](prior_work.md) documents what was checked and which full texts were unavailable.
4. **Edge changes.** Is Corollary 6 valid for any eleven changes? Proposition 8 reaches 22 only when at most eleven vertices together meet every original monochromatic six. Does the argument cover every case under that hypothesis?

## Checking the computations

See [reproduction instructions](README.md#reproduce-the-paper) for requirements, timing and the scope of each run. From a writable checkout, the default command is

```sh
/bin/sh verify.sh
```

For the additional exhaustive pass without the sixfold reduction, run `/bin/sh verify.sh --forward`. Both modes should finish with `All Paley double checks passed.`

Replaying the code tests the supplied computations. The mathematical reductions and their translation into the programs still need scrutiny. The structural theorems have no Lean formalization. [The contribution statement](README.md#authorship-review-and-limitations) identifies the human and AI roles.
