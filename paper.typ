#let paper-title = "Large induced Ramsey subgraphs of the Mathon–Shearer graph"
#let author-name = "@exgota"
#set document(title: paper-title, author: author-name, date: none)
#let ink = rgb("#19232c")
#let accent = rgb("#165451")
#let muted = rgb("#4a6161")
#let label(body) = text(font: "Libertinus Serif", fill: accent, weight: "semibold", size: 9pt, tracking: 0.9pt, body)
#set page(paper: "a4", margin: (top: 24mm, bottom: 22mm, x: 23mm),
  header: context {
    if counter(page).get().first() > 1 {
      text(fill: muted, size: 9pt)[Paley switching at order 102 #h(1fr) Combinatorics]
      v(2pt)
      line(length: 100%, stroke: 0.4pt + muted)
    }
  },
  footer: context [
    #line(length: 100%, stroke: 0.4pt + muted)
    #v(3pt)
    #text(fill: muted, size: 9pt)[Preprint 0.2.1 · 11 December 2026 · Not peer reviewed #h(1fr) #counter(page).display("1 / 1", both: true)]
  ])
#set text(font: "Libertinus Serif", size: 11.8pt, fill: ink, lang: "en")
#set par(justify: true, leading: 0.62em, spacing: 0.83em)
#show math.equation: set text(fill: ink)
#show heading.where(level: 1): set text(size: 18pt, fill: accent, weight: "semibold")
#show heading.where(level: 2): set text(size: 13pt, fill: accent, weight: "semibold")
#show raw: set text(size: 0.89em)
#show link: set text(fill: accent)
#let result(title, body) = block(breakable: false, inset: (left: 11pt, y: 4pt), stroke: (left: 1.4pt + accent))[
  #text(fill: accent, weight: "bold")[#title] #body
]
#let done = box(width: 0.62em, height: 0.62em, stroke: 0.65pt + accent)

#label[DISCRETE MATHEMATICS   /   RESEARCH NOTE]
#v(9pt)
#block(width: 100%)[
  #set par(leading: 0.24em, justify: false)
  #text(size: 25pt, weight: "semibold")[Large induced Ramsey subgraphs \ of the Mathon–Shearer graph]
]
#text(size: 13pt, fill: accent)[Rigidity of Paley switchings after up to eleven deletions]

#text(size: 12pt, weight: "semibold", author-name)
#v(3pt)

*Abstract.* Consider the 204-vertex Taylor graph obtained by doubling the Paley graph of order 101. We prove that every vertex set of size at least 91 avoiding both a six-clique and an independent six-set lies in a unique open red neighborhood. On every restriction of the associated 102-point conference matrix to $n >= 91$ points, precisely $102-n$ switchings up to sign avoid a monochromatic six. A rigid 40-point configuration and a finite covering prove the result. After any switching on all 102 points, eleven arbitrary edge changes still cannot remove every monochromatic six. We give a sufficient condition for the same conclusion with 22 changes. The unrestricted Ramsey bound is unchanged.

= 1. The question

Color edges red and nonedges blue. Call a vertex set _six-free_ if it has no six vertices whose fifteen pairs all have one color. Write $P$ for the Paley graph on $F = bb(F)_(101)$, where a difference between distinct vertices is red precisely when it is a square. This classical graph is six-free @doubling and witnesses $R(6,6) >= 102$. To raise that lower bound by one, one needs a six-free coloring on 102 vertices.

The Mathon–Shearer graph $G$ @shearer @mathon is the Taylor graph on 204 vertices. Each open red neighborhood induces $P$ @brouwer. Xu, Xie and Radziszowski @induced use an induced $P$ in construction (15). We ask a converse question. Must every sufficiently large six-free subset lie inside such a neighborhood?

#result[Theorem 1.][Every six-free subset of $G$ of size at least 91 lies in exactly one open red neighborhood. The largest such sets are the 204 neighborhoods, each of size 101. For $91 <= k <= 101$ the number of labeled six-free $k$-subsets of $G$ is $204 binom(101,k)$.]

== From the full graph to every restriction

Mouhib @mouhib reports uniqueness of the six-free switching of $P$ and nonexistence on the full 102-point switching class. He also observes a missing-point pattern on sampled restrictions of the Paley graph of order 17 (p. 3). A short argument gives the maximum and its equality cases from earlier results (§8). Our focus is the entire range from 91 through 100, where the new question is whether every six-free set extends to a maximum one.

