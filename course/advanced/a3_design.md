# A3 · Auctions and market design | Game theory

## A3.1 Deriving the first-price bid
@meta needs=2.5,A0.6,A2.1 widget=bid-shading
### The problem
In a sealed first-price auction you pay what you bid. Bid your value and you never gain anything; bid too low and you rarely win. The general course gave the result $b=\frac{n-1}{n}v$ for uniform values. Here is where it comes from, for **any** distribution.

### Two lines with the envelope theorem
Values are independent draws from $F$. In a symmetric equilibrium the highest value wins, so a bidder with value $v$ wins with probability $G(v)=F(v)^{n-1}$. Let $U(v)$ be her equilibrium expected surplus:

$$U(v)=\bigl(v-b(v)\bigr)\,G(v)$$

By the envelope theorem, only the direct effect of $v$ counts: $U'(v)=G(v)$. Integrate, with $U(0)=0$, and equate:

$$b(v)=v-\frac{\int_0^{v}G(x)\,dx}{G(v)}$$

The second term is the **shading**. It equals the expected value of the strongest rival's shortfall: $b(v)$ is the *expected highest value among rivals, given that they are all below yours*. You bid what you expect the second-best to be worth.

### Check with uniform values
On $[0,1]$, $G(x)=x^{n-1}$, so the shading is $\frac{v^{n}/n}{v^{n-1}}=\frac vn$ and $b=\frac{n-1}{n}v$ ✓.

### What moves the bid
- **More bidders:** less shading. From 2 to 5 bidders at $v=100$: from 50 to 80.
- **Stronger rivals:** bids rise when $F$ puts more mass near your value.
- **Risk aversion:** with utility $x^{\rho}$, $\rho<1$, uniform values give $b=\frac{n-1}{n-1+\rho}v$. A risk-averse bidder pays to reduce the chance of losing.

### Best response without equilibrium
You rarely know that rivals play the equilibrium. With an estimate $H(b)$ of the probability that $b$ wins, maximise $(v-b)H(b)$:

