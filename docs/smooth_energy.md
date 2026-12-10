# A smooth potential for root merges

For the transitive scheduler, there is one fixed input for each $n,k$ with
```math
Q(n,k,m)\ge c (n+m\ln n)/k - C m\ln(2k)
```
simultaneously for every $m$. The constants are absolute. Thus the bound $(n+m\ln n)/k$ is sharp in order if $\ln n\ge C' k\ln(2k)$ for a sufficiently large absolute constant $C'$.

Use the stage decomposition and list bookkeeping of the [large-$`n`$ argument](large_n_lower.md), with the following new potential and root ordering. A regular call joins the $k$ smallest roots whenever there are more than $k$ roots. The next call selects all roots and possibly some descendants, ends the stage, and uses decreasing old subtree sizes. Every such terminal call resolves at least one vertex and has total log growth at most $k\ln k$. Use the first stage's regular calls as setup, ordering roots by decreasing weight. On regular calls after setup use the new order below. As before, every reply is an old-order linear extension, so one final total order reproduces the whole execution. Mark the first $m$ vertices only for analysis. The stopped run has at most $m$ terminal calls, and the sum of logarithmic subtree gains on marked vertices is at least $m(\ln n-1)$.

## Smooth clipped energy

Write $B=2k$, $\epsilon=B^{-16}$, $c_0=(1-\epsilon)^2$. For positive arguments define
```math
E(s,b)=-\ln(\epsilon+c_0 sb/(s+b)^2),
 \qquad E(0,b)=0.
```
This is nonnegative and at most $16\ln B$. It is symmetric on positive arguments and increasing with $|\ln(s/b)|$. It is 1-Lipschitz as a function of $\ln s$, by differentiating the displayed expression.

For $x\ge y>0$, an adjacent swap of $x,y$ at prefix $s$ decreases the energy sum by
```math
\Delta=E(s,x)+E(s+x,y)-E(s,y)-E(s+y,x)\ge0.
```
If $s=0$ this is equality. Otherwise exponentiating gives a quotient of two products. In the numerator minus denominator the constant $\epsilon^2$ terms cancel. The coefficient of $\epsilon c_0$ is
```math
s(x-y)\left(\frac{1}{(s+x+y)^2}
 -\frac{s^2-xy}{(s+x)^2(s+y)^2}\right)\ge0
```
since $(s+x)(s+y)\ge s(s+x+y)$. The ratio of the $c_0^2$ terms is $(s+x)/(s+y)\ge1$.

Here is a quantitative form. Let $x/s\ge8$, $x/s\le 3B^2$, and $y\le x/2$. Then
```math
\Delta\ \ge\ c_1\ln\left(\frac{s+x}{s+y}\right)\min(1,y/s)
```
for an absolute $c_1>0$. Indeed, keep only the $c_0^2$ part of the product difference. In the denominator the two corresponding factors $p=sx/(s+x)^2$ and $q=(s+x)y/(s+x+y)^2$ satisfy $p\ge s/(4x)$, $q\ge y/(4x)$. Thus
```math
e^\Delta-1\ge\frac{c_0p}{\epsilon+c_0p}\frac{c_0q}{\epsilon+c_0q}
 \left(\frac{s+x}{s+y}-1\right).
```
The product of the fractions is at least a positive constant times $\min(1,y/s)$ since $\epsilon x/s\le 3B^{-14}$. Apply concavity of $\ln$.

## Bookkeeping

Each node has a virtual child list ordered by arrival apart from the swaps specified below. Its terms have initial prefix 1 and thereafter the sum of all earlier child weights plus 1. At the start of a stage after setup the last extracted vertex's child list becomes the virtual root list, with starting prefix 0. Count all the root terms and only the child lists of marked parents in the potential. Every root list used before stopping comes from a marked parent. The root list of the initial stage is omitted, since its regular calls are accounted for separately.

