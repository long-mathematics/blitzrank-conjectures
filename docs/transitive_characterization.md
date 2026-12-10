# The three-parameter bound for the transitive scheduler

Christopher D. Long

**Research proof, pending independent verification.** Let $Q_{\rm tr}(n,k,m)$ be the maximum number of calls by the predecessor-count, then descendant-count scheduler on a fixed total order, with fixed ID ties. The query returns the whole ranking on up to $k$ items. The stopping rule requires an ordered prefix of $m$ items. For $2\le k\le n$ and $1\le m\le n$ the proposed characterization is

```math
\boxed{\displaystyle Q_{\rm tr}(n,k,m)
  =\Theta\!\left(\frac{n+m\ln(2n/k)}{k}\right).}
```

The constants are absolute. This is a statement about the particular scheduler in [Agrawal, Nguyen and Kiela, Conjecture 63](https://arxiv.org/html/2602.05448v4#A11.SS3). The maximizing order can depend on $m$. The proof below gives matching orders of growth. It makes no optimality claim for general algorithms.

The [resolution of Conjecture 63](conjecture_63.md) is independent of this characterization. That note also derives the ratio to the proposed scale for arbitrary parameter families.

## Proof map

The [uniform upper bound](uniform_bounds.md) counts gains in subtree size and packs positions of comparable size at each depth. The first output always takes $\lceil(n-1)/(k-1)\rceil$ calls. It remains to force the logarithmic part. We use the following three ranges.

| Range | Argument |
|---|---|
| $\lfloor n/k\rfloor\le k$ | [Large windows](large_windows.md), including the square, by forming successive groups of rows |
| $\ln n\ge C k\ln(2k)$ | [Smooth potential](smooth_energy.md), one permutation works for all targets |
| Remaining range | Assembly and rotation below |

In the second row choose $C$ as a sufficiently large fixed constant to absorb the error term. In particular any bounded values of $k$ left out of asymptotic constructions only leave bounded $n$ outside that row. Equivalently, for any fixed finite range of $k$, decision-tree counting gives the result, using $\ln(n!/(n-m)!)\ge m(\ln n-1)$ and the first-output bound.

## Rotating a small fraction of the input

Use $t=\lfloor n/k\rfloor$ and $x=m/k$ in this proof. Assume $t>k$, $\ln n<Ck\ln(2k)$, and $x\ge t/\ln(2t)$, since smaller targets cost the first-output order. In particular $\ln x\asymp\ln(2t)$. Take $k$ sufficiently large below.

A basic stream is a long unbranched row. Link two equal-rank trees by concatenating their first $h$ cells and leaving each untouched child on its own parent. Rank zero is one stream, and a tree of rank $i$ contains $2^i$ streams. In the desired forest the ranks are
```math
a-2,\ a-3,\ \ldots,\ 1,\ 0,\ 0 .
```
The first tree is the linked version of a forest of half the size. Linking the remaining trees and advancing the first swaps the two halves and repeats the same operation inside one half. This gives a rotation visiting each stream once per period. The [rotation lemma](rotation_all.md) deals with the exact capacity, including a remainder, and with the size comparison when the number of roots exceeds capacity. For $r=2^{a-1}$ it gives $\Omega(ra)$ calls at an output cost $O(rk)$, in either of these configurations.

* If $k=ah+b$ and $0\le b<h$, the first $h$ levels are exactly one query, with an auxiliary arm of $b$ visible cells when necessary. Its role moves among streams. The next first stem is prepared as part of the same reply. In particular the auxiliary never has to supply $b$ new cells on every call from one fixed row.
* If $a=1+d(k-1)$ with $d\ge2$, the stems have length one. Use $R=2^{k-1}$ outer streams of which $R-1$ are themselves linked trees on $s=2^{a-k}$ ordinary streams. Replace the remaining one by a unary guard of length at least $2ks$ with arbitrary material at its far end. After an ordinary win, $d-1$ inner queries are forced before the next outer rotation. Every incomplete inner component stays strictly smaller than any outside competitor. A win by the long guard costs just one query. Hence the heavy remainder does not interfere with size priority.

All responses in the construction are linear extensions of the selected ancestor ideal. The chain operation keeps every outside attachment on its old parent and cannot invalidate an old comparison. We may continue to the end and take the resulting permutation. Replaying it yields all the same choices and replies, including ID ties. Thus a lower bound for the constructed prefix is attained by a single transitive tournament.

## Reaching the rotation from isolated vertices

Here and in the companion proofs a guard is a path of unary vertices before a subtree. An untouched guard prevents the scheduler from reaching that subtree. A marker is the endpoint of a selected path with a private unselected child. Ordering independent markers consecutively gives a path with one private row per marker, called a comb. The detailed operations are as follows.

1. The first $t$ calls sort disjoint rows. If there are residual isolates, the next call uses all of them and fewer than $k$ rows. When there are at least $k$ untouched row roots, the $k$ smallest roots are row roots. This gives at least $\lfloor t/k\rfloor-1$ disjoint **blocks**, each a comb of $k$ rows. Indeed the mixed tree has size greater than $k$. At most $O(k^2)$ vertices are outside the full blocks. Later merges of their roots do not touch the second spine cell before the first positive-depth call.
2. The [unprotected start](no_guard.md) reaches a first block. The [collection argument](collection.md) obtains $c\ge1$ usable combs in one collection, with $c=O(\ln k)$. It costs $O(kc)$ prematurely touched spine positions in other blocks. This is important since one query can touch many other blocks. Rather than waiting repeatedly for isolation, the construction reserves an additional comb during such calls. Excess row interiors extend a common unary guard. An eligible comb still has at least $k/2$ private rows.
3. Each collection supplies $N_c=\lfloor ck/(100p)\rfloor$ sessions of $p=\lfloor\sqrt{k}/100\rfloor$ fresh terminal rows each. The last collection need only supply the part used. The [assembly proof](comb_stack.md) builds the two required half trees in binary postorder. One stored object holds the entire stack of unfinished left subtrees. A returned frame has exactly the same padding as when it was put away, independently of the depth of the stack. A session handles $\Theta(p)$ operations. Pause before a pop at a boundary, with any bounded rounding absorbed in the preceding session. Start with the prescribed first broad call, use the short transfer between sessions in a collection, and use the [long transfer](block_guard.md) when another collection is needed. The latter preserves the stored calculation behind $\Theta(k\ln^3 k)$ unary cells. The [navigation proof](navigation.md) spends $O(k\ln^2 k)$ of them to reach a new block. Thus the remaining prefix permits exact re-entry even after arbitrarily many intervening ordinary queries.
4. For the first configuration, the final pop is replaced by the last operation of [the assembly proof](comb_stack.md). For the second, save the spent rows at each pause behind the secondary guard in the specified order. Use [the bank construction](bank_guard.md) to convert them into the required long unary stream before the final link. There are $\Omega(r/p)$ banks, whereas $O(s)$ suffice for the length estimate since $r/s=2^{k-1}$. All banks are processed, so no arbitrary branches are left on a light stream. The initial link can already perform the first outer step. After the planned rotations one may release the protected supply by putting all other vertices first, as detailed in the assembly proof.

The two half trees use $\Theta(r)$ births and links. Every interval of the postorder has bounded gaps between available pop boundaries except for the bounded endpoints. Thus a pass with $r/p\to\infty$ uses $O(r/p)$ sessions. An entire collection, if exhausted, pays for $\Omega(ck)$ rows of these sessions. Throughout assembly only actual row tails with at least $0.9k$ cells are admitted as new ordinary arms, including those later saved in banks. The queue argument and the two guard choices in the collection proof ensure this even at a partial depth cut.

## A prefix budget for repeated passes

Suppose we do $J$ passes with the same $r$ and $r/(k\ln k)\to\infty$. In particular $r\ge k^2$ suffices. Summed over all completed collections, $\sum c=O(Jr/k)$ by the session count. For the last possibly incomplete collection in each pass add $O(J\ln k)$, also $O(Jr/k)$. The same estimate with an extra $O(\ln k)$ holds at any intermediate collection. The number of spine positions touched prematurely is $O(Jr)$. Retiring a block for lack of untouched positions costs at least $k/2-O(1)$ such positions. Counting reserved blocks as well, no more than $O(Jr/k)$ full blocks are spent. As long as $Jr$ is a sufficiently small fraction of $t$, the procedure cannot run out. To formalize this, apply the bounds through the first purported failure, allowing the full charge of the current collection. If any eligible block remains, navigation terminates because every call extracts a vertex or reduces the number of roots.

For outputs, charge all $k^2$ vertices of a spent block, and all $k$ vertices of each prematurely touched row in other blocks. A block's initial leader and its private row need attention. If its second head has been touched, charge the first row to that same touch. If its second head has never been touched, no part of the first row can resolve before the leader. Once the leader resolves the second head is a root until first selected, as long as some other unfinished material remains outside its pristine subtree. In the first-failure argument take $Jr/t$ small enough to leave at least two spare eligible blocks. They cannot both lie in a single untouched private subtree. The one-block case below instead keeps a second branch explicitly. At most one such uncharged block can have an extracted leader at any time. Indeed the next extraction must select all old roots and thereby touch the previously exposed head. This uses the original single-parent relation of the untouched head. All other outputs are covered by the $O(k^2)$ exceptional vertices or the preceding charges. In particular the total through release is bounded by
```math
C_1(k^2+Jrk)
```
for an absolute constant. This charges even very long idle searches without assuming that a query is productive for the assembly. It does not charge a whole row for every initial leader indiscriminately.

## Choosing scales

There are two convenient cases. All constants in this paragraph are fixed before taking $k$ large.

**When $x\ge k^5$.** Choose $A=1+\lfloor\log_2(x/H)\rfloor$ for a sufficiently large absolute $H$. If $A<k$, let $h=\lceil k/A\rceil$ and $a=\lfloor k/h\rfloor$. This gives $0\le k-ah<h$ and $A/2-1\le a\le A$. Otherwise put $a=1+(k-1)\lfloor(A-1)/(k-1)\rfloor$ and $h=1$. If $a=k$ use the first configuration with zero remainder. In either case
```math
a\asymp\ln(2t),\qquad k^2\le r=2^{a-1}\le x/H,
```
for large $k$. Also $h\le k/1000$. Use $J=\lfloor x/(Hr)\rfloor$. Then $x/(2H)\le Jr\le x/H$. Taking $H$ sufficiently large makes the block and output budgets fit strictly before $m$, since $x\le t+1$. The passes require at least $\Omega(Jra)=\Omega(x\ln(2t))$.

**When $x<k^5$.** Here $t=O(k^5\ln k)$, by $t\le x\ln(2t)$. Hence $\ln t=\Theta(\ln k)$. We give two details that avoid rounding costs from small supplies.

First, if $x\ge k^2$, use one pass with $a=1+\lfloor\log_2(x/H)\rfloor$, $r=2^{a-1}$, $h=\lfloor k/a\rfloor$. The remainder is less than $a<h$. The preceding budget calculation works unchanged since $r/k\gg\ln k$. The $k^2$ exception is negligible compared with $m$.

Second, if $x<k^2$, still use this one pass. We have $x\ge k/\ln(2t)$ so $r/p\to\infty$. Every fully used collection, including its premature charges and subsequent search, costs $O(k)$ outputs per activated row on average, as above. For the last partial collection the search before first contact touches no new marked head. Its outputs therefore come from previously charged material, initial exceptions or the single exposed leader's row. If this is the first collection, the direct start below avoids this search. We need charge the final collection only for what is actually extracted.

After its first contact its preparation through the first activation uses $O(\ln k)$ growth calls and the bounded normalization with $O(\ln^2 k)$ shallow repetitions. Only $O(k\ln^2 k)$ vertices can resolve in this part: the distinguished private continuation prevents extraction beyond the selected path. After that the barriers prevent any access to foreign material. The source rows actually activated in this last collection cost at most $O(rk)$, including $O(k)$ spare cells for each activation. No final release is needed. Thus **if at least one collection was exhausted** the $O(k^2)$ initial exception is affordable as well, since then $r\ge c_0 k$ for an absolute $c_0>0$. At the start of every search there is an eligible full block provided $t/k$ exceeds a sufficiently large constant and $H$ is large: the number of exhausted or retired blocks so far is $O(r/k)$, with no charge yet for the upcoming partial collection.

For completeness ensure early access to the first collection even if $t/k$ is small, or the $O(k^2)$ exception exceeds the target. If any full block is available keep its leader as a root by placing it first whenever selected in the initial root merges. There are only $O(\ln k)$ layers of such meetings even by the crude doubling bound: when selected among the $k$ smallest, after its first merge the minimum remaining size is at least its old size, and each further pair of meetings at least doubles it. Its first terminal query places it first. If the second head is selected, use the first-contact operation there. Otherwise the leader resolves exposing that pristine root among at most $O(\ln k)$ roots, so it is selected on the next query. No other raw blocks need be used in this initial normalization. Only $O(k\ln^2 k)$ outputs precede the first activation.

If there was no full block, then the mixed query on isolates and $u$ row roots left $t-u<k$. For $u\ge k/2$ put the row heads first and the isolates last, designating this partial block directly without applying the eligibility test. Its remaining length after the first head and normalization is at least $k/2-O(\sqrt{k}+\ln^2 k)$ even at $u=\lceil k/2\rceil$. The collection uses at most $k/100+o(k)$ of these heads. Its terminal debris stays far below the part used. For $u<k/2$ there are more than $k/2$ separate row roots. The next call visits every one and the mixed root. List the selected interiors of these rows, then their endpoints, then the selected mixed material. This immediately supplies a compact comb of more than $k/2$ long rows with arbitrary material at its far end. Its row lengths are at least $k-O(1)$, since each full level has at least $k/2$ rows until that depth. Use the ordinary single-comb transfer directly. In both exceptional cases $t<2k$ and one supply suffices on increasing $H$.

For fixed bounded $t/k$ the same single-supply argument applies to the first available full block. In every case $O(k\ln^2 k)=o(m)$ and $O(rk)<m/2$ with $H$ sufficiently large. The one pass supplies $\Omega(ra)=\Omega(x\ln(2t))$ calls.

Combining the ranges with the first-output bound proves the stated order. The [verification guide](verification.md) describes the scope of the computational checks. The assembly, collection and uniform estimates are mathematical arguments and have not been formally verified.