For example, on any specified 91 points, eleven of the $2^90$ switchings work. Each corresponds to one missing point. Sections 2–3 prove this for every choice of the points. Section 4 handles sets taking both copies of a point. Sections 5–6 apply the classification to edge changes.

#pagebreak()
= 2. A signing determined by a missing point

Put $X = F union {infinity}$. Let $chi$ be the quadratic character of $F$, with $chi(0)=0$. Define a symmetric matrix $C$ on $X$ by $C_(i j)=chi(i-j)$ on finite indices, $C_(i infinity)=C_(infinity i)=1$ for finite $i$, and $C_(infinity infinity)=0$. Symmetry follows since $-1$ is a square. A _switching_ on $U subset.eq X$ assigns signs $d_i in {plus.minus 1}$ and gives the pair $i,j$ color $d_i C_(i j) d_j$, with $+1$ red. Negating every sign leaves the coloring unchanged.

The vertices of $G$ are $(i,s)$ with $i in X$ and $s in {plus.minus 1}$. Vertices over distinct points have pair color $s C_(i j) t$ for signs $s,t$, and the two copies of a point form a blue pair. This agrees with §6 of Freitas Ramos, Hulak and de Queiroz @regular after interchanging the two copies at infinity. A set taking at most one copy of each point is precisely a switching on its projection.

#result[Theorem 2 (rigidity).][Suppose $|U| >= 91$. A switching on $U$ is six-free if and only if there exist $c in X without U$ and $e in {plus.minus 1}$ such that $d_i=e C_(c i)$ for every $i in U$. For a specified signing the pair $(c,e)$ is unique. Modulo common reversal, exactly $102-|U|$ signings work.]

== Signed rows and neighborhoods

For distinct finite $i,j$, the finite part of their row inner product is
$ sum_(x in F without {j}) chi((x-i)/(x-j)) = -1. $
The ratio takes every field value except 1 exactly once. The last coordinate adds one, and every finite row is orthogonal to the infinity row since $sum_(x in F) chi(x)=0$. Each row has squared length 101. Thus $C^2=101 I$. Outside their zero positions, distinct rows agree on 50 entries and disagree on 50. Two different signed rows therefore agree on at most 50 nonzero entries, proving uniqueness.

The open red neighborhood of $(c,e)$ consists of the 101 vertices $(i,e C_(c i))$ with $i!=c$. It is a copy of $P$. For $c=infinity$ the labels already give the isomorphism. For finite $c$, send $i$ to $1/(i-c)$ and infinity to zero. The character of the new difference is $C_(c i) C_(i j) C_(c j)$, also for a pair involving infinity. To verify $P$, start with all finite points and repeatedly select a point and retain only its larger neighbors in the target color. This counts each clique once, giving 36,360 fives and zero sixes in each color. This proves sufficiency.

The open blue neighborhood of $(c,e)$ consists of $(c,-e)$ and the 101 red neighbors of $(c,-e)$. A red five among these neighbors completes a red six with $(c,-e)$.

== Moving the coordinates

Represent $i$ by the column $v_i=(i,1)^T$ if finite and $v_infinity=(1,0)^T$ otherwise. Then $C_(i j)=chi(det(v_i,v_j))$, including the infinity entries because $chi(-1)=1$. Let an invertible two-by-two matrix $M$ induce a fractional linear map $g$ by $M v_i=lambda_i v_(g(i))$. Taking determinants of two columns gives
$ C_(g(i) g(j)) = a h_i h_j C_(i j) quad (a,h_i in {plus.minus 1}). $
Here $a=chi(det M)$ and $h_i=chi(lambda_i)$. If the signing on $g(U)$ is $d$, assign $d'_i=h_i d_(g(i))$ on $U$. This preserves all pair colors up to the common factor $a$. In particular if $d_(g(i))=e C_(g(c) g(i))$ then $d'_i=e a h_c C_(c i)$. Both the six-free condition and the signed-row description therefore pass in either direction.

#pagebreak()
= 3. From one configuration to every large set

Let $A = {infinity,0,1,dots,38}$. Two finite calculations establish necessity in Theorem 2.

#result[Lemma 3.][Let $A subset.eq U subset.eq X$. For every six-free signing $d$ on $U$ there is a unique pair $c in X without U$, $e in {plus.minus 1}$ such that $d_i=e C_(c i)$ for all $i in U$. The same holds with $A$ replaced by any fractional linear image of $A$.]