Write a regular response in reverse as $v_1,\ldots,v_k$, with weights $b_i$, cumulative sizes $S_i$. Move them to the front of the virtual root list in that order, taking each in turn to just behind those already placed. Every actual crossing will be an inversion, by the sorting rule below. Replace these $k$ by their merged root at the front. Unselected root terms stay unchanged. Each term $E(S_{i-1},b_i)$ for $i\ge2$ transfers exactly to the appended link $E(b_i,S_{i-1})$ at $v_i$, or is discarded if $v_i$ is unmarked. The term for $i=1$ is zero. A link at $v_i$ has original parent weight $a=b_i$, added child weight $b=S_{i-1}$ and gain $g=\ln(1+b/a)$.

The initial disjoint regular calls create at most $m$ marked-parent links. The next setup call, if present, adds at most $m$ and leaves at most $\lfloor n/k\rfloor$ roots. Subsequent setup calls thus add at most $\lfloor n/k\rfloor$ links. Each gain is at most $\ln k$, so setup costs $O(n+m\ln B)$ in gains and energy.

On any terminal call, discard the root list, delete selected child entries using old weights, then append new children using new weights and remove the resolved trunk. A parent loses only smallest children. Delete them in increasing weight. On deleting weight $x$ the first later entry's cost is bounded by $16\ln B$. Any further entry $b$ whose energy increases must have new prefix $s<b$ and $s\ge x$, since at least one weight at least $x$ now intervenes. Its cost is bounded by $\ln(1+x/s)\le x/s$. The relevant prefixes at least double between consecutive such terms, so this costs at most 2 in total. Dropping the initial 1 at root exposure costs $O(1)$ by the same argument. Each new edge costs at most $16\ln B$. Thus the total available energy decrease over all root and marked child swaps is $O(n+mk\ln B)$, with no degree restrictions.

## Ordering and flags

After setup track only regular links with $b\ge M a$, where $M=2^{16}$. These are called large. When a marked parent acquires an unmarked child, charge that gain separately, at most once per response. All individual gains are at most $2\ln B$ as proved below. Links to tracked children selected in a terminal call are paid at $O(\ln B)$ each within $O(mk\ln B)$. An edge lost by simultaneous extraction of its parent and child without any intervening root list costs the same per extracted marked vertex. We may drop a large link if earlier child removals decrease its original prefix $a$ by at least $a/2$. Charge $x/a$ to that link for every earlier deleted weight $x$. Since surviving large links in any one list have their $a$ values increasing by factors at least $M$ and $a\ge x$, a deletion gives only $O(1)$ such charges. This pays for $O(mk)$ dropped links. The only later changes to virtual child order will swap adjacent entries while settling any tracked one of the two. Thus the preceding-mass claims hold at all other tracked entries. A large link with $a<6$ can be paid separately, at most one per exposed list. All remaining large links on exposure are flags with root prefix in $[a/3,a]$ after dropping the unit. The entire rule tracks all eligible links and uses no knowledge of the marks.

For each flagged root $v$ of weight $b$, protect the band
```math
[a^{1/4} b^{3/4},b].
```
These are disjoint since each later large link's original $a$ included the weight of every surviving earlier child. In a regular call, take the selected roots in increasing order of size in the reverse-response list, treating each protected band as one interval. If its flag is selected, put the selected band members originally before the flag first in increasing weight order, then the flag, then the remaining selected band members in increasing order. If the flag is absent, sort normally in that band. Use stable sorting at ties. Every crossing to form this list is an inversion. In particular the only possible adjacent descent in the result is from a selected flag to a later band member. For any earlier and later roots, their weight ratio is at most the maximum band ratio, hence at most $B^{1/2}$ by induction from $g\le 2\ln B$. This yields the next gain bound $\ln(1+(k-1)B^{1/2})\le 2\ln B$, closing the induction. Only bands of flags in the initial list of this stage are used.

## Charging large gains

