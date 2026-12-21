# A2 · Strategy and information | Game theory

## A2.1 Best responses and pricing equilibrium
@meta needs=2.1,2.3,A1.3 widget=reaction-curves
### Set-up
Two firms sell differentiated products: $q_1=a-b\,p_1+d\,p_2$ with $b>d>0$ and unit cost $c$. Each chooses its own price taking the rival's as given:

$$\max_{p_1}(p_1-c)(a-bp_1+dp_2)\ \Rightarrow\ p_1=\underbrace{\frac{a+bc}{2b}}_{\text{base}}+\frac{d}{2b}\,p_2$$

This **best-response function** slopes up. If the rival raises its price, you want to raise yours: prices are **strategic complements**. In Cournot, the best response in quantities slopes *down*: strategic substitutes. That slope tells you how a rival will react to almost anything you do.

### Equilibrium
A Nash equilibrium is where the curves cross. By symmetry

$$p^*=\frac{a+bc}{2b-d}$$

As $d\to0$ you get the monopoly price. As $d$ grows the products are closer substitutes for each other's customers.

### Worked example
$a=100$, $b=4$, $d=2$, $c=10$: $p_1=17.5+0.25\,p_2$ and $p^*=\frac{140}{6}=23.33$. Start from any prices, such as 30 and 10, and let the firms alternate best responses: 20 → 22.5 → 23.13 → 23.28 …. The gap shrinks by the slope, 0.25, at each step. **Convergence happens because the slope is below 1.**

### Your rival's costs are your business
If firm 2's cost falls, its price falls, and your best response is to cut yours as well. Use comparative statics twice: rival's cost → rival's price → your price. If instead *your* cost falls by one euro and is seen by the rival, the direct gain is your quantity, but the rival also cuts its price, which takes some of it back. That feedback is the **strategic effect**.

### When there is no equilibrium in pure strategies
If products are identical and capacity is limited, undercutting by a cent wins the market until prices are so low that someone jumps back up. No pair of prices is stable. The equilibrium is a **mixed strategy**: prices are random, and that randomness is one explanation for sales and promotions.

### Where people go wrong
Treating a rival's current price as fixed when choosing a *permanent* change. The Nash calculation is the price at which nobody wants to move again; the naive calculation is only the first step of the path.

@num Your best response is p₁ = 12 + 0.4·p₂ and the rival's is symmetric. Equilibrium price?
= 20
c 12/(1-0.4)
! p = 12/(1 − 0.4).
@num Demand is q₁ = 120 − 5p₁ + 3p₂, unit cost €8. Your best price when the rival charges €20 (€)?
= 22
c (120+5*8+3*20)/(2*5)
? (a + bc + d·p₂)/(2b).
! (120 + 40 + 60)/10.
@num Two symmetric firms have demand q₁ = 120 − 5p₁ + 3p₂ and unit cost €8. Nash equilibrium price (€)?
= 22.857 ~0.05
c (120+40)/(10-3)
! 160/7.
@num Best responses have slope 0.25. Prices start €8 away from equilibrium and firms alternate best responses. Distance after 3 responses (€)?
= 0.125
c 8*0.25**3
! 8 × 0.25³.
@mcq Two firms compete in quantities (Cournot). One announces a credible expansion of output. The other's best response is to…
+ produce less
- produce more to keep its share | quantities are strategic substitutes: more output elsewhere lowers your marginal revenue.
- keep output unchanged
- exit
! Best responses in quantities slope down.

## A2.2 Commitment: moving first and burning bridges
@meta needs=2.2,A2.1 widget=stackelberg
### The paradox
Having fewer options can make you better off, because it changes what others expect you to do. A general who burns the bridge behind his army tells the enemy that he won't retreat.

### Stackelberg solved
Price $P=a-Q$, unit cost $c$, and let $m=a-c$. The follower's best response is $q_2=\frac{m-q_1}{2}$. The leader puts that into its own profit:

$$\pi_1=\left(m-q_1-\frac{m-q_1}{2}\right)q_1=\frac{(m-q_1)\,q_1}{2}\ \Rightarrow\ q_1=\frac m2,\ q_2=\frac m4$$

| | leader / each | follower | profit of leader | profit of follower |
| --- | --- | --- | --- | --- |
| Cournot | $m/3$ | $m/3$ | $m^2/9$ | $m^2/9$ |
| Stackelberg | $m/2$ | $m/4$ | $m^2/8$ | $m^2/16$ |