*Proof.* First consider $A$ itself. Negate all signs if necessary to set $d_infinity=1$. On a given six-set, choose a pivot $p$, its sign $d_p$ and the target color $a$. Each other sign must be $a d_p C_(p i)$ to give that color. Test all fifteen pairs and retain the patterns that work and respect the fixed infinity sign. This gives 8,848 forbidden patterns on six-subsets of $A$.

In the order $0,1,dots,38$, try both signs at each step and discard a branch when it completes a forbidden pattern. Including the root, the enumeration visits 2,852,742 prefixes. Exactly 62 signings survive, equal to the restrictions of the 62 rows indexed by $c in X without A$. The checker verifies that these restrictions are distinct. This last check is necessary since $|A| < 51$.

Fix such a row $c$. For $x in X without A$ with $x!=c$, the wrong sign $-C_(c x)$ gives a monochromatic six with five points of $A$. For $x=c$, both signs do. The certificate lists five witnessing labels for each of the $62(61+2)=3 thin 906$ forbidden choices. Checking all fifteen pairs in each record forces the same row on the entire superset and forces $c$ to remain absent. By §2 the conclusion up to common reversal holds on any set containing a fractional linear image of $A$. #done

*One witness.* Take row 39 and try adding point 40 with negative sign. On the points $2,4,10,22,38$ the row signs are $(+1,-1,-1,+1,+1)$ respectively. The ten switched pairs between these five points are red. With the proposed negative sign, all five new pairs to 40 are red as well. Thus point 40 must take its positive row sign. This is the second eight-byte record of #raw("extensions.bin").

#result[Lemma 4.][For every $U subset.eq X$ with $|U|=91$ there is a fractional linear map $g$ of $X$ such that $g(A) subset.eq U$.]

*Proof.* Send three of the eleven omitted points to $infinity,0,1$ in order by translated inversion if needed, then translation and scaling. The other eight omissions form an arbitrary eight-subset of the integers from 2 through 100. The certificate specifies 4,096 maps
$ g(x) = b + u/(x-p), quad g(p)=infinity, quad g(infinity)=b, $
with $p in {39,dots,100}$ and $u!=0$. Each map is bijective. Verify directly that each $g(A)$ avoids $infinity,0,1$. For each remaining point $x$, let $L_x$ be the list of map indices for which $x$ lies outside $g(A)$.

For every increasing eight-tuple intersect the eight lists and test nonemptiness. One surviving index exhibits a copy avoiding all eleven omissions. The forward enumeration checks all $binom(99,8) = 171 thin 200 thin 862 thin 756$ tuples. Section 7 describes a shorter replay by inverse images. Undoing the normalization gives the claimed image in the original set. #done

*Proof of Theorem 2.* For $|U|>=91$, choose any 91 points of $U$. Lemma 4 supplies the configuration inside them. Apply Lemma 3 to the entire set $U$, then use uniqueness and sufficiency from §2. Each missing point gives one signing up to reversal. #done

#pagebreak()
= 4. Excluding two copies of a point

A switching chooses at most one vertex over any point. To pass to arbitrary induced subsets of $G$ we must rule out taking both copies. The argument reduces to a smaller problem inside one neighborhood of the finite Paley graph.

#result[Lemma 5.][Let $H$ be the subgraph of $P$ induced by the 50 nonzero squares. The maximum size of a subset of $H$ containing neither a red four nor a blue five is 20.]

*Proof.* A witness of size 20, listed by its field labels, is
#align(center)[
  $1, 5, 9, 13, 16, 17, 20, 25, 36, 43, 45, 49, 56, 64, 78, 80, 82, 85, 87, 95.$
]

For the upper bound, order the squares as the powers of 22 modulo 101. The checker verifies $22=27^2$ in the field and multiplicative order 50. Multiplying by a square preserves both colors, so cyclic shifts preserve validity.

Suppose a valid 21-set exists. For the membership bit $b_i$ of the $i$th point put $w_i=50 b_i-21$. The weights sum to zero. Rotate the word to begin immediately after a minimum partial sum. All new partial sums are nonnegative, including those that wrap through the end of the original word. Thus for every prefix of length $j$ the number $m_j$ of selected points satisfies
$ 50 m_j >= 21 j. $

List the 1,800 red fours and 960 blue fives in $H$ by increasing indices. Store each under its last index. For every prefix satisfying the inequality, try excluding the next point and try including it unless that would complete a stored set. Discard any child violating the prefix inequality. Reaching 21 selections suffices for success since the remaining entries can all be zero. The checker visits 1,439,729 branching nodes and finds no such prefix. The rotation argument proves completeness. A second search uses powers of 4 and extends increasing lists of selections, giving the same bound. #done

