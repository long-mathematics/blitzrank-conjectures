# Exact transitive rotations for general capacities

Use the condensation forest in the transitive case and units of original vertices. A basic stream $B_0$ is a long unary chain. A $B_j$ for $j>0$ starts with $h$ vertices of a main stream, with its continuation and disjoint $B_0,\ldots,B_{j-1}$ attached to the last vertex. It has $2^j$ main streams. Write $F_0=(B_0)$, $F_j=(B_{j-1},F_{j-1})$ and $r=2^{a-1}$. The forest $F_{a-1}$ has $a$ roots. Linking consecutive stems in this order makes a $B_{a-1}$, since linking two $B_i$ creates a $B_{i+1}$.

The ordinary rotation links the roots and emits the first stem. Its old children form $F_{a-2}$, placing its own continuation last. The newly linked suffix is a $B_{a-2}$. Put that new tree first, followed by the old children. This is again $F_{a-1}$.

For tracking identities, decorate each basic stream by its terminal tail label. The two halves of $F_j$ are a linked $F_{j-1}$ and an unlinked $F_{j-1}$. A rotation swaps the halves, linking the former second half and advancing the former first half by one rotation at its own level. Inductively the sequence of winner labels repeats with period $2^j$ and within one period visits each stream once. At level zero a step merely advances the single stream. In particular, for $F_{a-1}$, if an arbitrary new label is substituted for the last $B_0$ just as it is linked in step $t$, it appears next at the winner position in step $t+r-1$. Indeed that position was the continuation of the winner from $t-1$ in the ordinary rotation. Substitution changes no rotation of structural slots.

## Remainder smaller than the height

Let $a\ge4$, $k=ah+b$, $0\le b<h$. For $b=0$ use the ordinary rotation. Otherwise augment the current winner $W$ by a single auxiliary stream $X$ hanging at position $h-b$ of its stem, numbering from one. Write $S$ for the second root and $Y$ for the last $B_0$. The first $h$ levels contain exactly $ah+b$ vertices, since exactly $b$ vertices of $X$ occur. There is no tie issue.

Use the following linear extension of this ideal. The notation $V[i:j]$ includes both endpoints.

1. Put $S[1:h-b]$ and $Y[1:b]$ first. These are interior cells and have no outside children.
2. Put the $h$ main cells of $W$. The auxiliary head has been selected, so there is no outside attachment at $h-b$ of $W$. The prefix through position $h$ of $W$ resolves. It has $2h$ cells.
3. Use $Y[b+1:h]$ followed by $S[h-b+1:h]$ as the new second stem. Its length is $h$. Its vertex in position $h-b$ has precisely the unused tail of $Y$ as an extra child. Its last vertex still has every old child of $S$.
4. Append the usual stems of all roots after $S$ except $Y$. End the response with $X[1:b]$.

Every old edge on the selected set runs forward. The final $b$ selected cells of $X$ and their untouched continuation constitute the entire new last $B_0$ in the linked suffix. No requirement forces that last basic stream to contribute $h$ *selected* cells to the linking operation. The root before it needs only a child that is itself a long unary stream. This gives the exact rotation, with the new auxiliary tail coming from $Y$ and the last ordinary slot replaced by $X$.

Let $W_t,X_t,Y_t$ denote the labels before step $t$, with $X_t$ measured by its untouched tail before selection. The update gives
```math
Y_{t+1}=W_t,\qquad X_{t+1}=Y_t.
```
The label $X_t$ is reinserted intact in the last ordinary slot of the link, and next becomes a winner in step $t+r-1$. Hence $W_{t+r+1}=W_t$. The period $r+1$ visits all $r+1$ labels once. To see this directly, the first $r-1$ winners come from the initial ordinary slots other than $Y_0$; the next two are $X_0$ and $Y_0$. No inserted label can be replaced again before its next scheduled win, since the last ordinary slot before a step is always the immediately preceding winner's continuation.

In a period each label loses at most $2h$ original cells. Each occurrence as $Y$ removes $h$ cells from its stream. The selection of its $b$ auxiliary cells in the next step leaves them in its own reinserted chain, and costs nothing further. Each occurrence as $S$ displaces $h-b$ cells of its original prefix, and its immediate win removes only the remaining $b$ original cells. The $h-b$ cells borrowed from the former $Y$ were charged at borrowing. Other occurrences change no basic-stream length. More conservatively, any interval of $N$ steps costs any label at most $2h(2+\lceil N/r\rceil)$ original cells including both boundaries. Long streams of length at least $k/3$ therefore suffice for $r\lfloor a/16\rfloor$ rotations for sufficiently large $a$. Arbitrary extra descendants at their unvisited far ends are harmless.