The leader's quantity is *not* its best response to $m/4$ (that would be $3m/8$). It would like to cut back afterwards. The advantage exists **only because it can't**. Commitment is the asset, not speed.

### Entry deterrence
An incumbent earns 100 alone, 40 each if an entrant comes in and is accommodated, and 10 if it fights. The entrant gets 40 or −20. The threat to fight is not credible: once entry happens, 40 beats 10. By backward induction, the entrant enters.

Now let the incumbent first sink an investment of 35 that is worth nothing unless it fights, in which case it returns 40. Payoffs after entry: accommodate $40-35=5$; fight $10+40-35=15$. Fighting is now credible, so the entrant stays out and the incumbent earns $100-35=65>40$. **It paid 35 for something it never uses.**

### What makes a commitment work
1. **Visible** before the other side moves.
2. **Irreversible**, or expensive to reverse. Specific, sunk investments qualify; announcements don't.
3. **Understood.**

### Fat cats and lean dogs
Which way to commit depends on the slope of the rival's response:

- Strategic substitutes (capacity): look **tough**, the rival shrinks.
- Strategic complements (prices): look **soft**, the rival also keeps prices high. A price-matching guarantee sounds aggressive, but it removes the rival's gain from undercutting.

@num Market P = 90 − Q, unit cost €18. Stackelberg leader's quantity?
= 36
c (90-18)/2
x 24 | that's the Cournot quantity, m/3.
! m = 72, m/2.
@num Market P = 90 − Q, unit cost €18. How much more does the leader earn than it would in Cournot (€)?
= 72
c 72**2/8-72**2/9
! 648 − 576.
@num An incumbent earns 100 as a monopolist, 45 if it accommodates entry and 20 if it fights. What sunk investment return, received only when fighting, just makes fighting as good as accommodating?
= 25
c 45-20
! Fighting must gain at least 45 − 20.
@num Leader and follower face P = 60 − Q with zero cost; the leader has produced 30. Follower's best quantity?
= 15
c (60-30)/2
! (60 − 30)/2, half of what's left.
@mcq A firm announces: "If anyone enters our market, we will sell at a loss for five years." Without further evidence, a rational entrant should…
+ ignore it, because after entry the threat would hurt the firm that carries it out
- stay out, since the loss would be large | only if the threat would actually be carried out.
- ask for compensation
- enter only if it's larger
! A threat needs a commitment that makes it optimal at the moment it must be executed.

## A2.3 Repeated games: when cooperation holds
@meta needs=2.4 widget=collusion
### The trade-off
Played once, the prisoner's dilemma ends in defection. Repeated without a known end, today's temptation is weighed against tomorrow's punishment. Let per-period payoffs be $C$ (cooperate), $D$ (deviate once) and $N$ (Nash forever after), and let $\delta$ be the discount factor. With grim trigger, cooperation is an equilibrium if

$$\frac{C}{1-\delta}\ \ge\ D+\frac{\delta N}{1-\delta}\quad\Longleftrightarrow\quad\delta\ \ge\ \delta^*=\frac{D-C}{D-N}$$

The numerator is the gain from cheating; the denominator is the gain plus what is lost afterwards.

### Many firms make it hard
Identical products, $n$ firms, monopoly profit $M$. Sharing gives $C=M/n$. Undercutting by a cent takes everything: $D\approx M$. Punishment is $N=0$. So

$$\delta^*=\frac{M-M/n}{M}=1-\frac1n$$

Two firms need $\delta\ge0.5$, five need 0.8, twenty need 0.95. A cartel is an unstable object, and more so with every member.

### What δ really contains
$\delta$ is not only patience. If the game continues each period with probability $\rho$ and the interest rate is $r$, then $\delta=\frac{\rho}{1+r}$. If cheating is detected only after $k$ periods, the relevant discount factor is $\delta^{k}$. So collusion is easier with:

- frequent interaction and **transparent prices** (fast detection);
- few, similar firms;
- stable demand (a slump isn't confused with cheating);
- multi-market contact.

Those are also the warning signs regulators look for. Explicit price-fixing is illegal in the EU, the US and most other places, whatever $\delta$ is.

### Unravelling
If everyone knows the last period, nobody cooperates in it; then nobody has a reason to in the one before, and so on to the beginning. In experiments people cooperate for a while even so, and defect near the end. A small probability that the other side is a committed reciprocator is enough to sustain it (Kreps and others, 1982).

### Worked example
Each of two firms earns 50 colluding, 80 when undercutting, 30 in Nash. $\delta^*=\frac{80-50}{80-30}=0.6$. If the market survives each year with probability 0.7 and $r=5\,\%$, then $\delta=0.667$: just enough. If survival drops to 0.6, $\delta=0.571$ and cooperation collapses.

@num Collusion pays 60 per period, deviating pays 90 once, and the Nash payoff is 40. Critical discount factor?
= 0.6
c (90-60)/(90-40)
! 30/50.
@num Identical products, 8 firms, punishment profits zero. Critical discount factor for sharing the monopoly profit?
= 0.875
c 1-1/8
! 1 − 1/n.
@num A market survives each year with probability 0.9 and the interest rate is 8 %. Effective discount factor?
= 0.8333 ~0.002
c 0.9/1.08
! 0.9/1.08.
@num Per-period discount factor 0.9, but cheating is detected only after 4 periods. Largest n (identical firms, zero punishment profit) for which sharing the monopoly profit holds?
= 2 ~0.01
c floor(1/(1-0.9**4))
? The cheater keeps M for 4 periods, so the condition becomes 1 − 1/n ≤ δ⁴.
x 10 | that's with immediate detection, 1/(1 − 0.9).
! 0.9⁴ = 0.656 and 1/(1 − 0.656) = 2.9, so at most 2 firms.
@mcq Which change makes tacit collusion HARDER to sustain?
+ customers negotiate secret individual discounts
- prices are published every day | transparency makes detection quick.
- two of five firms merge
- demand becomes more stable
! Hidden discounts delay detection, which lowers the effective discount factor.

## A2.4 Signalling: actions that reveal what you know
@meta needs=1.10,2.7 widget=signalling
### The problem
Workers know their own ability; employers don't. Saying "I'm good" costs nothing, so it carries no information. A signal works only if it is **cheaper for the good type**. This is the *single-crossing* condition, and it is the whole theory.

### Spence's model
High types produce $w_H$, low types $w_L$. Education $e$ teaches nothing here, but costs $e/\theta$, with $\theta_H>\theta_L$. In a **separating equilibrium**, anyone with $e\ge e^*$ is believed to be high.

- Low types must not imitate: $w_H-\frac{e^*}{\theta_L}\le w_L\ \Rightarrow\ e^*\ge\theta_L(w_H-w_L)$
- High types must want to do it: $w_H-\frac{e^*}{\theta_H}\ge w_L\ \Rightarrow\ e^*\le\theta_H(w_H-w_L)$

Any $e^*$ between the two works. The cheapest, $\theta_L(w_H-w_L)$, is the one refinements select.

### Worked example
$w_H=100$, $w_L=60$, $\theta_H=2$, $\theta_L=1$. Then $40\le e^*\le80$. At $e^*=40$ the high type pays 20 and nets 80; the low type nets 60.

Is it worth it to them? Without signals everybody is paid the average. If 30 % are high, that is 72, so high types gain from signalling. If 70 % are high, the average is 88 and **high types themselves would be better off if signalling didn't exist**. They still signal, because in that world not signalling marks them as low. This is a rat race: privately rational, collectively wasteful.

### Signals in the wild
- A long warranty: costly only for whoever makes unreliable products.
- Burning money on advertising: worthwhile only if customers come back.
- A founder keeping their shares when raising capital.
- Accepting pay that depends on results.

### Signal or skill?
Does a degree raise productivity or only reveal it? The two theories predict the same average wages, so you need a design that separates them. Compare people just above and just below a pass mark: their skills are nearly equal and only the certificate differs. That is a regression discontinuity (A4.6).

### Where people go wrong
Calling every expensive thing a signal. If it costs both types the same, it separates nobody: anyone can buy it, so it says nothing.

@num High types earn 90 and low types 50 if identified. Education e costs e/θ with θ = 1 for low types and 2.5 for high types. Smallest e that separates them?
= 40
c 1*(90-50)
? Low types must not gain from imitating.
x 100 | that's the largest e high types would accept.
! 90 − e ≤ 50.
@num High types earn 90 and low types 50 if identified; signalling at e = 40 costs high types e/2.5. High types' net payoff in the separating equilibrium?
= 74
c 90-40/2.5
! 90 − 16.
@num Without signals everyone is paid average productivity (90 for high types, 50 for low). With signals high types net 74. Above what share of high types would they prefer a world without signalling (%)?
= 60 % ~0.1
c 100*(74-50)/(90-50)
? Average wage 50 + 40h compared with 74.
! 50 + 40h > 74 ⇒ h > 0.6.
@num A warranty costs a reliable maker €5 per unit and an unreliable one €30. Buyers pay €20 more for a product believed reliable. Unreliable maker's gain from offering the warranty (€ per unit)?
= -10
c 20-30
! 20 − 30 < 0, so it doesn't imitate; the reliable maker gains 15.
@mcq A certificate costs €2,000 for anyone who pays the fee, with no test. As a signal of ability it is…
+ worthless, because it costs both types the same
- strong, because it is expensive | the cost level doesn't matter; the difference between types does.
- useful if employers can see it
- useful if few people have it
! No single crossing, no information.

## A2.5 Moral hazard and incentive pay
@meta needs=1.10,F12.3,A0.3 widget=contract
### The problem
You hire someone whose effort you can't see; you only see a noisy result. A fixed salary gives no reason to work hard. Pure commission puts all the risk on them, and people charge for bearing risk. The optimal contract balances the two.

### The linear model
Output is $y=e+\text{noise}$ with variance $\sigma^2$. Pay is $w=s+\beta y$. Effort costs $\frac{k}{2}e^2$. The agent dislikes risk: her certainty equivalent subtracts $\frac{r}{2}\beta^2\sigma^2$.

**Step 1: her effort.** Maximise $\beta e-\frac k2e^2$, giving $e=\frac{\beta}{k}$. Only $\beta$ matters; the salary $s$ affects whether she joins, not how hard she works.

**Step 2: the best β.** The salary is set so that she just accepts, so the firm keeps the total surplus:

$$S(\beta)=\frac{\beta}{k}-\frac{\beta^2}{2k}-\frac{r\sigma^2\beta^2}{2}\quad\Rightarrow\quad\boxed{\ \beta^*=\frac{1}{1+r\,k\,\sigma^2}\ }$$

### Reading the formula
- Risk-neutral agent ($r=0$): $\beta=1$. Sell her the business.
- Very noisy measure ($\sigma^2$ large): weak incentives. Paying for luck costs you risk premium and motivates nobody.
- Effort responds little ($k$ large): weak incentives, since there's not much to gain.

### Better information is worth money
If you can remove noise, do it. Comparing a manager with similar firms filters out the common shock. **Informativeness principle** (Holmström): include a measure in pay if and only if it says something extra about effort.

### Several tasks
A teacher paid by test scores teaches the test. If one task is measured and another isn't, strong incentives on the first pull effort *away* from the second. The answer may be **weak incentives on everything**, which explains why so many jobs pay a flat salary. It is the theory behind "when a measure becomes a target, it stops being a good measure".

### Worked example
$k=1$, $r=2$, $\sigma^2=0.5$: $\beta^*=\frac{1}{2}$, $e=0.5$, surplus $=0.5-0.125-0.125=0.25$. With full commission, $\beta=1$: $1-0.5-0.5=0$. Strong incentives would have destroyed the whole surplus. A better measure with $\sigma^2=0.125$ gives $\beta^*=0.8$ and surplus 0.40.

@num Risk aversion r = 1.5, effort cost k = 2, noise variance 0.5. Optimal commission rate β?
= 0.4
c 1/(1+1.5*2*0.5)
! 1/2.5.
@num Pay is s + 0.4y and effort costs e² (that is, k = 2). Effort chosen?
= 0.2
c 0.4/2
? Marginal pay β equals marginal effort cost k·e.
! 0.4/2.
@num With k = 1 and r·σ² = 1, how much total surplus is lost by using β = 0.8 instead of the optimal β?
= 0.09
c (0.5-0.125-0.125)-(0.8-0.32-0.32)
? Surplus = β − β²/2 − rσ²β²/2.
! Optimal β = 0.5 gives 0.25; β = 0.8 gives 0.16.
@num A sales agent's certainty equivalent falls by (r/2)·β²·σ². With r = 0.002, β = 0.3 and σ = €1,000, risk premium the firm must pay (€)?
= 90
c 0.002/2*0.3**2*1000**2
! 0.001 × 0.09 × 1,000,000.
@mcq A hospital starts paying doctors by number of patients seen per hour. The multitask model predicts…
+ more patients per hour and less effort on quality that isn't measured
- better quality, because doctors work harder overall | effort moves towards what is paid.
- no change if doctors are professionals
- less effort on both
! Strong incentives on one task pull effort from the others.

## A2.6 Bargaining: who gets the surplus
@meta needs=2.2,A2.3 widget=bargaining
### Start from the outside option
Two people can create something worth 100 together. If talks fail, one gets 20 and the other 10. What is there to divide is not 100 but the **surplus**, $100-20-10=70$. The outside options are called BATNA in negotiation books and *disagreement point* in theory.

### Nash's solution
Under four reasonable axioms, the outcome maximises $(x_1-d_1)^{\alpha}(x_2-d_2)^{1-\alpha}$, with $\alpha$ the bargaining power of player 1. The solution:

$$x_1=d_1+\alpha\,(T-d_1-d_2)$$

Everybody gets their outside option plus a share of the surplus. With equal power: $20+35=55$ and $10+35=45$. Improving your outside option by 10 raises your result by $10(1-\alpha)$, here 5. That's often cheaper than being a tougher negotiator.

### Where does α come from? Rubinstein
Let them alternate offers forever. A delay costs each one: discount factors $\delta_1,\delta_2$. There is a unique subgame-perfect equilibrium, with agreement immediately, where the first proposer gets

$$x_1=\frac{1-\delta_2}{1-\delta_1\delta_2}$$

Derivation: the responder accepts anything at least as good as waiting to propose herself. Let $x_i$ be what $i$ gets when proposing. Then $1-x_1=\delta_2x_2$ and $1-x_2=\delta_1x_1$. Solve the two equations.

- Equal patience $\delta$: $x_1=\frac{1}{1+\delta}$. With $\delta=0.9$ that is 52.6 %.
- As offers get faster, first-mover advantage vanishes and only relative patience counts.
- **The impatient side loses.** With $\delta_1=0.95$ and $\delta_2=0.85$, the patient proposer gets $\frac{0.15}{0.1925}=77.9\,\%$.

Delay is never observed in this equilibrium, yet the *possibility* of delay determines everything.

### Why real negotiations do break down
In the model everybody knows everything. When each side has private information about its own value, claims can't be trusted and delay becomes a **signal**: a strike shows that a union really can hold out. Myerson and Satterthwaite (1983) proved that with private values on both sides no mechanism can guarantee all efficient trades without outside money.

### The deadline
A one-shot "take it or leave it" offer gives the proposer everything above the other's outside option in theory. In experiments, offers below 20–30 % are often rejected. People pay to punish unfairness, and good proposers anticipate it.

@num Two partners create €120 together; their outside options are €30 and €10. With equal bargaining power, what does the first one receive (€)?
= 70
c 30+0.5*(120-40)
x 60 | that splits the total; split the surplus instead.
! 30 + 40.
@num Bargaining power 0.6, total 200, your outside option 50, the other side's 40. Your payoff?
= 116
c 50+0.6*(200-90)
! 50 + 0.6 × 110.
@num Total 200, equal bargaining power. By how much does your payoff rise if you improve your own outside option by 30?
= 15
c 30*(1-0.5)
! You gain 30 and lose half of the 30 by which the surplus shrinks.
@num Alternating offers, both discount factors 0.8. Share of the first proposer (%)?
= 55.56 % ~0.1
c 100/(1+0.8)
! 1/1.8.
@num Alternating offers; you propose first with discount factor 0.9 and the other side has 0.7. Your share (%)?
= 81.08 % ~0.1
c 100*(1-0.7)/(1-0.9*0.7)
? (1 − δ₂)/(1 − δ₁δ₂).
! 0.3/0.37.
@mcq You're about to negotiate a salary. According to the Nash solution, which preparation raises your result for sure?
+ getting a better competing offer
- learning the company's total profits | it doesn't move your disagreement point.
- promising to work harder afterwards
- speaking first
! The outside option enters your payoff one for one, less your share of the lost surplus.