$$v-b=\frac{H(b)}{H'(b)}$$

Compare the optimal pricing rule $p-c=\frac{q}{-q'}$ (A1.3): the same formula. **An auction bid is a price, and winning probability is its demand curve.**

> **Worked example.** Past data suggest $H(b)=(b/80)^2$ for $b\le80$, and $v=90$. Then $H/H'=b/2$, so $90-b=b/2$ and $b=60$. Win probability $0.5625$, expected surplus $30\times0.5625=16.9$. Bidding 75 wins more often (0.879) but earns 13.2.

@num First-price auction, values uniform on [0, 200], 4 risk-neutral bidders, your value 160. Equilibrium bid?
= 120
c 160*3/4
! 3/4 × 160.
@num The probability that a bid b wins is estimated as (b/50)³ for b up to 50, and your value is 60. Best bid?
= 45
c 60*3/4
? v − b = H/H' = b/3.
! 60 = (4/3)b.
@num First-price auction, uniform values, 3 bidders, risk aversion ρ = 0.5 (utility √x), value 100. Equilibrium bid?
= 80
c 100*2/(2+0.5)
? b = (n − 1)/(n − 1 + ρ)·v.
x 66.7 | that's the risk-neutral bid.
! 2/2.5 × 100.
@num Two bidders have values uniform on [0, 1]. Expected surplus of a bidder with value 0.8 in the equilibrium of the first-price auction?
= 0.32
c 0.8**2/2
? U(v) = ∫G = v²/2.
! (0.8 − 0.4) × 0.8.
@mcq In a symmetric first-price equilibrium, a bidder with value v bids…
+ the expected highest rival value, given that all rivals are below v
- half of v whatever the number of rivals | that's only the uniform case with two bidders.
- v minus a fixed profit margin
- the average value of all bidders
! Shading is exactly the expected gap to the strongest rival.

## A3.2 Revenue equivalence and the optimal reserve
@meta needs=A3.1,2.6 widget=reserve-price
### Revenue equivalence, properly
Suppose values are independent and private, bidders are risk-neutral, the highest value always wins and a bidder with the lowest value expects zero. From the envelope argument, $U(v)=\int G$ depends **only on the allocation**, not on the payment rule. So every such auction gives each bidder the same expected payment and the seller the same revenue:

$$E[\text{revenue}]=E[\text{second-highest value}]\;=\;\frac{n-1}{n+1}\ \text{for uniform }[0,1]$$

The theorem is most useful backwards. When two formats give different revenue in practice, one of the assumptions fails, and that tells you which one matters: risk aversion favours first-price; correlated values favour open ascending auctions.

### Virtual value: marginal revenue in disguise
Myerson (1981) showed that expected revenue equals the expected **virtual value** of the winner:

$$\psi(v)=v-\frac{1-F(v)}{f(v)}$$

Treat $1-F(p)$ as "quantity sold at price $p$": then $\psi$ is exactly the marginal revenue of that demand curve. The optimal auction sells to the highest virtual value, if it's above the seller's own value $v_0$. So the best reserve solves

$$\psi(r^*)=v_0$$

For uniform values on $[0,\bar v]$: $\psi(v)=2v-\bar v$ and $r^*=\frac{\bar v+v_0}{2}$. **It doesn't depend on the number of bidders.** It is the monopoly price.

### What a reserve does
It sometimes leaves the object unsold, even though someone values it above $v_0$. The seller accepts that loss because in other cases the reserve replaces a low second bid. With two uniform bidders on $[0,1]$: no reserve gives $1/3$; reserve $0.5$ gives $5/12$, a gain of 25 %. With ten bidders the gain is almost nothing.

> **Bulow and Klemperer (1996).** One extra bidder is worth more than any reserve price: with no reserve, 3 uniform bidders give 0.5, beating 2 bidders with the optimal reserve, 0.417. **Before fine-tuning rules, attract participants.**

### Derivation of 5/12
Second-price auction, two bidders, reserve $r$. Exactly one above $r$: probability $2r(1-r)$, pays $r$. Both above: probability $(1-r)^2$, pays the lower one, on average $r+\frac{1-r}{3}$. At $r=\frac12$: $\frac12\cdot\frac12+\frac14\cdot\frac23=\frac{5}{12}$ ✓.

### Where people go wrong
Setting the reserve at the seller's own value, "so as not to lose money". That protects from regret but ignores market power: the optimal reserve is strictly higher.

@num Values uniform on [0, 300]; the seller values the object at €60. Revenue-maximising reserve (€)?
= 180
c (300+60)/2
x 150 | that's with a seller's value of zero.
! (300 + 60)/2.
@num Two bidders, values uniform on [0, 1], second-price auction with reserve 0.6. Expected revenue?
= 0.4053 ~0.003
c 2*0.6*0.4*0.6+0.4**2*(0.6+0.4/3)
? One above the reserve: pays 0.6. Both above: pays the lower value, on average 0.6 + 0.4/3.
! 0.48 × 0.6 + 0.16 × 0.7333 = 0.288 + 0.1173.
@num Four bidders with values uniform on [0, 900], no reserve. Expected revenue (€)?
= 540
c 900*3/5
! (n − 1)/(n + 1) × 900.
@num Values have density f and distribution F. At v = 40, F = 0.75 and f = 0.0125. Virtual value?
= 20
c 40-0.25/0.0125
! 40 − 0.25/0.0125 = 40 − 20.
@mcq The optimal reserve with independent private values and more bidders…
+ stays the same
- rises, because competition is stronger | the reserve only matters when competition fails, and that calculation doesn't involve n.
- falls to zero
- equals the seller's value
! It solves ψ(r) = v₀, where n doesn't appear.

## A3.3 The winner's curse, with numbers
@meta needs=2.6,F9.8,A3.1 widget=winners-curse
### The set-up
An oil field, a company for sale, a used machine: the object is worth roughly the same $V$ to everybody, but nobody knows $V$. Each bidder has an unbiased estimate $s_i=V+\text{error}$. **Unbiased individually, biased for the winner**, because the winner is the one with the most optimistic error.

### How big is it?
Let errors be normal with SD $\sigma$. The expected maximum of $n$ standard normals is $m_n$:

| $n$ | 2 | 3 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- |
| $m_n$ | 0.56 | 0.85 | 1.16 | 1.54 | 1.87 |

The winner overestimates by about $m_n\sigma$. With $\sigma=€10\text{m}$ and 10 bidders, somebody who bids their estimate overpays by €15m **on average**.

### The correction
Ask not "what is it worth given my estimate?" but **"what is it worth given my estimate *and* the fact that everybody else's was lower?"** Condition on winning before you bid. A first approximation is to lower the estimate by $m_n\sigma$, and then shade as in A3.1 to keep a margin.

Note the reversal. With private values, more rivals means bid **more** aggressively. With common values, more rivals also means a stronger curse, so the correction **grows**. For large $n$ the second effect can win.

### Worked example with a prior
Suppose $V$ is uniform on $[0,100]$, and a seller knows $V$ but you don't. Whatever you own is worth 1.5 times as much to you as to them. You make a take-it-or-leave-it offer $p$. The seller accepts only if $V\le p$, so given acceptance the average $V$ is $p/2$, and it is worth $1.5\cdot\frac p2=0.75p$ to you. **Every positive offer loses 25 % on average.** You should offer zero, although trade would always create value. This is Bazerman and Samuelson's *acquiring a company* problem. Most people, including MBA students, offer between 50 and 75.

### Who should fear it most
Bidders with the **noisiest** information, since their maximum error is larger. Against someone who knows more than you, you win mostly when you shouldn't.

> **Analogy.** The guest who wins the "guess the number of sweets in the jar" game by *paying* their guess goes home with an expensive jar.

@num Ten bidders each have an unbiased estimate with error SD €4 million; the expected maximum of 10 standard normals is 1.54. Average overestimate of the highest estimate (€ million)?
= 6.16
c 1.54*4
! 1.54 × 4.
@num A target firm's value V to its owner is uniform on [0, 200] and it is worth 1.6·V to you. The owner knows V and accepts any offer above it. Expected profit from offering 100, counting the cases where it is refused?
= -10
c 0.5*(1.6*50-100)
? If the offer is accepted, V averages 50.
x 60 | that uses the unconditional average V = 100; acceptance tells you V is below 100.
! Accepted half the time: 0.5 × (80 − 100).
@num A target is worth k·V to you, with V uniform on [0, 100] and known only to the seller, who accepts any offer above V. Smallest k for which a positive offer breaks even?
= 2
c 2
? Given acceptance at p, V averages p/2.
! k·p/2 ≥ p ⇒ k ≥ 2.
@num Your estimate is €50m, error SD €6m, and there are 5 bidders (expected maximum of 5 standard normals 1.16). Estimate corrected for the winner's curse (€ million)?
= 43.04
c 50-1.16*6
! 50 − 6.96.
@mcq In a common-value auction, two more rivals with equally noisy estimates join. Your correction for the winner's curse should…
+ get larger
- get smaller, because you must bid more aggressively to win | competition does push bids up, but the correction itself grows with n.
- stay the same
- disappear
! Being the highest of more estimates is stronger evidence that yours is too high.

## A3.4 Designing the rules: VCG and matching
@meta needs=A3.2 widget=vcg
### Economics as engineering
Mechanism design reverses game theory: choose the outcome you want, then find rules under which self-interested people produce it. The key constraint is **incentive compatibility**: telling the truth must be each person's best move.

### VCG: pay the harm you cause
Choose the allocation that maximises total reported value. Charge each person

$$t_i=\underbrace{\text{others' value if }i\text{ weren't there}}_{W_{-i}}-\underbrace{\text{others' value now}}_{W-v_i}$$

Your payment doesn't depend on your own report except through the allocation, so lying can only hurt you. With one object this *is* the second-price auction.

> **Worked example: two ad slots.** Slot 1 gets 100 clicks, slot 2 gets 60. Values per click: A 10, B 7, C 4. Efficient: A first, B second.
>
> - A pays the harm to B and C: without A, B gets slot 1 and C slot 2: $700+240=940$. With A present, the others get $420$. A pays **520**.
> - B pays: without B, A 1000 + C 240 against A 1000: **240**.
>
> Under the *generalised second price* used by search engines, A would pay B's bid per click, $7\times100=700$. It looks like VCG but isn't truthful: with those numbers A does better by bidding 5 and taking slot 2 at C's price.

VCG is rarely used for big sales: revenue can be low, it's vulnerable to collusion, and combinations explode. Theory gives the benchmark, engineering makes the compromises.

### When money isn't allowed: matching
Kidneys, school places and hospital residencies can't be sold. **Deferred acceptance** (Gale and Shapley, 1962): each student applies to the favourite; each school *provisionally* keeps the best and rejects the rest; the rejected apply to their next choice; repeat.

- The result is **stable**: no student and school would both rather have each other.
- It is the best stable matching for the side that proposes, the worst for the other.
- Truth-telling is a dominant strategy for the proposers.

The alternative "immediate acceptance" (first choices first, final) punishes honesty: list an oversubscribed school first and you may lose your second choice too. Boston abandoned it in 2005 for exactly that reason. Roth and Shapley won the 2012 Nobel prize for this work.

### Three questions for any market you design
1. Is it safe to be honest?
2. Does it bring in enough participants, or do they trade earlier and elsewhere?
3. What happens when somebody tries to game it?

@num Two identical items, one per bidder; values 50, 42, 30 and 18. VCG payment of the highest bidder?
= 30
c 30
? What do the others lose because this bidder is present?
x 42 | the second bidder still gets an item; the one displaced is the third.
! Without them, the third bidder (30) would get an item.
@num Ad slots with 200 and 100 clicks; values per click 6, 5 and 2. VCG payment of the bidder in the top slot (€)?
= 700
c (5*200+2*100)-5*100
? Others' value without the top bidder, minus others' value with them.
! 1,200 − 500.
@num Ad slots with 200 and 100 clicks; values per click 6, 5 and 2. Under the generalised second-price rule with truthful bids, payment of the bidder in the top slot (€)?
= 1000
c 5*200
! Next bid (5) times 200 clicks.
@num Three projects, only one can be built. Reported values: Ann 40 for X; Bob 30 for Y; Carl 25 for Y. Y is built. VCG payment of Bob?
= 15
c 40-25
? Without Bob, X would be chosen (40 against 25).
! Others' value without Bob is 40; with Bob it's Carl's 25.
@mcq In deferred acceptance with students proposing, a student should list first…
+ their true favourite, even if admission is unlikely
- a school where they're likely to be admitted | rejections cost nothing here: applying later doesn't lower your chances at the next school.
- the school with most places
- their second choice
! Provisional acceptance makes honesty safe.
