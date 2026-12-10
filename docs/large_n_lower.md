# Transitive lower bound when log n is large compared with k

Christopher D. Long

For the scheduler of [Conjecture 63](https://arxiv.org/html/2602.05448v4#A11.SS3) the [uniform estimates](uniform_bounds.md) match the lower bound below when the number of items is sufficiently large relative to the query capacity. This research note treats transitive inputs and arbitrary targets. It uses a capped sum of squared log ratios to account for the work of merging roots between successive output events.

All logarithms are natural. The constants in O and Ω are absolute. Set

$$
L=\ln n,\qquad P=100 k(1+L),\qquad T=32\ln P.
$$

**Claim.** For all $2\le k\le n$ there is a single transitive input on which the greedy scheduler simultaneously for every $1\le m\le n$ needs

$$
 Q(n,k,m)\ \ge\ c\frac{n+m\ln n}{k}- C m\ln^2 P.
$$

Consequently the upper bound of order $(n+m\ln(n/k))/k$ is attained whenever $\ln n\ge C' k \ln^2(100 k (1+\ln n))$. In particular, this proves the natural log is necessary even when $k$ grows arbitrarily slowly with $n$. The [smooth potential](smooth_energy.md) extends this range to $\ln n\ge C' k\ln(2k)$ with a different absolute constant. The [large-window construction](large_windows.md) treats $n=k^2$ separately.

## Setup and response rule

The residual forest represents the known ancestor order with its resolved unary trunk removed. Each query selects up to $k$ nodes, preferring lower depth, then smaller subtree size, then fixed ID. Any linear extension of this ancestor-closed set is a permissible reply. The old subtrees outside the set keep their attachments while the set becomes a chain. Write $W(v)$ for subtree size, counting $v$. The new sizes of selected vertices are at least their old sizes. Removing resolved trunks leaves the remaining sizes unchanged. Run the adversary to full resolution. Freeze the resulting total order and fix any target $m$. In the analysis mark its first $m$ vertices and stop at the terminal call where the target is reached. The adversary never uses the marks and never uses $m$. Each marked vertex starts at size 1 and has size equal to the number of vertices left when it is extracted. Summing the log growth over the appearances of these marked vertices therefore gives

$$
 \ln\frac{n!}{(n-m)!}\ge \frac mn\ln(n!)\ge m(\ln n-1).
$$

Every ancestor of a marked vertex is marked, and every selected chain has all its marked vertices before the unmarked ones.

A stage starts after a trunk removal (or at the beginning) and ends with the next query producing output. If there are $D$ initial roots, while more than $k$ roots remain we query the $k$ smallest by size and replace them by a single tree. Call these queries *regular*. The last query selects every remaining root and possibly some descendants. Call it *terminal*. There are at most $m$ stages in the stopped run. Use decreasing old subtree size in terminal replies. This extends the old order, and no vertex grows by a factor larger than $k$, since the new subtree of a selected vertex lies in the union of the old subtrees of itself and later vertices. Terminal calls therefore contribute at most $mk\ln k$ total log growth.

A regular reply links the selected roots in an order $v_k,v_{k-1},\ldots,v_1$. Write $b_i=W(v_i)$ before the call and $S_i=\sum_{j\le i} b_j$. Then each $v_i$ for $i\ge2$ acquires exactly one new last child $v_{i-1}$ of size $S_{i-1}$. A *link* denotes such an attachment, with original parent weight $a=b_i$ and added child weight $b=S_{i-1}$. Its gain is $g=\ln(1+b/a)$. Below, roots are taken in increasing size in the order $v_1,\ldots,v_k$, with possible rearrangements only inside size intervals of ratio 2. Thus $b_j\le2 b_i$ for $j<i$ and $g\le\ln(2k)$. All certificates of prior links refer to individual occurrences, and terminate when their child is selected in a subsequent query.

Each vertex keeps a virtual list of its children, normally ordered by arrival, with occasional adjacent transpositions specified below. Inside a stage we also keep a virtual root list. At the beginning this is the child list of the last vertex of the removed trunk. For the first stage use any order. In a regular call, move the selected roots to the front in order $v_1,\ldots,v_k$ by successively inserting the next selected root immediately after the already moved roots. Then replace that prefix by the one merged root at the front. The choice of queries depends only on the forest, so these virtual lists can be used by the adversary without changing the scheduler.

Here are the order details. Certain original child occurrences in the initial stage list are flagged. A flagged child has weight $b$ and an original parent weight $a$ with

$$
b\ge 256a.
$$

Its actual preceding mass at the start of the stage is between $a/3$ and $a$. The flagged weights are separated by factors at least 256, as verified below. Treat each interval $[b/2,b]$ of a flagged child as one band. In a regular call sort the selected roots in increasing weight, preserving their current virtual order within each band, otherwise breaking ties by their current order. Every actual transposition moving a selected root $y$ over an earlier root $x$ satisfies $x\ge y$ in weight. Indeed when both are selected, there is no crossing in a common band, and when the earlier root is unselected the size priority gives the inequality. Boundaries between queried and unqueried roots can split a band.

## List energy

Use

$$
 f(z)=\min(z^2,T^2),\qquad E(s,b)=f(\ln(s/b))\quad(s,b>0),\qquad E(0,b)=0.
$$

An ordinary child list has energy $\sum_i E(s_i,b_i)$ where $s_i=1+\sum_{j<i} b_j$. A virtual root list has the same definition with $s_i=\sum_{j<i} b_j$. After the regular calls of the first stage the potential is the sum of all active **marked parents'** child-list energies and the energy of the virtual root list, which includes every root regardless of marks. Every newly exposed root list before the stopping time is the child list of a marked parent. Indeed the trunk that exposed it preceded the final call and was therefore entirely marked. The root list for an unneeded stage after the stopping time is omitted.

All terms are nonnegative. A regular merge, after moving the selected roots to the front, transfers each root-prefix term $E(S_{i-1},b_i)$ exactly to the newly appended link $E(b_i,S_{i-1})$ if $v_i$ is marked, and discards that term otherwise. Terms for unselected roots are unchanged. This uses symmetry on positive arguments and omission of the first root term. Swaps in the root list and the prescribed adjacent transpositions in marked child lists are the remaining changes in a regular call.

The regular calls of the first stage are treated as setup, with no initial flags. Throughout these calls the largest root size is at most $k$ times the smallest. This holds initially, and the new size is at most $k$ times the largest selected size, which is no more than the smallest untouched size. The old untouched roots still satisfy the invariant, and the minimum root size cannot decrease. Thus every new link $(a,b)$ satisfies $1/k\le b/a\le k^2$, so its initial energy is at most $4\ln^2 k$.

The initial regular calls on singleton roots use disjoint sets since size is the secondary key. They add at most $m$ links with a marked parent. If there is a further regular call in setup, the preceding $\lfloor n/k\rfloor$ disjoint calls left $\lfloor n/k\rfloor+(n\bmod k)$ roots. That next call itself adds at most $m$ marked-parent links and leaves at most $\lfloor n/k\rfloor$ roots. The remaining regular calls add at most $\lfloor n/k\rfloor$ links in total, since each decreases the root count by its number of added links. Hence setup adds at most $2m+\lfloor n/k\rfloor$ marked-parent links. Their total gain is $O(m\ln(2k)+n)$ and their total energy is

$$
 O\big((m+n/k)\ln^2(2k)\big)=O(mT^2+n),
$$

since $\ln^2(2k)/k$ is bounded. The remaining root list of this first stage is discarded before its terminal call. We may ignore claims for all setup links thereafter, since their gains have already been paid.

At terminal calls the energy increase is $O(kT^2)$. To see this, discard the root list, remove selected nonroot vertices from their old parents' lists, and append the new child links arbitrarily at the ends of the affected lists. Each old parent loses its smallest children by the scheduler. If a removed child has weight $x$, every ultimate survivor at that parent has weight at least $x$. Delete children one at a time in increasing weight. For the first subsequent surviving entry bound the increase by $T^2$. A later entry of weight $b$ with new prefix $s\ge x$ has an increase only if $s<b$, since shrinking an already larger prefix toward $b$ cannot increase the absolute log ratio. In that case the increase is at most $2T\ln(1+x/s)$. Such prefixes at least double from one contributing entry to the next, since $b>s$. Their total cost is $O(T)$. New append operations cost at most $T^2$ each. Delete the resolved trunk, dropping its energies except for the final list which becomes the next root list. Dropping its initial unit of prefix costs $O(T)$ by the same doubling argument (the first entry vanishes from the energy). For this bookkeeping, first record the original subtree sizes of all selected nodes. Remove selected child entries from each old list using those original weights, then append the new links using the new sizes computed from the bottom of the response. Every unselected child subtree keeps its size. This proves the asserted bound.

## Swaps and their costs

For an adjacent inversion with weights $x\ge y$ in that order and preceding mass $s$, write

$$
\Delta=E(s,x)+E(s+x,y)-E(s,y)-E(s+y,x)
$$

for the energy decrease on swapping. At $s=0$ it is zero. For $s>0$ the following facts will be used.

1. $\Delta\ge - 8T e^{-T}$, uniformly.
2. If $x\ge 8s$, $y\le x/2$, $\ln(x/s)\le T/2$, then

$$
\Delta\ge c_0\ln(x/s)\min(1,y/s)
$$

for an absolute $c_0>0$.

For the first statement, if $s\le y$, pair $E(s,x)$ with $E(s,y)$, and $E(s+x,y)$ with $E(s+y,x)$. Each old absolute log is at least the new one. If $s\ge y$ and $x\ge s+y$, pair the terms by their second argument to obtain the same conclusion. Otherwise put $t=s/y\ge1$ and $u=x/y\in[1,t+1]$. With no caps the difference vanishes at $u=1$ and has derivative

$$
\frac{2\ln(t+u)}{t+u}+\frac{2\ln(1+1/t)}{u}\ge0.
$$

If $t+u\le e^T$, no cap applies. Otherwise $t\ge(e^T-1)/2$, the difference for the $y$ terms is nonnegative, and the loss on the $x$ terms is at most $2T\ln(1+1/t)\le 8Te^{-T}$.

For the second statement, if $y\le s$ the $y$ terms have nonnegative difference, and the $x$ terms alone give

$$
\ln(1+y/s)\bigl(2\ln(x/s)-\ln(1+y/s)\bigr).
$$

If $y\ge s$, the first pairing in the previous paragraph gives at least $\ln^2(x/s)-\ln^2(y/s)\ge (\ln2)\ln(x/s)$.

## Dense stages

After setup, for a stage with more than $P^4$ initial roots we will not need individual root swap bounds. Write $D$ for its initial root count. With at most $\lfloor D/(k-1)\rfloor$ regular calls, the sum of the uncapped forward log gains over its incoming child list is at most $L$, by telescoping from prefix 1. Thus at least half its entries have $\ln(1+b_i/s_i)\le2L/D$, and hence $s_i/b_i\ge D/(4L)$. The incoming child energy is at least

```math
\frac{D}{2}\min\{T^2,\ln^2(D/(4L))\}.
```

All the regular links produced in the stage have energy at insertion bounded by $g^2+Th$, where $g=\ln(1+b/a)$ and $h=\ln(1+a/b)$. Indeed $\ln(a/b)=h-g$. Within one regular call the sum of $h$ telescopes to $\ln(S_k/b_1)\le\ln k+\ln(\max b_i/\min b_i)$. The next selected minimum is at least the current selected maximum. Therefore the sum over the whole stage of regular link energies, before prescribed adjacent swaps, is at most

$$
 D\ln^2(2k)+T\bigl(L+ D\ln k/(k-1)\bigr).
$$

For large $P$ the incoming energy dominates this by at least $D\ln(2k)$, using $\ln(D/(4L))\ge3\ln P$ and $\ln k/(k-1)\le 1$. Universal constants can be enlarged to cover bounded $P$. The terminal root list energy is discarded. Consequently such a stage pays all the gains of any incoming flagged children, at most $D\ln(2k)$, and its regular link append operations, before any beneficial child swaps. To avoid any possible loss from dropping the first child term, perform this dense-stage estimate directly from the previous terminal call's last removed **child list**, keeping the initial 1 in that list until applying this calculation. All child edits at the terminal call were already charged. The root list that remains after regular calls is discarded before the next terminal call. We need not flag children for the purpose of ordering in a dense stage, and do not perform the optional child exchanges in that stage.

For a stage with $D\le P^4$, there are $O(D^2)$ adjacent root swaps since each call moves at most $k$ selected roots across at most $D$ roots and reduces their number by $k-1$. The total cost of negative swaps is $O(P^8Te^{-T})=O(1)$ per stage. We may thus spend all positive decreases in these stages and all prescribed positive decreases in marked child lists over the run, together with the stated allowance for incoming links in dense stages, subject to a total budget $O(n+mkT^2)$ by telescoping the potential. More explicitly, setup contributes $O(n+mT^2)$, terminal edits contribute $O(mkT^2)$, and all negative swaps from nondense stages contribute $O(m)$. The potential at the stopping time is nonnegative.

## Charging large gains

It remains to justify the flags and the use of that budget. In defining its actions the adversary tracks all regular links after setup with $b\ge256a$, called large. In charging gains for a fixed $m$ we only need links with marked parent. All regular links with gain bounded by $\ln(257)$ contribute $O(kQ)$. If a marked parent acquires an unmarked child, this is the only marked-to-unmarked transition in its query, so those gains total at most $Q\ln(2k)=O(kQ)$. For the remaining large links of interest both endpoints are marked. In particular a beneficial child swap used to pay such a link always occurs on a marked child list. The same swap may settle another link whose parent is marked, and that accounting is covered below.

A large link is tracked on its original edge until its parent is extracted, unless settled or lost earlier. If its parent is extracted, the charging argument continues for this child when exposed as a root. A link whose child is selected in a terminal call before being processed as a root can be discarded at cost $\ln(2k)$. There are at most $mk$ such losses. A link whose child is a root in a terminal call has the same allowance. If a trunk extraction removes a still tracked parent and its child without ever exposing a list between them, that parent had just one child at removal. Allow one such loss per extracted marked vertex. This also handles overshoot of the target in the final call. A marked child of the last marked parent cannot be left unresolved at stopping, and all remaining links to unmarked children were already allowed above.

Ordinarily the recorded weight $a$ on a large link is 1 plus the total preceding child mass at its creation. The only virtual reordering in a child list will exchange a newly appended tiny link with the immediately preceding large child, settling the latter too. For every other tracked link this preserves its preceding sum. Selected children removed in terminal calls can decrease the sum. If a tracked link has lost earlier child weight at least $a/2$ by deletion, pay for it separately. For each deleted child of weight $x$, charge $x/a$ to every still tracked later large link. The values $a$ in that list at that time increase by factors at least 256 along the tracked links, because each later original prefix contained the earlier child of weight at least 256 times its own original prefix. Also $a\ge x$. Hence the charges total $O(1)$ per deletion and the number of such paid links is $O(mk)$. A child earlier than a tracked link that is moved across another child by a prescribed adjacent swap remains earlier than that tracked link. A tracked link with $a<6$ can be discarded separately, at most one per exposed child list by the same geometric separation. Accordingly, for the remaining large links the preceding mass in the exposed root list, omitting the unit, belongs to $[a/3,a]$. These are exactly the flags. Distinct surviving flagged weights differ by factors at least 256 since each later prefix originally contained every earlier surviving child. These properties also justify the ordering rule.

In a nondense stage, consider a flagged child $v$ of weight $b$. Count its preceding mass $s$ in the virtual root list until it is selected and placed in the chosen front prefix. Until it is moved, this mass can only increase as later roots cross it. Merging an earlier contiguous prefix preserves the sum. Whenever an overtaking root has weight greater than $b/2$, the protected band $[b/2,b]$ must have been split by the capacity boundary, since within a queried band the existing order is preserved. At most one such flagged band can be split per regular call. Charge at most $\ln(2k)$ per call for these exceptions.

Otherwise every overtaker has weight $y\le b/2$. If $s$ reaches $2a$ before the flagged root is moved, apply the second swap estimate to the inversions crossing it up to and including the first such crossing. The old $s$ at each of these crossings lies in $[a/3,2a]$. Thus $\ln(b/s)\asymp g$, $\ln(b/s)\le\ln(6k)<T/2$ and $b\ge8s$. The sum of $\min(1,y/s)$ until reaching $2a$ is at least a positive constant. This yields a decrease $\Omega(g)$ and pays this link. These decreases have disjoint swap occurrences, indexed by the stationary overtaken child.

If instead the root is moved in a regular call with preceding mass below $2a$, every root formerly ahead of it has weight less than $b/2$ and is selected and placed earlier. Thus its actual prefix in that call is some $x\in[a/3,2a]$. It consequently receives a new child of weight $x$.

Here is the key point. At the old regular call that created the large link to $v$, the root $v$ itself had own weight $s_0\le 2a$ before that call by the ratio-two ordering. It necessarily acquired a child of weight $z=b-s_0\ge b-2a$. This child is still its last virtual child. Indeed $v$ has not been selected again before its present regular call, or the tracked edge to it would have ended. No descendant can be selected without $v$. The prescribed swap at creation, if any, is only made for a new tiny child, whereas $z$ was large relative to $s_0$. Therefore, immediately after appending the child of size $x$, transpose the adjacent entries $z,x$ in this virtual list. Their preceding mass is $s_0$. The second swap estimate applies with $x/s_0\ge1/6$, $z\ge8s_0$, $x\le z/2$, and $\ln(z/s_0)\le\ln(2k)$. It gives a decrease of order at least $\ln(z/s_0)$, which pays both the original gain $g$ and the gain on the link to $z$. Settle that latter link, if still tracked, so its own future flag is unnecessary. The new link to the tiny child has weight $x\le 2a\le b/128$ relative to old weight $b$, so it will never itself require a flag. Such exchanges are performed only for this case. They have no effect on the sums preceding other tracked children.

Every link can be treated in one of the cases described. The resulting order is generated online. In particular the choice of an order in a regular call depends on the current flags and root list only. The beneficial child swaps are performed after fixing that call's order. No cross-stage prediction is needed.

Combining the exceptional charges, the positive-decrease budget, and the ordinary bounded gains gives

$$
 m(\ln n-1)\le \ln\frac{n!}{(n-m)!}\le O(kQ)+O(n+mkT^2).
$$

Since the first output already requires $\lceil(n-1)/(k-1)\rceil\ge n/k$ calls, we may absorb $n$ on the right into $O(kQ)$. This proves the claim, and $T^2=1024\ln^2 P$ accounts for the entire logarithmic error. When $L\ge C' k\ln^2P$ with a sufficiently large absolute $C'$, the error is absorbed by the leading term for every $m$. Since every reply was an old-order linear extension, the final full sorted order supplies a single transitive input realizing the transcript. The adversary used all links regardless of marks, so the argument works for all targets on that same input.
