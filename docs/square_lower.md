# The sharp square bound for BlitzRank

Christopher D. Long

**Result.** For the induced-tournament scheduler in [Conjecture 63](https://arxiv.org/html/2602.05448v4#A11.SS3),

```math
\max_{G^*} Q(k^2,k,k^2;G^*)=\Theta(k\ln k).
```

The [uniform upper bound](uniform_bounds.md) supplies the upper half. This note gives the lower half, first when the capacity divides into equal groups and then for every sufficiently large capacity. This construction uses cycles. The separate [large-window construction](large_windows.md) achieves the same order using only total orders, and covers all targets when $\lfloor n/k\rfloor\le k$.

The main idea is to keep about $\log_2 k$ trees visible. Every query takes the same number of vertices from each tree and certifies just one of the resulting paths. Linking the other paths recreates the same configuration. The preparation below builds this forest under the actual scheduler, starting from isolated vertices.

Throughout this note $r$ counts the streams used in the construction. It differs from the ratio $n/k$ used in the upper-bound note.

## First theorem for a divisible sequence

For all sufficiently large integers $a$ let

$$
r=2^{a-1},\qquad h=\lceil 10^9r/a\rceil,\qquad k=ah,\qquad n=m=k^2.
$$

There is a tournament on which the induced-subtournament version of the specified scheduler makes $\Omega(k\ln k)$ queries. The constant is absolute. The construction uses nontrivial strongly connected components (SCCs) during preparation. The long final part uses only linear orders.

## Legal operations

Use the condensation forest with resolved prefix removed. Edges go from better to worse. If the $p$ current roots each start a unary stem of length at least $d$ and $k=pd$, the query consists of exactly the first $d$ vertices of those stems. Here and below a stem of length $d$ can have arbitrary children at its last vertex. Shorter stems are also allowed if they terminate in a leaf. In particular if the total population of depths $0,\ldots,d-1$ is exactly $k$, these are exactly the queried vertices, regardless of the secondary keys.

The responses below order the selected vertices in blocks respecting all previous strict comparisons, except that a block may combine vertices into one SCC. In the first theorem each nonsingleton block used to create a new SCC meets at least three distinct old residual root trees. The extension at the end has one additional, explicitly justified type of block. For a block meeting at least three old trees, partition its represented vertices by old root tree and orient comparisons cyclically between these nonempty groups, completing any other free comparisons arbitrarily. Such a cycle through the groups forces all represented vertices of the block into one SCC. There are no previously fixed edges between different root trees. Within a group keep all previously fixed comparisons and otherwise respect the prior order. Between blocks all comparisons are directed forward.

Precisely, the vertices in the preceding rule are the queried representatives of old components. Previous comparisons inside the old components do not affect the construction. A fixed direct comparison between representatives of two old components implies the corresponding reachability relation. Thus the rule is compatible with arbitrary representative choices. The resulting condensation links the blocks in a chain and keeps every hanging subtree attached to its old parent's block. This follows by ancestor closure. No outside vertex can reach a selected vertex. The first block, when the query covers all roots, is resolved. When this first block has two or more children it is precisely the newly resolved prefix. One can freeze every answered comparison and complete all unqueried pairs arbitrarily to obtain a single tournament.

## The desired configuration

A basic stream is a long unary chain. Define $B_0$ as one such stream. A tree $B_j$ for $j\ge1$ has a stem of length $h$ on one of its streams. The last stem vertex has as children the continuation of that stream and roots of trees $B_0,B_1,\ldots,B_{j-1}$ on disjoint streams. There are $2^j$ streams in $B_j$. We need only enough unary vertices for the indicated operations. Any additional subtree below the untouched end of a stream is immaterial.

Linking a list of trees means concatenating their first $h$ vertices in the response, preserving the order within each stem. This appends the next root as one more child at the end of each stem except the last. Linking two $B_i$ trees produces a $B_{i+1}$. Linking $B_{j-1},B_{j-2},B_{j-2}$ therefore produces a $B_j$ for $j\ge2$.

Write $F_0=(B_0)$ and $F_j=(B_{j-1},F_{j-1})$. Linking all of $F_j$ gives a $B_j$. Our target is the forest $F_{a-1}$ consisting of exactly $a$ roots and $r$ streams. Once in this state a query takes exactly $h$ vertices of each root. Respond by linking them in the displayed order. The first stem of length $h$ resolves, exposing the child forest of its old root, plus the linked suffix. The exposed children can be put in the order $F_{a-2}$, taking the continuation of the just-emitted stream last. The linked suffix is a $B_{a-2}$. Hence the state reproduces itself.

To see the balance exactly, let a step at level $j$ take $F_j$ to the linked suffix followed by the old first root's child forest, each ordered as above. The labels of streams in a newly linked tree determine its child order, so that linking $F_i$ and then emitting its first stem exposes exactly the same subforest as a step on $F_i$. At level zero the sole stream advances by $h$. For $j\ge1$ regard $F_j$ as two halves, the first a linked $F_{j-1}$ and the second an ordinary $F_{j-1}$. A step swaps the halves, links the second half and converts the first into the result of its own level-$`j-1`$ step. Thus every $2^j$ steps emit one stem of length $h$ on each stream. This argument only uses the conceptual operations at lower levels. All actual queries have capacity $k$.

If the streams start with at least $k/2$ vertices each, we get $r\lfloor a/4\rfloor$ further queries while all streams still have enough vertices. This is $\Omega(k\ln k)$. It remains to construct $F_{a-1}$.

## Assembly plan

Build $B_1$ by linking two primitive streams and $B_j$ for $j\ge2$ by linking $B_{j-1},B_{j-2},B_{j-2}$ in that order. Build the target forest $F_{a-1}$ as the children of a formal final operation, in its displayed order. Execute this ordered assembly recursively, finishing each nonprimitive child before the next one. Primitive children are supplied only at the instant of linking their siblings. They always form a suffix of the child list. There are $U\le r-1$ actual linking operations, since each combines at least two trees into one. The final operation simply exposes the target forest.

We will use $T\le 2U$ pairs of calls, each consisting of a supply call $S_t$ followed by a linking call $H_t$, and a final supply call $S_{T+1}$. Each link produces one tree $C$ with a short extra unary prefix. Just before a supply call there are also many separate reserve rows and possibly one stack of stored siblings. The stack is a rooted tree. Its top frame is a unary stem ending at a vertex with children consisting of the previously finished nonprimitive siblings in a single assembly and possibly one suspended outer frame. Empty frames are omitted.

Here is the ordinary recursion expressed as stack instructions. The tree $C$ from the preceding link is the most recently finished nonprimitive child of some assembly $P$. If $P$ already has stored siblings, its frame is the exposed top and we append $C$ to these siblings. Otherwise $C$ starts a new frame and the existing stack, if any, is its suspended outer frame. If $C$ completes the nonprimitive children of $P$, we instead immediately expose all of them and the suspended outer frame, if present, to execute $P$. Here $S_1$ has no $C$. A link with only primitive children can be executed while holding an unrelated stack. Upon return, its resulting tree starts or extends the appropriate frame by the same instructions.

Only nonempty frames ever occupy space. If a frame for rank $j$ is suspended while descending into a further child, that child has rank at most $j-2$, since the first child is already stored. For the formal final assembly with rank $a-1$ the same inequality holds. Thus there are at most $a/2+2$ simultaneous suspensions, counting even one planned suspension of the current top.

## Supply and link operations

The initial $k$ disjoint queries produce $k$ unary chains of SCCs. Each chosen chain length between $2$ and $k-2$ is attainable by making the first block strongly connected and leaving the remaining entries singleton. Because every such chain has length at least two, the scheduler indeed takes all isolated vertices first. We retain

$$
p_0=\lfloor k/100.5\rfloor
$$

rows. All other rows have length two. Twice in succession query all $k$ roots and merge them in a single SCC. Each such SCC is resolved immediately. This leaves $p_0$ separate reserve rows. Their effective lengths below are counted after these two deletions. They consist of ordinary reserve rows and certain short disposable rows specified below.

Write $p_t$ for the number of visible roots at $S_t$, $d_t=\lfloor k/p_t\rfloor$ and $u_t=k-p_t d_t$. The plan below arranges that ordinary rows have $d_t$ or $d_t+1$ queried cells, and the package $C$ and exposed frame $A$ (when present) have prescribed counts $c_t=b_t=d_t$. Terminal rows left from $H_{t-1}$ supply at least $8d_t$ freely usable cells in short chains. These counts and all supply depths are determined before setting the initial row lengths.

A $C$ package consists of $c_t$ unary padding vertices ahead of its actual payload. The frame $A$ visible at $S_t$ takes one of two forms.

* If we are adding $C$ to the siblings already in $A$, or are preparing to repair $A$, the frame has length $b_t$ ending at its frame vertex. Its children are those siblings and possibly a suspended outer frame.
* If we are starting a different frame, $A$ is to be suspended. It has a stem of length $b_t+h+b_v$, where $v$ is the supply call immediately after the link that will return to this frame. At offset $b_t+h$ is an auxiliary branching vertex. It has, in addition to the stem continuation, exactly $L_\ell$ borrowed reserve rows as children. The actual frame endpoint at offset $b_t+h+b_v$ holds the previously completed siblings and any further suspended outer frame. When $S_t$ takes $b_t$ vertices, this leaves $h+b_v$ vertices. The first $h$ of these will be absorbed in the linking call that finishes the intervening assembly, including the auxiliary branching vertex as its last selected cell. Its $L_\ell$ borrowed rows then return to the reserve and the remaining $b_v$ vertices give the correct first form at $S_v$.

A suspension of the second type lasts until the assembly whose frame is immediately above it is linked. This can be the imminent linking call if $C$ is the only nonprimitive child of that assembly. The frame always returns in the short first form. Sometimes the link just completed was itself the first child of a further assembly whose frame does not yet exist. The returned frame is then needed in the long second form again. We insert a repair pair, described below, before proceeding. The traversal determines these events in advance. Each ordinary link can cause at most one repair, which explains the count $T\le 2U$. When a newly stored frame is needed for suspension at its very next supply, we can give it the second form directly.

### Supply call before a link

At $S_t$ expose to $H_t$ precisely the children for its link, any returning outer frame, the padding rows for $H_t$, and one new reserve gate $R$. A link with no nonprimitive children needs two fresh primitives and keeps the stack hidden. If the most recent $C$ completed an assembly's nonprimitive children, append it and expose these children in the same call. This includes the case where $C$ was the only such child. In the latter case any previously visible unrelated frame is suspended and exposed directly as the returning outer frame. If $C$ did not complete the nonprimitive list, it must be stored. The next link is the first link at the bottom of a fresh recursive descent, so no stored child is needed for it.

To implement this description let the response have the following consecutive pieces.

1. A first SCC absorbs the queried prefixes of the rows designated for the next link as primitive inputs and padding rows. When exposing completed children, it also absorbs the queried prefixes of $C$ and the visible frame, as applicable. Old completed children, the root underneath $C$'s padding, and the returning frame, if any, thus become visible. Other unneeded interior tokens may be assigned to this SCC. There are always many distinct padding rows in the SCC.
2. $R$ has $h-1$ unary vertices followed by the SCC of the final queried cells of all ordinary and future disposable reserve rows staying in the reserve, excluding any rows lent to a new suspended frame. The unary vertices are taken from the queried interiors of these same rows. Order them compatibly and put any excess interior cells in the first SCC. The last vertex of $R$ has all those reserve tails as children.
3. If storing $C$, add a new frame as the last part of the response, attached to the end of $R$. End the frame with an SCC containing the final queried cells of $C$ and of the exposed old frame, if present. Include the last cells of at least three separate freely usable terminal rows to guarantee a legal SCC. If the old frame was of the first form, its children become children of this final SCC. If it was of the second form, its reduced stem is one child. In either case the actual payload of $C$ is another child. This is exactly the desired new frame. The needed short unary prefix of length $b_{t+1}-1$ in the first form, or short terminal segment of length $b_v-1$ in the second form, is supplied by the freely usable rows. Their remaining initial tokens and any unneeded initial cells of $C$ and the old frame may go in the first SCC, keeping order along every row. In the second form make the preceding $b_{t+1}+h$ vertices from a loan of $L_\ell$ reserve rows. Use $b_{t+1}+h-1$ of their queried interior cells and then an SCC of their last queried cells. This is the auxiliary branching vertex advertised above.

The supply query thus resolves exactly the first SCC. The reserve gate hides the new frame from the next linking call.

### Linking call

Exactly $a$ roots with at least $h$ initial vertices are now visible. These are the two or three ordinary link inputs (one during a repair), $R$, the returning frame if present, and enough padding rows to complete the count. Their top $h$ cells fill the query. One padding row ends precisely here, eight others have only short tails ending at the next supply, and the rest are rotating ordinary filler rows.

The first SCC absorbs the $h$ selected vertices of $R$, the returning frame if present, and all the padding prefixes except for the last $c_{t+1}$ tokens of the row ending here. Its children include the returned reserve rows, any borrowed rows released from the auxiliary branch, the stored or returning stack if any, and all surviving padding tails. After this SCC, place the $c_{t+1}$ withheld tokens as a unary stem and then concatenate the input stems as prescribed. This creates the required padded $C$ and resolves precisely the first SCC.

### Repair pair

Suppose a just-returned exposed frame $A$ has the short first form and the next ordinary assembly calls for suspension. At the repair supply $S_t$ expose only the current payload as a link input, consuming the padding of $C$ in the first SCC. Rebuild $A$ alone behind $R$ exactly as for storing a frame in the second form. Its terminal SCC uses the last queried cell of $A$ and the ends of three disposable tails, omitting $C$. All children of the short frame are thus preserved. Place the loan and the two unary segments as in the ordinary construction. At $H_t$ perform a unary link. The sole payload input keeps its entire stem and all attachments, and the newly withheld terminals restore its supply padding. Thus $S_{t+1}$ has the same payload and the same stack of siblings, with the top properly prepared for suspension. No ordinary assembly steps occur during the repair. In particular no further repair is needed until another ordinary link occurs.

For example, when building a rank-five assembly with its rank-four child already stored, the next child has rank three. Its first child has rank two. The rank-five frame can first return after the rank-two link. The repair pair re-pads this same frame so it can wait through the rank-three assembly.

### Final supply

At $S_{T+1}$ expose the completed nonprimitive children of the formal assembly in the same manner. Expose one ordinary fresh primitive row as the first of the two required $B_0$ trees. For the second, use the remaining ordinary reserve. After the initial SCC (which also absorbs the disposable tails), place $\lfloor k/2\rfloor$ compatible interior tokens from these rows in a unary chain and finish with an SCC of their last queried vertices. This second primitive stream may have arbitrary branching after its long stem. The steady part never reaches the end of that stem. There is no suspended frame left. The forest is now $F_{a-1}$.

## Numerical feasibility and the last partial level

We give the details because the secondary tie rule and the divisibility of the supply widths matter.

There are exactly nine disposable rows for each $H_t$. They are present from the outset and are never lent or used as rotating fillers. All other initial rows after setup are ordinary, with effective length $\lfloor 7k/8\rfloor$. Designate at most $r$ of them as the primitive inputs, never lending or using those as fillers. Use a separate pool of $\lfloor p_0/5\rfloor$ ordinary rows as rotating fillers. The remaining pool suffices for the loans. Assign different rows to simultaneously outstanding loans.

A loan exists precisely while its auxiliary branching vertex exists. This includes the interval when the frame is still exposed and is about to be suspended. The loans are nested by the stack discipline, even when one is about to be returned by the next link. A new loan is only made when a frame is stored or repaired, in which case the next link uses primitive children or a sole repair input and returns no earlier loan. When a frame is extended by a further sibling, it has no loan of its own. Thus outstanding loans occupy the first consecutive levels $1,\ldots,\ell$, with $\ell\le a/2+2$.

To arrange slack in the last supply layer, vary the loan amounts by nesting level. Put $P_0=p_0$, $L=\lceil 1.1p_0/a\rceil$. For $1\le i\le\lfloor a/2+2\rfloor$ let $P_i$ be the largest integer at most $P_{i-1}-L$ at distance at least $100r$ from every point $k/j$, $99\le j\le260$. Set $L_i=P_{i-1}-P_i$. The initial $P_0$ already has this separation because $k\ge10^9r$ and $|1/100.5-1/j|>4\cdot10^{-5}$ for these integers. Since the sequence is decreasing, the total extra cost satisfies

$$
 \sum_i (L_i-L)\le162(200r+2).
$$

Indeed each extra skipped integer lies in one of the 162 forbidden intervals and can be skipped only once. In particular the total size of simultaneous loans is at most

$$
 (a/2+2)L+162(200r+2)<0.57p_0
$$

for sufficiently large $a$. The loan pool is therefore more than adequate.

The root count is determined by the stack operations alone. With $\ell$ outstanding loans, currently lent rows are hidden and all other unconsumed reserve rows are exposed. The only other possible roots are the current package and the stack. At most $r$ primitives and $9T$ disposables have been consumed, so

$$
 P_\ell-20r\le p_t\le P_\ell+2,
 \qquad 0.4p_0\le p_t\le p_0+2.
$$

Consequently $99\le d_t\le259$. Applying the separation to $j=d_t,d_t+1$ gives

$$
 u_t=d_t(k/d_t-p_t)\ge100r,
 \qquad p_t-u_t=(d_t+1)(p_t-k/(d_t+1))\ge100r.
$$

Here $p_t$ differs from $P_\ell$ by at most $20r$, so both distances are at least $80r$ before multiplication. All supply widths and loan sizes are thus specified by the predetermined schedule.

Each loan provides at least $98L>h+261$ interior tokens. The eight free rows supply at least $8\cdot99$ tokens, ample for any short terminal segment and the three endpoint tokens. At the first supply no frame is being stored, so no such free rows are needed. The rows remaining for the reserve gate supply more than $h$ interior vertices since their number is $\Omega(p_0)$ and $h=o(p_0)$. At the final supply no loans remain, and the ordinary rows not needed for exposure provide more than $k/2$ interior tokens, as at most one boundary per row and only boundedly many other prefixes need be set aside.

Rotate ordinary fillers cyclically through their pool. Each is used at most $1+Ta/\lfloor p_0/5\rfloor$ times in linking calls, costing less than $k/100$ vertices for all sufficiently large $a$. All supply calls together cost any one row at most $260(T+1)<k/100$. Thus ordinary rows survive every required use. Primitive streams in the assembled trees have more than $0.85k$ vertices including their top stems and at most $0.875k$. Once used in an assembly their inner payload vertices are never consumed during preparation, since the short prefix is provided separately.

Assign the row ending at $H_t$ effective length

$$
 h+\sum_{i=1}^t(d_i+1),
$$

and each of its eight companions that length plus $d_{t+1}$. These are at most $h+260(T+1)<k/10$ for sufficiently large $a$. They permit the initial SCC construction. At each supply the eight expiring rows, if present, have exactly $d_t$ remaining cells. Future disposable rows have at least $d_t+1$ cells. We verify inductively that they all receive $d_t+1$ slots, while $C,A$ always receive just $d_t$ slots when present.

Indeed the first $d_t$ levels have exactly $p_t d_t$ vertices because every root has that many initial unary cells, with branching allowed at the last cell. At depth $d_t$ the future disposable rows have subtree sizes below $k/10$ and ordinary rows have sizes between $k/2$ and $k$. Every candidate below $C$ or $A$ at that depth has size greater than $k$. For $C$ this is the root of a completed nonprimitive tree containing at least two streams. For a frame awaiting suspension the next vertex still contains at least one such tree. For a frame ending exactly at this depth cut, each released child is either a completed nonprimitive sibling or a suspended outer frame containing such a sibling. Only nonprimitive children are ever stored, so there are no small primitive-root exceptions. The $u_t$ slots suffice for all future disposable rows since they number at most $9T<100r$. There are at least $p_t-10$ available ordinary and future disposable candidates, enough for all $u_t\le p_t-100r$ slots. Hence all remaining slots go to ordinary rows and no extra slot reaches a package or frame. This proves the inductive prescription, without using any tie preference among the ordinary rows.

Every required comparison, including the last supply and the steady part, has now been accounted for. Since the target is full sorting, the unresolved forest persists throughout the claimed number of calls, proving the theorem.

## Extension to every sufficiently large capacity on the square diagonal

**Theorem.** For every sufficiently large integer $k$ there is a tournament on $n=m=k^2$ requiring $\Omega(k\ln k)$ induced-subtournament queries by this scheduler.

Use

$$
 a=\lfloor\log_2(k/10^9)\rfloor+1,\qquad
 r=2^{a-1},\qquad
 h=\lfloor k/a\rfloor-1,\qquad b=k-ah.
$$

Thus $10^9r\le k<2\cdot10^9r$, $a\le b<2a$, and $b<h$ for large $k$. We give the adjustments to the preceding construction. Their purpose is to occupy exactly the $b$ remaining positions of every linking and steady query.

### The steady schedule

Attach $b$ extra, mutually disjoint unary chains to the vertex in position $h-1$ of the first stem of $F_{a-1}$. Call these chains the arms. They will each have more than $r\lfloor a/4\rfloor$ vertices. Positions start at one. In addition to the usual $ah$ vertices the first $h$ levels of the forest now include precisely the $b$ heads of these arms. Thus the query is forced.

Form the usual response on the $a$ principal stems. At position $h-1$ of the first stem of the suffix, which will be next round's first stem, combine that vertex and the $b$ arm heads in one SCC. Each arm head is below the old first stem's penultimate vertex but unrelated to this suffix vertex and to the other heads. They lie in only two old root trees here, so we spell out the legality. The chosen $b+1$ old components are pairwise incomparable. Orient a directed cycle through their representatives and use the new block in the indicated place. The old first stem resolves, and its arm heads have moved into the new block, which now has precisely the shortened arms attached at its penultimate position. All other principal links are unchanged. The same step can therefore be repeated $r\lfloor a/4\rfloor$ times, with the balance argument of the first theorem unchanged.

### Additional rows for linking calls

At every $H$ call give one additional disposable row exactly $b$ remaining vertices, terminating at that call. It contributes $b$ cells to the first SCC. The rest of the $H$ query still consists of $a$ roots with exactly their first $h$ vertices queried. In addition to the nine previous disposable rows, some links will use extra disposable rows each ending at that call with exactly $h$ vertices. These replace rotating fillers among the $a$ roots. As in the preceding proof, the initial effective length of each new disposable is its terminal length plus $\sum_{i\le t}(d_i+1)$ for its designated link $H_t$. It therefore receives exactly $d_i+1$ cells at every preceding supply through $S_t$. The count verification below includes these rows.

### Preparing the arms

Partition the $b$ arms into three groups as evenly as possible. An arm starts with its own fresh ordinary primitive row, separate from the $r$ basic streams. Its launch link uses this sole principal input together with $\lfloor a/3\rfloor$ extra terminating rows of $h$ cells each. Withhold all the cells of these extra rows from the initial SCC. After that SCC, put the usual $d_{t+1}$ cells of package padding, then concatenate the withheld rows and the selected stem of the fresh primitive. Its original continuation stays attached. This makes a padded unary chain with unpadded length at least $0.85k+h\lfloor a/3\rfloor>k+1$.

Now perform $a^2$ unary extension links on that payload. Each extension has just the current chain as principal input. One extra terminating row of length $h$ contributes its last $\lfloor h/2\rfloor$ cells immediately after the package padding and before the input stem. Its unused prefix goes into the first SCC. This increases the payload length by $\lfloor h/2\rfloor$. The selected $h$ cells of the old chain are preserved. After the later loss of $h$ vertices during collection, the resulting arm still has length at least

```math
0.85k+h\lfloor a/3\rfloor +a^2\lfloor h/2\rfloor-h
 > r\lfloor a/4\rfloor+1.
```

The supply before an extension exposes just the payload by consuming its short padding, as for a repair. If a frame is present, keep it behind $R$ by rebuilding its short form alone from terminal tokens and the last queried cell of that frame. This preserves its children, including any already suspended outer frames. Use the short form throughout the consecutive extensions. In the supply before the final extension, give the frame its long form by a loan if it will be suspended when the completed arm is next handled. The short form is also used when a preceding supply stores a frame before an arm launch. Thus an arbitrary number of unary extensions can occur while the same stack remains stored. No further loan or repair is charged to the intermediate extensions.

### Collecting and attaching

Each group of arms is assembled as one auxiliary tree. Build the arms one at a time, using the ordinary stack operations to save those already finished. In the group's assembly link take all its arms as the principal inputs. This occupies at most $\lceil b/3\rceil$ of the $a$ available long stems. Use their first $h-1$ cells as follows. Reserve $h-1$ of those interior cells, in compatible order, to make a single unary prefix after the package padding. One can take all of them from the same arm. The other interior cells go in the first SCC. Merge the last selected cell of every arm in the group into one SCC after this unary prefix. These endpoints belong to distinct input trees and there are at least three. This makes a tree with a stem of exactly $h$ and the remaining arms attached to its end. Its total size is greater than $k$. It can be stored as a nonprimitive child.

Modify only the construction of the largest member $B_{a-2}$ of the final forest. After its three usual nonprimitive children are complete, build and store the three auxiliary trees as additional children of this assembly. At its link the six principal inputs are visible. Link the three ordinary stems as before. At the $(h-1)$-st vertex of the first ordinary stem merge that vertex and all $3h$ selected auxiliary-tree vertices into a single SCC. The old roots are distinct, so the block rule applies. This gives the desired $b$ arms at position $h-1$, with the original $h$-th principal vertex following the block. This modified $B_{a-2}$ is the first completed child of the formal final assembly. Its payload is hidden behind padding or a stored frame until the final supply exposes it. In particular no intermediate linking call queries the widened payload. Its first query is the steady step.

### Counts and applicability of the construction

The new ordinary links comprise $b$ launches, $ba^2$ extensions and three collections. The ordinary tree links still number at most $r-1$. Each ordinary link gives at most one repair, and the extension sequence explicitly needs none between consecutive extensions. Thus $T\le2(r+b+ba^2+3)<3r$ for large $a$. There are $10T+b\lfloor a/3\rfloor+ba^2<31r$ disposable rows and at most $r+b$ ordinary primitive inputs. The extra frame depth for collecting the arms is bounded by two, since these collections occur only directly inside the largest assembly. Allowing $\lfloor a/2+4\rfloor$ loan levels leaves the $0.57p_0$ estimate unchanged for sufficiently large $a$. All the new links leave many ordinary filler rows available. At the largest collection at most $\lceil b/3\rceil$ stems serve as inputs, at most two more as reserve gate and returning frame, and nine as standard disposables. The launches use at most $\lfloor a/3\rfloor$ extra stems besides one input, the ordinary disposables and the gate.

Use the same variable loan sizes and separation construction with the slightly increased number of levels. Now $P_\ell-35r\le p_t\le P_\ell+2$, giving both supply slacks at least $100r$ exactly as before, since each distance before multiplying is at least $65r$. The variable $p_0$ is still $\lfloor k/100.5\rfloor$. All the size and rotation estimates continue to hold with $T<3r$, and the loan still supplies $98L>h+261$ interior vertices. Every new arm payload competing for an extra slot at a supply has size greater than $k$, as do the collectors and all the nonprimitive payloads they replace. A stack holds only such completed objects, never a bare primitive stream. Every future disposable has size below $k/10$, and there are fewer than $31r$ of them. Therefore the supply proof still assigns all future disposables their extra cell and leaves every package and frame at exactly $d_t$ cells. The last supply and the balance proof are unchanged except for the prepared arms. This proves the claimed bound for every sufficiently large $k$ on the square diagonal.

## Finite checks and scope

The [rotation check](../code/verify_rotation.py) starts at the constructed forest and checks both versions of the repeated operation. In 54 small tests it checks 4,536 queries, the depth layers, direct comparisons, legality of the new cyclic blocks and the number of advances of every stream. It also checks the resource inequalities on 11,580 intervals of supply widths at twelve large capacities. It does not simulate the entire preparation. The proof of reachability from isolated vertices is the construction above.

This is a research proof. The constants deliberately leave substantial slack and give no estimate of the smallest instance showing this asymptotic behavior.