== Proof of Theorem 1

A subset $B$ of $P$ with no monochromatic five has size at most 41. Otherwise, some vertex in $B$ has at least 21 neighbors in $B$ of one color. Translate it to zero and, if necessary, multiply by a nonsquare to make that color red. Those 21 neighbors lie in $H$. They contain no red four, since that four would extend through zero, and no blue five. This contradicts Lemma 5.

If a six-free set $W$ in $G$ contains both copies of $c$, partition the remaining vertices by which of these two copies they meet in red. Each part is inside a red neighborhood, hence inside a copy of $P$. A red five in a part extends by its red neighbor over $c$, and a blue five by the opposite copy. It follows that $|W| <= 2 + 2 dot 41=84$.

Consequently a six-free set of size at least 91 projects injectively to $X$. Theorem 2 places it in a unique open red neighborhood. Each of the 204 such neighborhoods is six-free of order 101, and distinct ones intersect in zero or 50 vertices. Counting their $k$-subsets now gives Theorem 1. #done

*Shorter verification of the maximum.* To classify just the largest sets, the large coverage calculation can be omitted. After the two-copy case is excluded, a set of 101 or more vertices projects onto $X$ with at most one point missing. A translation moves a missing finite point to 39. If the missing point is infinity, first invert, then translate. This places $A$ inside the projection. Lemma 3 now suffices.

#pagebreak()
= 5. Stability under edge recoloring

Choosing all 102 signs yields $2^101$ distinct colorings since common reversal is the only redundancy. A coloring on all of $X$ cannot be six-free by Theorem 2. We can allow additional changes to individual pairs, with no algebraic restriction on the result.

#result[Corollary 6.][For every signing on $X$ and every set of at most eleven pairs, reversing the colors on those pairs leaves a monochromatic six.]

*Proof.* Suppose a set $E$ of changes produces a six-free coloring. Fix any $v in X$. For each pair of $E$, choose an endpoint different from $v$. Remove the selected endpoints and let $U_v$ be the remaining set. Then
$ v in U_v, quad |U_v| >= 102 - |E| >= 91, quad E inter binom(U_v,2) = emptyset. $
On $U_v$ the original switching and the repaired coloring agree. The original signs must therefore agree on $U_v$ with a signed row whose index is outside $U_v$.

Any two such sets intersect in at least $91+91-102=80$ points. Different signed rows agree on at most 50 nonzero entries, so the same signed row works for every $v$. Its index must be absent from the union of the $U_v$. But that union contains every point, a contradiction. #done

== Counting switchings by deletion distance

For a full signing $d$, let $tau(d)$ be the fewest points whose deletion destroys every monochromatic six. For a signed row $(c,e)$ put
$ T(c,e) = {c} union { i in X without {c} : d_i != e C_(c i) }. $

Deleting $T(c,e)$ always works. Conversely, if a deletion set of size at most eleven works, its complement satisfies Theorem 2, so the deletion set contains some $T(c,e)$. At most one such $T(c,e)$ has size at most eleven, by the same 80-point overlap argument. When $tau(d)<=11$, this gives a unique smallest deletion set contained in every successful deletion set of size at most eleven.

#result[Corollary 7.][For $1<=j<=11$, exactly $204 binom(101,j-1)$ signings up to common reversal have $tau(d)=j$.]

*Proof.* Choose the missing row index in 102 ways. Normalize its common sign to $+1$, choose the $j-1$ disagreements among the other 101 positions, and choose either sign at the missing point. The unique signed row within this distance makes the count exact. #done

*Why the extra sign matters.* For $j=1$ the complement of a single point must agree exactly with its row. Either sign can be chosen at the omitted point. One choice makes every incident pair red and the other makes every incident pair blue. This gives $2 dot 102=204$ switchings at distance one.

== Consequence for extensions

Proposition 7.4 of @regular excludes a six-free graph on at least 102 vertices containing an induced 94-point restriction of $P$. By Theorem 1, the same exclusion holds for an induced 94-point restriction of $G$. Indeed, if the restriction is itself six-free, it lies inside a copy of $P$. This implication uses the cited preprint. Theorems 1 and 2 and Corollaries 6 and 7 are independent of it.

#pagebreak()
= 6. A stronger bound near a signed row

#set text(size: 11.4pt)
#set par(leading: 0.58em)