It suffices to charge gains for marked-parent links, and among large links we can restrict to both endpoints marked as above. Suppose such a link was created by appending child $v$ of weight $b$ to old parent of size $a$. Write $s_0$ for the weight of $v$ just before that old regular call. If $s_0>\sqrt{ab}$, this was an adjacent descent $s_0\to a$ in the reverse-response ordering and hence followed a protected flag. Then
```math
g\le \ln 2+2\ln(s_0/a)\le\ln 2+\tfrac12 g_{\rm flag}.
```
Each flag can incur this charge at most once, and its parent was extracted before the present stage, hence was marked. Summing contributes at most half the total marked gain plus $O(kQ)$. For other large links $s_0\le\sqrt{ab}$.

In the exposing stage of such a remaining link, the root prefix $s$ before the flag can only grow until the flag moves, by later roots crossing it. If an overtaker lies in the protected band, the $k$-smallest boundary must split that band. At most one band can be split per call. Charge $2\ln B$ per such call. Otherwise each overtaker has $y\le a^{1/4}b^{3/4}$. If $s$ reaches $2a$, apply the quantitative swap estimate to the crossings up to that point. Before every such crossing $a/3\le s\le2a$. Also $b/s\le3B^2$, $b/s\ge8$, and $\ln((s+b)/(s+y))\ge c_2 g$ for an absolute $c_2>0$ by $b/a\ge M$. The sum of $\min(1,y/s)$ is at least a positive constant. These swaps pay $\Omega(g)$, and distinct overtaken flags use distinct swaps.

In the remaining case the flag is placed in the selected prefix at a preceding mass $x\in[a/3,2a]$, since all formerly earlier roots at the time of placement are smaller than the band and are placed earlier. It receives a new child of weight $x$. The immediately preceding child has size $z=b-s_0$, created by that old regular call. It remains the last child since no selection of $v$ has occurred in between and $z$ was too large for a tiny-child exchange at creation. Exchange these two entries in $v$'s virtual list. The prefix is $s_0$. We have $z/s_0\ge\sqrt{b/a}-1$, $z/s_0\le B^2$, $x\le z/2$ and
```math
\ln\frac{s_0+z}{s_0+x}\ge \ln\frac{b}{\sqrt{ab}+2a}\ge c_3 g.
```
Here one uses the product proof of the quantitative estimate directly, because $z/x\le 3B^2$ by $x\ge a/3$. Thus both fractions in that proof are bounded below by absolute constants, even if $x/s_0$ is small. The swap decrease is $\Omega(g)$. It occurs in a marked list for every charge of interest. Settle the old link to $z$ as well, so its increased prefix does not invalidate the rule for other tracked links. The newly appended tiny child has $x\le 2a\le 2b/M$, so it is never a tracked link. The only extra charge required for this settlement is the positive excess $(g_z-g)_+$ with $g_z=\ln(b/s_0)$, when the link to $z$ also had marked parent. In the latter case the swapping vertex $v$ is marked, so that the swap pays $O(g)$ even if its own original parent link was already excluded from some other charging class.

To bound these excesses, consider the successive gains $G_i=\ln(S_i/b_i)$ in any old regular call, starting with $G_1=0$. The two gains just compared are consecutive entries in that call, with $g_z=G_{i-1}$ and $g=G_i$. Each adjacent pair can be used at most once. Their total positive drops are at most the total positive rises over all reverse-response lists. As
```math
G_i=\ln(1+e^{G_{i-1}} b_{i-1}/b_i),
```
each positive rise is at most $\ln 2+\ln_+(b_{i-1}/b_i)$. The second term can occur only at an adjacent descent from a protected flag. It is bounded by $g_{\rm flag}/4$. Each flag is used at most once for this purpose, and its original parent was marked. Thus the total cost of settling the preceding links, beyond the paid $O(g)$ terms, is at most $O(kQ)$ plus one quarter of the total marked gain.

Let $\Gamma$ be that total gain. All swaps are prescribed with no knowledge of the marks. The only swaps in child lists are made in the small-prefix flag case with $s_0\le\sqrt{ab}$. Such a swap never exchanges a tracked link without settling it. The estimates give
```math
m(\ln n-1)\le\Gamma\le\tfrac34\Gamma+O(kQ+n+mk\ln B).
```
Absorb the first term, and use $n\le kQ$ by the first-output count. This proves the claim.
