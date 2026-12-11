# Counting monochromatic fours, fives and sixes

These identities are supplementary. The rigidity proof does not use them. [Mouhib](https://doi.org/10.5281/zenodo.24861909) already gives the switching mean and the coherent six-set count. We detail the higher-order terms for this matrix without claiming priority for the counting method.

Let H_k be the family of k-subsets whose triangle edge products are all the same in the order-102 conference matrix. Let h_k(d) count the monochromatic k-sets in the coloring with sign vector d. Write N_k for the size of H_k. For T in H_4, let b(T) and c(T) count members of H_5 and H_6 containing T respectively.

For any even set T in H_4 or H_6 choose signs s making T monochromatic. Put

    w(T,d) = product over i in T of (s_i d_i).

The product is well defined because the two possible s differ by a common sign. The exact identities are

     8 h_4(d) = N_4 + sum over T in H_4 of w(T,d)
    16 h_5(d) = N_5 + sum over T in H_4 of b(T) w(T,d)
    32 h_6(d) = N_6 + sum over T in H_4 of c(T) w(T,d)
                    + sum over S in H_6 of w(S,d).

**Proof.** On a coherent k-set S put y_i = s_i d_i. It is monochromatic precisely when all y_i are +1 or all are −1. The indicator is therefore

    [product (1+y_i) + product (1−y_i)] / 2^k.

The odd terms cancel. Every pair term on S is a C_ij d_i d_j where a is the common triangle product on S. For each fixed pair, a projective map fixing both points and reversing triangle products pairs the two color classes in equal numbers. To construct it, send the ordered pair to zero and infinity, multiply by a nonsquare, then undo the first map. The row sign factors cancel in triangle products. Thus the degree-two contributions sum to zero. The remaining degree-four products restrict consistently to their four-subsets by uniqueness up to common sign. Counting appearances gives the stated weights. The degree-six contribution appears only at k=6.

By conditioning on a distinguished point, `k N_k = 102 h_(k−1)(P)`, where the right side counts monochromatic (k−1)-sets of the finite Paley graph. This follows by sending the distinguished point to infinity. Conversely each such coherent k-set contributes two monochromatic selections of vertices in the doubled graph. Independent uniformly random signs give `E h_k = N_k/2^(k−1)`. A common sign reversal has no effect, so fixing the sign at infinity gives the same mean.

| k | h_(k−1)(P) | N_k | mean h_k | monochromatic k-sets in the 204-vertex double |
|---|---:|---:|---:|---:|
| 4 | 40,400 | 1,030,200 | 128,775 | 2,060,400 |
| 5 | 106,050 | 2,163,420 | 135,213.75 | 4,326,840 |
| 6 | 72,720 | 1,236,240 | 38,632.5 | 2,472,480 |

## A shorter exact relation

The check in check_counts.cpp gives just four pairs (b,c) for coherent four-sets, each occurring 257,550 times. The pairs are (10,14), (10,16), (10,18), (12,24). Write W_j for the sum of w over coherent fours with c=j, and V for the sum of w over coherent sixes. The weights satisfy c=4b−24 except for deviations of −2 and +2 at j=14 and 18. Substitution gives

    h_6 = 2 h_5 − 6 h_4 + 540,855 + [2(W_18 − W_14) + V] / 32.

This has a direct statistical interpretation as well. Under uniform independent signs, w on a support is a fixed sign times the product of the signs at its points. Products on distinct nonempty supports have expectation zero and are orthogonal in mean square. The bracket is therefore orthogonal to constants, h_4 and h_5, since both sets of exceptional fours have the same size and b=10. Consequently `2 h_5 − 6 h_4 + 540,855` is a least-squares affine predictor of h_6 on the entire family. Its exact mean squared error is

    [4 × (257,550 + 257,550) + 1,236,240] / 32² = 3,296,640 / 1,024.

That is a root mean squared error below 57. It is not a uniform pointwise error bound. For example, the all-positive signs give h_4=126,250, h_5=125,745 and h_6=36,360, an error of 1,515. The identities apply to this switching family. The means give no lower bound for an individual switching.