#result[Proposition 8.][Suppose $tau(d)<=11$. After at most 22 individual edge changes, the switching $d$ still contains a monochromatic six. The same holds for any number of changes if each vertex is incident with at most two changed pairs.]

*Proof.* Use the unique signed row $(c,e)$ of §5. Write $delta=tau(d)-1<=10$ for the number of disagreements off $c$. The $101-delta$ agreeing points lie in a copy of $P$ and meet $c$ in the same color $a=d_c e$. Suppose a successful repair has $k$ changed pairs, of which $q$ meet $c$. Put $m=k-q$.

In the full row copy of $P$ on $X without {c}$ remove the disagreements and every agreeing point whose pair to $c$ changes. Write $R$ for the removed set, $r=|R|<=delta+q$. Every surviving five of color $a$ must contain a changed pair, since it otherwise completes a six with $c$. Before removal there are 36,360 such fives, 1,800 through each point and 144 through each pair of color $a$. The first two counts appear in @lemonidis, Table B.1. The checker enumerates the fives and verifies all three counts. Necessarily
$ 36 thin 360 <= 1 thin 800 (delta+q) + 144 m. $

If each vertex meets at most two changes then $q<=2$ and $k<=102$. The right side is at most 36,000, a contradiction. Now let $k<=22$. For $q<=9$ the right side is at most 36,072. Thus $q>=10$ and $m<=12$.

If $m<=10$, then $delta=0$. Indeed, given any discrepancy $t$, delete $c$ and one endpoint of each off-center change, always avoiding $t$. The remaining pairs are unedited, so this deletes every original monochromatic six with at most eleven points. That contradicts §5 because the deletion set omits $t$. Hence $r<=21$ when $q<=11$, and $r<=q$ when $q>=12$. In particular $r=22$ requires $m=0$.

== Counting the surviving fives

Let $E_R$ count the pairs of color $a$ in $R$. For a five meeting $R$ in $j$ points, the indicator of a nonempty intersection is at most $j - (2/5) binom(j,2)$. The expression is zero for $j=0$ and at least one for $1<=j<=5$. Summing over fives counts each removed vertex 1,800 times and each same-color pair 144 times. Thus at least
$ 36 thin 360 - 1 thin 800 r + (288/5) E_R $
fives survive. Use the isomorphism of §2 to identify the row copy on $X without {c}$ with $P$ on $F$, transporting $R$ by the same map. In these coordinates $B=a C_(F F)$ has off-diagonal entry $+1$ exactly on pairs of color $a$. Then $B bold(1)=0$ and $B^2=101 I-J$, where $J$ is all ones. For $z=bold(1)_R-(r/101) bold(1)$ the Cauchy–Schwarz inequality gives
$ 4 E_R-r(r-1) = z^T B z >= -sqrt(101) norm(z)^2 = -r(101-r)/sqrt(101). $

Since $sqrt(101)>10$, at $r=21$ we have $4 E_R>420-168=252$. Thus $E_R>63$, and integrality gives $E_R>=64$. The same strict estimate gives $E_R>=55$ at $r=20$ and $E_R>=73$ at $r=22$.

For $r<=19$ the first two terms already give 2,160 survivors. For $r=20,21$ the bound is even larger. These numbers exceed $144m<=1 thin 728$. At $r=22$ at least $ceil(4824/5)=965$ survive and $m=0$. Every case is impossible. #done

#pagebreak()
= 7. Replaying the finite arguments

#set text(size: 11.3pt)
#set par(leading: 0.56em)

Run #raw("/bin/sh verify.sh") in the package root. It checks #raw("SHA256SUMS") and the proof manifest, then uses Python and C++20 offline. Append #raw("--forward") for the second exhaustive check. No solver is required.

== Checking the core a second way

The direct enumeration in Lemma 3 is implemented in #raw("enumerate_rigidity.cpp"). A separate proof fixes the sign at infinity and treats the remaining 39 signs as Boolean variables. The premises forbid each of the 8,848 bad patterns and exclude the 62 allowed row assignments. The checker validates each local prohibition on all fifteen pairs and reconstructs the list of excluded rows.

For each of the 14,187 derived clauses, assume all its literals false. Follow the listed earlier clauses in order. Each forces its sole unassigned literal until one has all literals false, giving a contradiction. This proves each clause by induction, ending at the empty clause. Keeping prior clauses even when deleted from the proof trace is sound. This route needs only the necessity of each local prohibition. The checker separately verifies all 3,906 one-point witnesses.