## A root list at least as large as the capacity

Let $h=1$ and $a=1+d(k-1)$ with integer $d\ge1$. Assume the remaining sizes of individual basic streams, including any attachments at their far ends, lie in $[u,v]$ where $2u>v$. Then every $B_i$ is strictly smaller than every $B_{i+1}$, by the factor two in their numbers of streams. Whenever the forest has at least $k$ roots, the scheduler selects the $k$ smallest. These are exactly the last $k$ roots of the displayed list, including both equal-rank smallest roots. Order their heads in the displayed order. The first such call links $F_{k-1}$ to $B_{k-1}$, and each next call links the next $k-1$ roots and the previous merged root. By induction after $i$ calls the linked suffix is $B_{i(k-1)}$. There is no output until the last call, which links the full list and emits the winner. The result is exactly one ordinary rotation in $d$ calls. Within the next $r$ rotations every stream advances once.

For instance if the initial sizes are in $[3k/4,k]$ and every stream has at least $k/3$ unary vertices, $r\lfloor k/8\rfloor$ rotations keep the size condition. They cost $d r\lfloor k/8\rfloor=\Omega(r a)$ calls for $k\ge8$. The size condition matters here, unlike in the prescribed-depth construction. A debris subtree of arbitrary mass can invalidate the size ordering even when it is never reached by a query.

Both arguments start from the stated configurations. The [main proof](transitive_characterization.md) explains how to reach the configurations from the initial isolated vertices.

## One arbitrarily heavy stream in the many-root case

The heavy stream can be accommodated exactly by a two-level rotation. Fix $k\ge 8$, let $a=1+d(k-1)$, $b=a-k=(d-1)(k-1)$, $R=2^{k-1}$, $s=2^b$, $r=Rs$. Use one-cell stems. Build an outer $F_{k-1}$ on $R$ virtual basic streams. Each of these streams is a linked $F_b$, hence a $B_b$ built on $s$ ordinary streams, **except one**. Replace that entire $B_b$ by a single unary stream $U$ of length at least $2ks$, with any amount of arbitrary extra debris beyond it. Take the ordinary streams initially of sizes in $[3k/4,k]$ including their far-end attachments and with unbranched lengths at least $k/3$. In a virtual basic stream, outer children are attached at the head of the inner $B_b$ in addition to that head's own inner children. The heavy virtual stream has only its own continuation in place of the inner children.

Start in this prepared state, where there are exactly $k$ roots. The terminal query links all their heads in outer rotation order. One head resolves, its old outer children and the linked suffix providing $k-1$ outer roots.

* If the winning virtual stream was $U$, its next cell gives the remaining outer root. No internal queries are necessary.
* If it was an ordinary stream, the head's inner children give the result of one inner rotation, namely an $F_b$ on the same $s$ streams. There are $b+1$ such roots. Merge these by precisely $b/(k-1)=d-1$ calls on the smallest $k$ roots at each step, in descending rank order. For $b=0$ no such call is necessary. The last merge finishes a $B_b$ serving as the renewed virtual stream.

The indicated merges are forced as sets. Every untouched outer root contains either a whole $B_b$ or $U$. Before the inner $F_b$ is fully merged, every one of its proper components has at most $s/2$ constituent streams since its ranks never exceed $b-1$. Thus it has at most $ks/2$ vertices. Every untouched outer root has strictly more than $ks/2$ by the bounds below. The inner roots follow their own rank order by the same factor-two argument. The congruence $b+1\equiv1\pmod{k-1}$ ensures that whenever the inner forest has more than one root it has at least $k$ of them, and the bottom-up linking argument applies. These regular calls do not resolve any root because the outer competitors are still present. The forest after all inner merges is exactly the next outer state.

Over $R$ outer rotations, all virtual streams win once. Hence over $r\lfloor k/8\rfloor$ outer rotations each ordinary individual stream advances exactly $\lfloor k/8\rfloor$ times, and $U$ advances $s\lfloor k/8\rfloor$ times. Even partway through these rotations each ordinary size stays at least $5k/8$ and $U$ stays above $ks$. All needed continuations exist. The number of queries is exactly
```math
r\lfloor k/8\rfloor\,[1+(1-1/R)(d-1)]=\Omega(ra).
```
The unary padding of $U$ uses $2ks$ vertices, just $2/R$ of $rk$. There are $(R-1)s$ ordinary streams. One may also start partway through the inner merges after an ordinary win. Another admissible start consists of $R-1$ already linked inner $B_b$ trees, a single $U$, and the prescribed top-level outer links. This construction allows completely arbitrary hidden debris behind a single long unary prefix without demanding any tie or size condition on that debris.
