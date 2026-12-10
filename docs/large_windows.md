# A transitive lower bound for large query capacities

Write $p=\lfloor n/k\rfloor$. **The final result holds for all $p\le k$ and all targets $m$.** For the square case $n=k^2$, combine the [serial construction](#serial-use-of-the-construction) below with the [uniform upper bound](uniform_bounds.md) to obtain $\Theta(k+(m/k)\ln k)$. In particular, full sorting costs $\Theta(k\ln k)$ in the worst case.

We first prove the building block. When $k\ge 1000(p+1)^2$, the specified breadth-first scheduler has transitive worst-case complexity

$$
\Omega\left(\frac nk+\frac mk\ln(2n/k)\right).
$$

The construction below is for an arbitrary fixed target. It needs no contractions and respects every fixed tie-breaking rule of the stated scheduler. All inequalities involving sufficiently large parameters below require only that $p$ exceed an absolute constant.

If $p$ is bounded or $m/k<p/\ln p$, the initial $p$ disjoint calls suffice for the stated order. Otherwise set

$$
a=1+\left\lfloor\log_2 \frac{m}{10^6 k}\right\rfloor,
\quad r=2^{a-1},\quad h=\lfloor k/a\rfloor,\quad b=k-ah.
$$

Then $r\le (p+1)/10^6$, $r>m/(2\cdot10^6 k)$, $a\asymp\ln p$, $0\le b<a$, and $h/p\to\infty$. The repeated schedule will take $r\lfloor a/8\rfloor$ calls, after at most $2r+O(1)$ preparatory calls following the initial $p$.

## The target and the repeated schedule

Use the residual forest with the resolved trunk removed. All responses are linear extensions of the queried ancestor ideal. They therefore have a single fixed transitive realization, by finishing the run and taking its final order.

Define $B_0$ as a long unary stream. A tree $B_j$ starts with $h$ vertices of its main stream, the last having as children the stream continuation and one tree of each type $B_0,\ldots,B_{j-1}$. There are $2^j$ streams. Arbitrary debris at the unvisited ends of the streams is allowed. Concatenating the first $h$ vertices of two $B_i$ trees in an answer links them to make a $B_{i+1}$. Similarly the list $(B_{j-1},B_{j-2},B_{j-2})$ links to make a $B_j$ for $j\ge2$. Let $F_0=(B_0)$ and $F_j=(B_{j-1},F_{j-1})$. Linking $F_j$ gives $B_j$.

In a forest $F_{a-1}$ the first $h$ levels of $a$ roots contain $ah$ main cells. For $b>0$ there is also one auxiliary unary stream attached as an extra child at position $h-b$ (one-based) of the first root's main stem. Its first $b$ vertices exactly fill the remaining slots. If $b=0$ omit all auxiliary operations.

Normally concatenate the main stems in the displayed order. For $b>0$ first displace the first $b$ vertices of the **second** stem to the very start of the response. In their place in the second stem, take its original cells $b+1,\ldots,h-b$, the $b$ auxiliary cells in order, and then the original final $b$ cells. This has length $h$, since $2b<h$. The auxiliary cells occur after their old parent, and both the old second stem and every other stream retain their order. The auxiliary tail becomes an extra child exactly at position $h-b$ of the new second stem. The displaced cells were interior unary vertices. They resolve together with the first stem, which has retained no extra outside child other than its usual children at position $h$.

The linked suffix is a new $B_{a-2}$ with the auxiliary attachment when applicable. The children of the old first stem give $F_{a-2}$ by putting its continuation last. Thus this is the same state again. Every $2^j$ applications of this rotation at level $j$ advance every main stream exactly once by $h$, disregarding the internal replacements by auxiliary cells. Indeed the two halves of $F_j$ are a linked $F_{j-1}$ and an unlinked $F_{j-1}$. Each step swaps their roles, advancing the formerly linked half by one level-$`j-1`$ step. At level zero the single stream advances. Displacement of $b$ cells from the next winner is balanced by the insertion of $b$ cells in the same stem and changes none of its descendant subtrees. This proves the count by induction.

Initial main streams of length at least $k/3$ suffice. The total auxiliary usage is at most $br\lfloor a/8\rfloor=o(k)$ since $r\le p+1$ and $a=O(\ln p)$. One fresh auxiliary row is enough.

## Forest shape between preparations

We describe preparations from long rows without any contraction. In an arrangement of $P$ arms, each arm is a currently separate subtree with a long unary prefix. A comb is formed by attaching the first arm at depth $c_1=0$, then using a second root that follows a path with an arm starting at each of the depths

```math
0\lt c_2<\cdots\lt c_{P-1}=c_P.
```

More precisely the path has $c_{P-1}$ vertices, with a child arm $i$ at the path vertex of depth $c_i-1$ for $2\le i<P$, and arm $P$ continues the path after that last vertex. Let $q_i=D-c_i$ for an integer $D>c_P$. If all arms have an unbranched prefix of $q_i$ vertices (branching at its last vertex allowed), the first $D$ levels contain

```math
c_P+\sum_{i=1}^P q_i=D+\sum_{i\lt P} q_i=P D-\sum_{i\lt P}c_i
```

vertices. Thus any strictly decreasing sequence $q_1>\cdots>q_{P-1}=q_P>0$ with $2q_1+q_2+\cdots+q_{P-1}=k$ prescribes the exact next query. All cells at depths $0,\ldots,D-1$ are taken, so no tie issue arises.

Call the last selected cell of an arm its endpoint. When a response orders all old comb vertices and unused interior cells first, followed by the endpoints with gaps of interior cells between them, the first endpoint resolves along with everything before it. Its untouched child arm becomes a root. Further endpoints have the other untouched arms hanging from them. In setting up a comb with offsets $c_i$, place the first $P-1$ endpoints at positions $c_i$ relative to the first endpoint (position zero). The last endpoint follows immediately after endpoint $P-1$ and is the first vertex of the last arm, so that this last arm keeps one extra cell. We always give this position to an ordinary reserve arm when switching from a broad query to a linking query. In the other direction a newly assembled packet takes the entire final continuation instead of an ordinary last endpoint.

The $p$ initial queries sort disjoint groups because untouched isolates have smaller subtree size than any sorted root. If $s=n-pk>0$, the next query takes all $s$ isolates and $k-s$ cells from the rows. If it takes some of every row, list the isolates and then all selected row interiors before the row endpoints. The first endpoint resolves and the resulting forest is a comb on the $p$ rows. If fewer than $p$ rows are touched, only their first cells are queried. Concatenate those cells followed by the isolates. The untouched rows remain separate roots. There are now $p+1$ arms (the isolate chain has length $s>k-p$) on a collection of short paths with at most $p$ connecting vertices. If $s=0$ start directly with the $p$ separate rows. In each case all arms have length $k-O(k/p+p)$ and are ordinary rows. The first broad query may have an incomplete final depth. Its comb or connecting vertices are all selected, and every arm supplies between $k/(2p)$ and $2k/p$ cells. Indeed there are $p$ or $p+1$ arms starting at depths between zero and $p$, with at most $p$ other vertices. The depth cut differs from $k/P$ by at most $p+2$ in either direction, since above all starting depths the level width is $P$. No prescribed protected input is needed at this first broad query.

## Plan and prescribed exposure lengths

Build the nonprimitive roots of $F_{a-1}$ by postorder, using two primitive inputs for $B_1$ and the three listed inputs for larger trees. Keep every completed but unused tree as a packet. Primitive inputs are ordinary fresh rows. There is one additional ordinary row at the assembly of the largest tree if $b>0$. This is the auxiliary row. There are $T<r$ assemblies, each reducing the number of main trees by at least one. There are $T$ pairs of a broad query $S_t$ and a linking query $H_t$, then a final broad query and a first rotation. The number $P$ of arms in any preparation lies between $p-r-1$ and $p+1$.

Each ordinary assembly replaces $j=2$ or $3$ main arms (and the auxiliary arm if used) by one packet consisting of a disposable unary prefix and the linked tree. A packet waiting for use appears in every broad and linking query, but only part of its prefix is touched. Its prefix length is planned backwards so the desired payload appears exactly at its assembly into the next tree or at the first rotation.

For a broad query other than the first, set

$$
 D=\left\lceil\frac{k+(P-1)(P-2)/2}{P}\right\rceil,\qquad
 \delta=PD-k-(P-1)(P-2)/2.
$$

Use offsets $c_i=i-1$ for $i\le P-2$ and $c_{P-1}=c_P=P-2+\delta$. The query size is $k$, $0\le\delta<P$, and $k/(2p)\le q_i\le 2k/p$. The new packet is arm $P$. Put an ordinary reserve at $P-1$ and assign the other positions by any fixed rule independent of padding. The only extra gap in this comb is the $\delta$ cells before the endpoint of arm $P-1$.

For each $H_t$ use the following lengths, in decreasing order.

* The $j$ main inputs have lengths $h+\tau_i$ with distinct nonnegative $\tau_i$. If the auxiliary row is needed, assign it length $5p$.
* Choose 32 ordinary filler rows that are never main inputs, auxiliary inputs or fillers in other linking queries. Every remaining passive arm has a short length in the consecutive list $2p,2p+1,\ldots$ with the smallest value repeated at the end. These lengths are at most $4p$. Use two ordinary reserves at the end. Assign waiting packets to fixed positions within the passive list.
* Make the 32 filler lengths distinct integers between $k/64$ and $k/16$. Their required sum, **counting the largest twice**, is between $0.8k$ and $k$ once the main lengths satisfy the bounds below. The following integer splitting rule achieves it. These lengths exceed the main lengths. There are enough reserve rows since $32T+r+1<p/2$.

To assign $d\ge2$ decreasing positive lengths of weighted sum $N$, counting the largest twice, use $z_i=t+2(d-i)$ with the largest common shift $t$ that does not overshoot. The remainder is at most $d$. If it is one increase the last length by one. For remainder $j\ge2$ increase each of the first $j-1$ lengths by one. This preserves strict ordering and each length differs from $N/(d+1)$ by at most $2d+2$. Without the doubled largest term the same construction with consecutive lengths, incrementing the required number of largest entries, suffices.

For the first rotation fold the last two $B_0$ trees of $F_{a-1}$ into one prelinked $B_1$. This leaves $a-1$ arms. The first $a-2$ are precisely the nonprimitive trees of $F_{a-1}$, and the last arm will be made in the final broad query. Prescribe the first $a-2$ lengths $h+\tau_i$ with distinct positive extras satisfying

$$
2\tau_1+\tau_2+\cdots+\tau_{a-2}=h.
$$

Use the weighted splitting rule. The maximum extra is at most $2h/(a-1)$ for sufficiently large $p$. Assign in descending order of extras, independently of the desired response order. The last arm uses $h+\tau_{a-2}$ as well. The queried depth layers contain $(a-1)h+h=ah$ cells before counting the auxiliary stream. If $b>0$ the completed largest tree already has the auxiliary attachment near the end of its stem. Exactly $b$ extra cells are taken because its remaining prefix $\tau_i$ offsets its starting depth $c_i$. Thus the query contains exactly $ah+b=k$ cells.

For each packet $X$ its initial prefix length $M_X$ is the sum of all its broad exposures (including the one immediately preceding its use), the short passive exposures in intervening linking calls, and its designated extra $\tau$ at its use. The extras at the first rotation are already fixed. Work backwards. At the creation of $X$ choose the $j$ distinct main input extras with sum $M_X$ or, when initially attaching the auxiliary stream, $M_X-b$. Split this sum as equally as possible using the consecutive-integer method. Each packet is used just once, so this defines all extras without any circular choices. No lengths of waiting exposures depend on the extras. In particular if the final comb position in a linking query were given to a packet an extra cell would have to be accounted for, which is why we give it to an ordinary reserve.

The waiting exposure sum for each packet is at most

$$
 (T+1)(2k/p+4p)< k/10000
$$

for sufficiently large $p$, and at least $k/(2p)\gg a$ from the very next broad call. Hence $M_X-b$ is large enough to split among the inputs. By backward induction $M_X\le k/100$: the terminal extras are $o(k)$, and each earlier extra is at most $M_X/2+3$. Thus each main length is below $k/100$ for sufficiently large $p$, and above $5p$. These bounds justify the filler allocations and the previously prescribed numerical order. Every ordinary arm has an untouched length greater than $0.8k$ at its use, since broad and passive exposures cost at most the displayed amount, the first query costs $O(k/p+p)$, and at most one filler use costs $k/16$. The unconsumed part after becoming a primitive input is consequently long enough.

## Implementing the specified queries

At any broad call before a link, each selected arm is still in its disposable prefix or its fresh row. In particular the $h$ cells of a waiting packet do not occur. First list all the old connecting vertices. Form the desired linking-query comb by the endpoint rule. The gaps require a total of at most $D_H\le k/16$ additional interior cells. All gaps are before the passive short lengths become consecutive. Supply them from selected interiors of the last $\lfloor p/2\rfloor$ passive arms, which have more than $k/8$ such cells in total. Every such donor endpoint occurs after all these gaps. Take a suffix of its selected interior as needed, and place all unused interior prefixes before the first endpoint. This respects every old comparison. Earlier comb cells and initial interiors resolve through the first endpoint and no farther.

At $H_t$, list the old connecting vertices and the unused interior prefixes first. The passive and filler endpoints will create the next broad comb. Put them in its prescribed order, using the last $\delta$ available interior cells of the designated penultimate ordinary arm to fill the gap just before its endpoint. There are enough since each passive selection has at least $2p$ cells. The final continuation is the new packet. Concatenate the $j$ selected main input prefixes of lengths $\tau_i$ to make its padding, then the $j$ main stems in their assembly order. Each selected input prefix is taken before its own payload. If this link creates the augmented largest tree, also put the first $b$ main-stem cells of its first input in the new padding, and use the last $b$ of the $5p$ selected auxiliary cells to replace them at position $h-b$ exactly as in the rotation. The other auxiliary cells go in the initially resolved prefix. This creates $M_X$ padding vertices and the correct augmented tree. The assembly is the last operation on this payload before the first rotation.

In the final broad query, use the first $a-2$ desired arm endpoints to form the final comb. The last continuation is the special prelinked $B_1$. Insert $h+\tau_{a-2}-1$ consecutive unary cells, then the endpoint of one reserved ordinary row. This provides the final arm's disposable prefix and a stem of $h$ cells with the row's own long continuation. Then place $\lfloor k/2\rfloor$ consecutive unary cells followed by every other unused reserve endpoint. The two children of the branching stem vertex are the reserved row's continuation and this long last stream. This is exactly a prelinked $B_1$ with sufficient stream lengths. These cells and all the final comb spacings come from the interiors of unused ordinary arms. More than $3k/4$ such cells are available since the connecting part has length $O(p)$, endpoint costs are $O(p)$ and the $a-2$ other arms use $O(ak/p)=o(k)$ cells. The final spacings and extra stem need $o(k)$ cells. Use the reserved ordinary row’s own selected interior entirely before the first endpoint. From the other unused arms allocate terminal portions to make the spacings, the stem and the long last stream, sending all excess initial cells before the first endpoint. Each such donor has its marker at the very end. The eventual branching behind that stream is immaterial.

The first rotation now removes the short connecting path and all remaining extras $\tau$ (including the final prelinked arm's prefix) before executing the ordinary rotation, omitting the link of the last two $B_0$ trees because they already form a $B_1$. Linking the suffix still makes exactly $B_{a-2}$, since this linkage works from the right. The second stem, into which the auxiliary cells are inserted, is unaffected by this folding for large $a$. From then on every subsequent query is forced as in the repeated schedule. At most $k$ vertices resolve in any preparatory call after the first $p$ disjoint sorts, since the response encounters a branching vertex before it ends. At most $k$ resolve in a rotation as well. The total by the end of $r\lfloor a/8\rfloor$ rotations is bounded by

$$
 k\left(2r+3+r\lfloor a/8\rfloor\right).
$$

For a partial target this coarse estimate on the rotations is replaced by $h+b$ per rotation after the first, since there are no longer any comb or padding extras. Consequently the total is at most $k(2r+4)+r\lfloor a/8\rfloor(h+b)<m$ for large $p$. There are therefore $\Omega(r a)=\Omega((m/k)\ln p)$ calls in addition to the initial $p$. This completes the lower bound.

## Serial use of the construction

We now extend the lower bound to **every** $p\le k$, in particular $n=k^2$ and all $m$. All new inequalities are for sufficiently large $k$. Assume $k<1000(p+1)^2$, so $\sqrt{k}/40\le p\le k$. It suffices to treat $m\ge pk/\ln(2p)$.

The local construction above can be used on
```math
P=\left\lfloor\frac{\sqrt{k}}{10^5\ln k}\right\rfloor
```
ordinary arms of length at least $0.95k$ and one extra arm with an arbitrary subtree behind a unary guard of length at least $0.9k$. Start with the arms in a comb with consecutive markers, the extra arm last. Use the construction with $p$ there replaced by $P+1$, and the local target $Pk$. Start at the first broad call. The same depth estimates apply. Assign the extra arm an ordinary passive position throughout, never making it a donor, filler, primitive, auxiliary or spacing reserve. Give it a late unused marker in the final broad response. There are ample ordinary arms for all roles. The bounds on broad and passive exposures leave more than $0.8k$ of the guard. The final long stream shields its marker throughout the rotations. This costs $\Omega(P\ln k)$ calls before the guarded subtree is reached. We will also use the construction when the guard has no prescribed length beyond its initial $0.9k$.

### Maintaining the supply of rows

A compact comb of $R$ rows has one separate row and a second root consisting of a path of $R-2$ successive branching vertices, each with a side row, ending in a final row. Equivalently, start with a rooted comb of $R$ rows, with $R-1$ branching vertices, and extract its first branching vertex. Keep the order of the side rows. The last two rows can be interchanged.

Here is the elementary operation used to refresh an initial portion of either comb. A depth cut consists of all vertices up to some depth, possibly taking only part of the last level. Assume no exposed row is exhausted. Take the initial branching vertices whose two children are in the cut, and all selected interiors of the rows they expose. They can go first, in ancestor order. Each such row contributes its last selected vertex as a replacement marker with a private row tail. Do likewise for any separate selected row. Put the replacement markers in row order, followed by the remaining selected part of the old path with its attachments. Indeed, from the first branching vertex missing a child, the cut can include at most one further vertex, a child on the last level. This last piece can be left unchanged. If every branching vertex has both children selected, use the last selected row endpoint as the start of the final row. This rebuilds a rooted comb, apart from unary vertices before it. With all other work placed before it, extracting the initial unary path and first branching vertex restores the compact comb. This also works if the cut takes no part of the rooted comb and the old unary path simply resolves. In applications to a compact comb the separate row is selected. A partial cut on a rooted comb needs no separate row.

After the first $p$ sorts, if $s=n-pk=0$, take the next query on all rows. If $s>0$ and $k-s\ge p$, it takes all isolates and visits all rows. In either case list isolates, then row interiors, then endpoints. This gives the compact comb and costs at most $k$ outputs. If $0<k-s<p$, let $u=k-s$. List the selected $u$ row heads followed by the isolates. The result is $p-u$ separate rows and a rooted path of $u$ branching vertices with their side rows and the isolate chain as its final row. The next call visits every separate row and the path root. Use the refresh operation, putting all separate endpoints first among the markers. If $s<k/2$, the short terminal chain will never be visited in the part of the construction used below, since then $u>k/2$. Otherwise it is a terminal row of length at least $k/2$ and need never be used in a batch. The initial normalization costs at most $2k$ outputs. In this last normalization the number of separate rows can be large, but the depth is $O(\sqrt{k})$ by the same estimate as below.

For clarity, when at least $p/2$ rows remain, the first $400\sqrt{k}$ levels of the compact comb contain at least $k$ cells. Indeed at least $\lfloor\sqrt{k}/100\rfloor$ rows start by depth $\lceil\sqrt{k}\rceil$, and each supplies more than $200\sqrt{k}$ cells. This argument also applies with separate rows or the initial rooted path. Conversely the first $\lfloor\sqrt{k}/2\rfloor$ levels of the compact comb contain fewer than $k$ cells, since level $i$ has at most $i+2$ vertices. These statements use the maintained lengths justified below. They apply to an ideal cut regardless of tie choices. For a partial cut of at most $k$ vertices on a rooted comb only the upper depth bound is needed.

### Taking and releasing a batch

At the next full cut of the compact comb, the first $P$ rows are all reached through completely selected branching vertices. Refresh as above with one modification. Put all fully internal branching vertices and the first $P$ selected row interiors first. Place the $P$ corresponding endpoints consecutively, then all remaining free row interiors, and only then the remaining replacement markers and the unchanged terminal piece. The free interiors number at least
```math
k-O(\sqrt{k})-400P\sqrt{k}>0.9k
```
since only $O(\sqrt{k})$ branching vertices and endpoints can occur. The first endpoint resolves. The result is exactly the local comb on $P$ ordinary arms with an additional guarded arm, hiding the rooted comb of remaining supply rows. Apply the local construction.

To release the batch, extend the run by putting all selected vertices outside the remaining guard and its subtree first, in ancestor order. Until the protected comb is reached, a selected portion of the guard is the final part of the answer, so the guard stays intact unless its path begins to resolve. When this happens the whole outside has resolved, since no outside child hangs from a guard vertex. If a call reaches the protected comb, every outside vertex must be selected. Indeed a first omitted outside vertex has depth at least the maximum selected depth. After diverging from the guard path, its ancestor path would supply at least the length of the guard minus one further selected vertices, besides the more than $0.8k$ guard cells. This exceeds capacity. Apply the partial refresh to the selected part of the rooted supply comb, after the outside vertices and guard. Extracting the trunk restores precisely the compact supply comb. If the guard resolves without touching the supply, no refresh is needed. The release procedure terminates since every response reduces the number of roots or extracts a vertex.

Only the first $O(\sqrt{k})$ supply rows can be touched in an extraction or a partial refresh. Every batch removes the first $P$ rows and preserves the order of the remaining ones. Thus any remaining row can be touched in at most $O(1+\sqrt{k}/P)=O(\ln k)$ batches, each costing it $O(\sqrt{k})$ cells, plus $O(\sqrt{k})$ cells in normalization. A first failure argument therefore keeps every ordinary supply row above $0.95k$ before and upon its use. The exceptional terminal chain, if short, stays beyond the depth cut since we use at most $p/10$ rows. If long, it stays last and has length at least $k/2-o(k)$. These facts justify the depth and length estimates simultaneously.

The number of vertices extracted per batch including its release is at most $(P+4)k$. Indeed they are from its $P$ rows, the cut forming the guard, the cut at release, or the first supply branching vertex. Thus we can complete
```math
\left\lfloor \frac{m}{10Pk}\right\rfloor
```
batches before $m$ outputs. This is $\Omega(m/(Pk))$ since $m\ge pk/\ln(2p)$ and $p\ge\sqrt{k}/40$. Their total cost is $\Omega((m/k)\ln k)$, which proves the claimed extension in combination with the initial sorts. Bounded exceptional values of $k$ are absorbed by the first-output lower bound.