== Checking the cover by inverse images

For finite $x!=b$, $g^(-1)(x)=p+u/(x-b)$, while $g^(-1)(b)=infinity$. These formulas reconstruct each block complement independently of the forward generator. The setwise stabilizer of $\{infinity,0,1\}$ in $upright("PGL")(2,101)$ is the group $S_3$ of six maps taking $x$ to
$ x, quad 1-x, quad 1/x, quad 1/(1-x), quad 1-1/x, quad 1-1/(1-x). $
Composing the normalization in Lemma 4 with any of these maps gives another valid normalization. The list of 4,096 maps need not be invariant under $S_3$.

Let $m(x)$ be the least integer representative among the six values. Among the eight remaining omissions, choose one minimizing $m$ and apply a map attaining that minimum $t$. Then $m(t)=t$ and all other images $y$ satisfy $y>t$ and $m(y)>=t$, since the six maps form a group. This includes a representative of every orbit, possibly with repetitions. For each seven-point prefix, the union of the surviving block complements must contain every allowable last point.

== Computational record

Both exhaustive checks completed on an Apple M4 Mac mini with one CPU thread per check. The original inverse pass took 92 seconds for 40,946,790,852 tuples after symmetry reduction, and the forward pass took 557 seconds for all 171,200,862,756 normalized tuples. The separate audit in #raw("independent_checks.py") took about 10 seconds and included a supplemental spot-check of 8,783 deletion sets.

== Scope and provenance

The finite verification relies on the supplied programs, integer operations, compiler, interpreter and hardware. The classification has no Lean formalization. The paper makes no claim that 91 is the smallest possible threshold.

#author-name chose the problem, research directions and computing limits. OpenAI Codex (GPT-6.3 Astra) developed the proofs, wrote the programs and drafted the text. A separate AI review contributed the 22-edit argument and checked Lemma 5 without cyclic pruning. A further AI audit independently recomputed Lemmas 3 and 5 and sampled the covering in Lemma 4. The two exhaustive covering programs share a research origin. Human mathematical review remains outstanding.

#pagebreak()
= 8. Relation to earlier results

#set text(size: 11.5pt)
#set par(leading: 0.58em, spacing: 0.83em)
== The two endpoints

The doubling construction and the use of inversion are classical @shearer @mathon @doubling. Brouwer @brouwer describes the two copies of the field and the two points over infinity. The question of which graphs have Paley neighborhoods differs from classifying the six-free subsets inside this fixed graph.

Mouhib @mouhib (pp. 1–2) reports two relevant SAT results. The Paley graph $P$ has only its original six-free switching up to common sign. The graph obtained from $P$ by adding an isolated vertex has no six-free switching. Switching that vertex makes it universal, giving our convention for $C$. The two results concern the cases $n=101$ and $n=102$ of Theorem 2. Our proof does not rely on these SAT verdicts.

== Why the maximum alone follows

Suppose a six-free subset includes both copies of a point. As in §4, the other vertices split into two classes with no monochromatic five. The general bound $R(5,5) <= 46$ of Angeltveit and McKay @angeltveit already gives at most $2+2 dot 45=92$ vertices. Thus every six-free set of size at least 93 projects injectively.

At size 101, move the unique missing point to infinity by §2. Mouhib’s uniqueness result then leaves just the constant signing up to reversal. Undoing the map gives the two open red neighborhoods over the omitted point. There are 102 choices of that point. The full 102-point exclusion rules out larger sets. This derives the maximum and all 204 equality cases from prior results. Lemmas 3 and 5 give a separate verification.

== What the smaller restrictions require

The endpoint calculation does not say whether a six-free signing on fewer points extends. Theorem 2 proves that it does down to order 91 and specifies the only possible row. Lemma 5 lowers the two-copy bound from 92 to 84, which matters at orders 91 and 92. The resulting rigidity controls arbitrary edge changes in Corollary 6 and Proposition 8.

Proposition 7.4 of @regular concerns an arbitrary host on at least 102 vertices containing a fixed type of 94-point Paley restriction. We invoke it only for the consequence at the end of §5. Our classification concerns induced sets in a specified 204-vertex host.

#block[
  #text(fill: accent, weight: "bold", size: 11pt)[References]
  #v(4pt)
  #set text(size: 9.1pt)
  #set par(leading: 0.4em, spacing: 0.4em)
  #show bibliography: set text(size: 9.1pt)
  #bibliography("references.bib", title: none, style: "ieee")
]
