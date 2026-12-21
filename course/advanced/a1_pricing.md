# A1 · Optimal decisions and pricing | Microeconomics

## A1.1 From utility to demand
@meta needs=1.5,A0.5 widget=consumer-choice
### The problem
Demand curves are not assumptions; they come out of a consumer's constrained optimum. Maximise $U(x,y)$ subject to $p_xx+p_yy=m$. From the Lagrangian,

$$\frac{U_x}{p_x}=\frac{U_y}{p_y}=\lambda$$

The last euro gives the same extra utility wherever it is spent, and $\lambda$ is the **marginal utility of money**.

### Cobb-Douglas: constant budget shares
For $U=x^{a}y^{1-a}$ the solution is $x=\frac{a\,m}{p_x}$. Three strong implications: spending on $x$ is always the share $a$ of income, own-price elasticity is exactly $-1$, and the other price is irrelevant.

### CES: letting substitution vary
Real goods substitute more or less easily. The **constant elasticity of substitution** form has demand ratio

$$\frac{x}{y}=\left(\frac{a}{1-a}\cdot\frac{p_y}{p_x}\right)^{\sigma}$$

$\sigma$ says by how many percent the ratio $x/y$ falls when the price ratio rises 1 %. $\sigma=1$ is Cobb-Douglas, $\sigma\to0$ means fixed proportions (left and right shoes), and $\sigma\to\infty$ means perfect substitutes. When $\sigma>1$, a price rise **lowers** the share of spending on that good; when $\sigma<1$ it raises it.

### Two effects inside one price change
A price rise does two things: it changes relative prices (**substitution effect**, always away from the dearer good) and it makes you poorer (**income effect**). The Slutsky equation in elasticities adds them up:

$$\varepsilon=\varepsilon^{\text{comp}}-s\,\eta$$

with $s$ the budget share and $\eta$ the income elasticity. For salt, $s\approx0$ and the income effect is negligible. For rent, $s$ may be 0.3 and it isn't.

> **Worked example.** Coffee takes 2 % of a budget and housing 30 %. Both have income elasticity 1 and compensated elasticity −0.4. Observed elasticities: coffee $-0.4-0.02=-0.42$; housing $-0.4-0.30=-0.70$. The same willingness to substitute gives very different measured responses.

### Where people go wrong
Reading $U$ as measurable happiness. Only the **ranking** matters: $x^{a}y^{1-a}$ and its logarithm produce identical demand.

@num U = x^0.3·y^0.7, income €600, price of x €9. Units of x demanded?
= 20
c 0.3*600/9
x 46.7 | that's the share of y applied to the price of x.
! 0.3 × 600 / 9 = 20.
@num CES consumer with σ = 2 and equal weights buys x and y at equal prices. The price of x rises 25 %. New ratio x/y?
= 0.64
c (1/1.25)**2
? x/y = (p_y/p_x)^σ.
x 0.8 | that's σ = 1.
! (1/1.25)² = 0.64.
@num CES consumer, σ = 2, equal weights; the price of x is 1.25 and of y is 1. Share of spending that goes to x (%)?
= 44.44 % ~0.1
c 100*(1.25*0.64)/(1.25*0.64+1)
? Spending ratio = price ratio × quantity ratio.
! 1.25 × 0.64 = 0.8 spent on x per 1 on y: 0.8/1.8.
@num Compensated price elasticity −0.5, budget share 25 %, income elasticity 1.2. Observed (uncompensated) elasticity?
= -0.8
c -0.5-0.25*1.2
x -0.2 | the income effect of a price rise on a normal good adds to the fall.
! −0.5 − 0.3.
@mcq With elasticity of substitution 0.4 between energy and other goods, a rise in the price of energy makes the share of spending on energy…
+ rise
- fall | that happens when σ > 1.
- stay constant | that's σ = 1, Cobb-Douglas.
- fall to zero
! Quantities can't adjust much, so spending follows the price.

## A1.2 Cost minimisation and the cost function
@meta needs=1.6,A0.5 widget=isoquant
### The problem
Before choosing output, a firm must produce *any* output as cheaply as possible. Minimise $wL+rK$ subject to $F(L,K)=q$. Tangency gives

$$\frac{F_L}{w}=\frac{F_K}{r}$$

The last euro spent on each input adds the same output. If a machine-hour gives more output per euro than a labour-hour, shift money to machines until it doesn't.

### The multiplier is marginal cost
The shadow price of the output constraint is the cost of producing one more unit: $\lambda=MC(q)$. So marginal cost is not a separate concept. It is the shadow price of output **after** the input mix is chosen optimally.

### Cobb-Douglas in closed form
For $q=L^{\alpha}K^{\beta}$: the cost shares are constant, $\frac{wL}{rK}=\frac{\alpha}{\beta}$, and

$$C(q)\propto q^{1/(\alpha+\beta)}$$

- $\alpha+\beta=1$: constant returns, flat average and marginal cost.
- $\alpha+\beta<1$: decreasing returns, rising marginal cost.
- $\alpha+\beta>1$: increasing returns, falling average cost, a force toward few large firms.

### Worked example
$q=\sqrt{LK}$, $w=9$, $r=4$. Tangency: $\frac{K}{L}=\frac{w}{r}=2.25$. So $q=\sqrt{2.25}\,L=1.5L$. For $q=60$: $L=40$, $K=90$, cost $360+360=720$. Cost per unit is $2\sqrt{wr}=12$ at every scale.

If the wage rises to 16: $K/L=4$, $q=2L$, $L=30$, $K=120$, cost 960. Keeping the **old** mix would have cost $16\cdot40+4\cdot90=1000$. Substitution saved 40.

### Short run versus long run
With $K$ fixed at 90, producing 80 needs $L=6400/90=71.1$ and costs $640+360=1000$. In the long run, with both inputs free, it costs $12\cdot80=960$. **Short-run cost is never below long-run cost**, because having fewer choices can't help.

### Estimating it in practice
A regression of $\ln C$ on $\ln q$ has slope $\frac{1}{\alpha+\beta}$, the inverse of returns to scale. A slope of 0.8 says doubling output raises cost by only $2^{0.8}-1=74\,\%$.

@num q = √(L·K), wage 25, capital cost 4. Cost-minimising K/L?
= 6.25
c 25/4
! For equal exponents K/L = w/r.
@num q = √(L·K), wage 25, capital cost 4. Minimum cost of producing 30 units (€)?
= 600
c 2*sqrt(25*4)*30
? Unit cost is 2√(w·r).
x 300 | don't forget the factor 2: labour and capital each cost √(wr) per unit.
! 2 × √100 × 30 = 600.
@num A machine-hour costs €60 and adds 15 units; a labour-hour costs €24 and adds 8 units. How many more units per extra €120 come from labour than from machines?
= 10
c 120*(8/24)-120*(15/60)
! Labour: 40 units; machines: 30 units.
@num Cost is proportional to q^0.8. Output doubles. By what % does average cost change?
= -12.94 % ~0.1
c 100*(2**0.8/2-1)
? Average cost is proportional to q^(−0.2).
x 74.1 | that's the rise in total cost.
! 2^(−0.2) − 1 = −0.1294.
@mcq A firm finds that the last euro on labour adds 0.5 units and the last euro on capital adds 0.3 units. It should…
+ move spending from capital to labour
- hire more labour and keep capital fixed, whatever its output target | reallocation is a gain at the same cost; scale is a separate decision.
- change nothing, both add output
- move spending from labour to capital
! Same output at lower cost until the two are equal.

## A1.3 The optimal price, three ways
@meta needs=1.8,A0.2,A0.6 widget=markup
### The master formula
Maximise $(p-c)\,q(p)$. The FOC $q+(p-c)q'(p)=0$ rearranges to

$$p-c=\frac{q}{-q'(p)}\qquad\text{or}\qquad\frac{p-c}{p}=\frac{1}{|\varepsilon|}$$

The left form is often handier. The markup equals **how many customers you have, divided by how many you lose per euro**. Everything else is choosing a demand shape.

### Three shapes, three behaviours
| demand | optimal price | pass-through of €1 of cost |
| --- | --- | --- |
| linear $q=a-bp$ | $\frac12\left(\frac ab+c\right)$ | 0.50 |
| exponential $q=Ae^{-bp}$ | $c+\frac1b$ | 1.00 |
| constant elasticity $q=Ap^{-e}$ | $c\cdot\frac{e}{e-1}$ | $\frac{e}{e-1}>1$ |

The same data near today's price can be fitted by any of them, and they agree about small moves. They disagree sharply about large ones. **Extrapolating far from observed prices tests your functional form, not your data.**

### Logit demand
When customers choose among options with random tastes, your share is $s=\frac{e^{v-bp}}{K+e^{v-bp}}$, with $K$ the pull of the alternatives. Then $s'(p)=-b\,s(1-s)$ and

$$p=c+\frac{1}{b(1-s)}$$

With a tiny share the markup is $1/b$, as in the exponential case. As your share grows you have more market power and the markup rises. The equation is implicit because $s$ depends on $p$, so solve it by iteration.

### From an estimate to a decision
Suppose you estimate $|\varepsilon|=2.5$ with a 95 % interval from 1.8 to 3.2, and $c=20$. The constant-elasticity price is €33.33, but the interval runs from €45.00 down to €29.09. The mapping $\frac{e}{e-1}$ is very steep near 1, so **small errors in a low elasticity become large errors in price**.

### Where people go wrong
Using today's average cost, including overheads, as $c$. The formula needs **marginal** cost including opportunity cost. If the unit could be sold elsewhere for €28, then $c$ is 28 even if it cost 20 to make.

@num Unit cost €18, constant price elasticity −4. Profit-maximising price (€)?
= 24
c 18*4/3
! 18 × 4/3.
@num Demand is q = 5,000·e^(−0.08p), unit cost €15. Profit-maximising price (€)?
= 27.5
c 15+1/0.08
? Markup = q/(−q') = 1/b.
! 15 + 12.5.
@num Weekly sales are 240 units and each extra euro of price loses 12 units. Unit cost is €30. What price satisfies the optimal-markup condition at those numbers (€)?
= 50
c 30+240/12
? Markup = quantity divided by units lost per euro.
! 30 + 240/12.
@num In a logit market a firm has price sensitivity b = 0.05 per euro, unit cost €40 and, at its optimal price, a 20 % share. Optimal price (€)?
= 65
c 40+1/(0.05*(1-0.2))
? p = c + 1/(b(1 − s)).
x 60 | that ignores your own share.
! 40 + 1/0.04.
@mcq A unit cost €20 to make last month. A dealer would buy it from you today at €28. For pricing it to your own customers, marginal cost is…
+ €28
- €20 | that's sunk; selling to a customer gives up the dealer's €28.
- €24, the average
- zero, since it's already made
! Marginal cost includes the best alternative use.

## A1.4 Pricing several products at once
@meta needs=A1.3,F5.9,A0.4 widget=cannibal
### Why one at a time fails
A firm sells two related products. Raising the price of $A$ loses some sales of $A$, but part of those customers move to $B$, which you also sell. Optimising each price alone ignores this.

$$\pi=(p_1-c_1)\,q_1(p_1,p_2)+(p_2-c_2)\,q_2(p_1,p_2)$$

$$\frac{\partial\pi}{\partial p_1}=q_1+(p_1-c_1)\frac{\partial q_1}{\partial p_1}+\underbrace{(p_2-c_2)\frac{\partial q_2}{\partial p_1}}_{\text{the new term}}=0$$

- **Substitutes** ($\partial q_2/\partial p_1>0$): the new term is positive, so price **higher** than you would alone.
- **Complements** (negative): price **lower**. Taken far enough, one product may be sold below cost because it brings in sales of the other: razors and blades, printers and ink.

### The diversion ratio
Of the customers $A$ loses when its price rises, what fraction goes to $B$? That is the diversion ratio

$$D_{12}=\frac{\partial q_2/\partial p_1}{-\,\partial q_1/\partial p_1}$$

The first-order condition becomes the single-product one with an **adjusted cost**:

$$\tilde c_1=c_1+D_{12}\,(p_2-c_2)$$

Selling a unit of $A$ has an opportunity cost: the chance $D_{12}$ that this customer would have bought $B$ and left you $B$'s margin.

### Worked example
Demand for each of two products is $q_i=100-4p_i+2p_j$, unit cost 10.

- **Separately:** $100-8p_i+2p_j+40=0$. By symmetry $p=\frac{140}{6}=23.33$.
- **Jointly:** with equal prices each sells $q=100-2p$, so $p=\frac{50+10}{2}=30$.
- Profit per product: $13.33\times53.33=711$ separately against $20\times40=800$ jointly.

The diversion ratio is $2/4=0.5$.

### Why competition authorities care
Two merging rivals start to internalise exactly this term. The product $D_{12}(p_2-c_2)$ is the **upward pricing pressure** test used to screen mergers.

### New products
A new version that sells 1,000 units is not worth 1,000 margins. Subtract the margins lost on your existing product: that is **cannibalisation**, and it is the same term.

@num When A's price rises by €1 it loses 50 customers and 15 of them buy your product B instead. Diversion ratio from A to B?
= 0.3
c 15/50
! 15/50.
@num Product A has unit cost €20. The diversion ratio to your product B is 0.4 and B earns a margin of €25. Adjusted (opportunity) cost of selling A (€)?
= 30
c 20+0.4*25
! 20 + 10.
@num Two products each have demand q = 90 − 3p_own + p_other and unit cost 15. One owner sets both prices jointly. Optimal common price?
= 30
c (45+15)/2
? With equal prices q = 90 − 2p.
x 27 | that's the price when each product is optimised separately.
! Choke price 45: (45 + 15)/2.
@num A new model sells 1,000 units at a margin of €40, but 600 of those buyers would have bought your old model at a margin of €30. Net gain in margin (€)?
= 22000
c 1000*40-600*30
x 40000 | subtract the margins lost on the old model.
! 40,000 − 18,000.
@mcq A platform sells a console and its games, which are complements. Compared with pricing each on its own, the joint optimum…
+ lowers the console's price
- raises both prices | that's the result for substitutes.
- leaves both unchanged
- raises the console's price only
! Each console brings margin on games, so losing console buyers costs more.

## A1.5 Screening: designing versions people choose themselves
@meta needs=1.8,1.10 widget=screening
### The problem
You know there are two kinds of customers, but not who is who. Charging the high type more fails if she can pretend to be the low type. The solution is a **menu** that makes each type prefer the version meant for her.

### The two constraints
Let type $H$ value quality $q$ at $\theta_Hq$, type $L$ at $\theta_Lq$, with $\theta_H>\theta_L$. Offer $(q_L,t_L)$ and $(q_H,t_H)$.

- **Participation (IR):** each type gets at least zero. It binds for the low type: $t_L=\theta_Lq_L$.
- **Incentive compatibility (IC):** no one prefers the other version. It binds for the high type:

$$\theta_Hq_H-t_H=\theta_Hq_L-t_L=(\theta_H-\theta_L)\,q_L$$

The right-hand side is the **information rent**: what you must leave the high type so that she doesn't imitate the low one. It grows with $q_L$. That single fact drives everything.

### The optimal menu
Say quality costs $q^2/2$ and a share $h$ of customers is high. Substituting the constraints and maximising gives

$$q_H=\theta_H\quad\text{(no distortion at the top)}$$

$$q_L=\theta_L-\frac{h}{1-h}(\theta_H-\theta_L)\quad\text{(degraded on purpose)}$$

The basic version is made **worse than efficient** to make imitation unattractive. In 1849 the French engineer Dupuit noticed that third-class rail carriages had no roof, not because roofs were expensive, but to stop second-class passengers from travelling third.

### Worked example
$\theta_H=10$, $\theta_L=6$, $h=0.4$.

- $q_H=10$; $q_L=6-\frac{0.4}{0.6}\cdot4=3.33$.
- $t_L=6\cdot3.33=20$. Rent $=4\cdot3.33=13.33$, so $t_H=100-13.33=86.67$.

If $h$ rises to 0.6, $q_L=6-1.5\cdot4=0$: **drop the basic version** and serve only the high types.

### Reading real menus
Software tiers, airline classes, "student" editions, damaged goods: ask which feature is missing from the cheap version *because the premium buyer needs it*. That is the screening device.

@num High types value quality at 12 per unit and low types at 9. The low version has quality 5. Minimum information rent of the high type (€)?
= 15
c (12-9)*5
! (12 − 9) × 5.
@num High types value quality at 12 per unit, low types at 9; 25 % of customers are high; quality q costs q²/2. Optimal quality of the low version?
= 8
c 9-(0.25/0.75)*(12-9)
? q_L = θ_L − h/(1 − h)·(θ_H − θ_L).
x 9 | that's the efficient quality without screening.
! 9 − (1/3) × 3.
@num The low version has quality 4 and costs €24 (low types value quality at 6 per unit, high types at 10). The high version has quality 10. Highest price you can charge for the high version (€)?
= 84
c 100-(40-24)
? The high type must do at least as well as with the low version.
x 100 | at 100 the high type gets zero and prefers the low version, which gives her 16.
! Low version gives the high type 40 − 24 = 16, so the price is 100 − 16.
@num High types value quality at 10 and low types at 6, with quality cost q²/2. Above what share of high types should the basic version be dropped (%)?
= 60 % ~0.1
c 100*6/10
? Set θ_L = h/(1 − h)·(θ_H − θ_L).
! 6 = 4h/(1 − h) ⇒ h = 0.6.
@mcq A company removes a cheap-to-provide feature from its basic plan. The best economic explanation is…
+ it stops premium buyers from choosing the basic plan
- it saves the cost of the feature | the feature is cheap; the saving isn't the point.
- basic customers dislike the feature
- regulation
! Degrading the low version reduces the information rent of the high types.

## A1.6 Fixed capacity: when to refuse a sale
@meta needs=A0.5,F12.9 widget=littlewood
### The problem
A hotel has 100 rooms for a given night. An early customer offers €80. Later, business travellers may pay €200, but nobody knows how many will come. Accept or wait? An unsold room tonight is worth nothing tomorrow. This is **revenue management**, the core of airline and hotel pricing.

### The marginal argument
Suppose you have protected $y$ rooms for the late, high fare $p_H$. Should you protect one more? It earns $p_H$ only if late demand $D_H$ exceeds $y$. Protect as long as

$$p_H\cdot P(D_H>y)\ \ge\ p_L$$

The optimum, **Littlewood's rule**, is where the two are equal:

$$P(D_H>y^*)=\frac{p_L}{p_H}$$

The left side of the inequality is the **bid price**: the expected value of the marginal room. Any request paying less than the bid price should be refused, even though the room is empty and serving it costs nothing.

> **Analogy.** The last seats in a lifeboat are not free just because they are empty right now.

### It's the newsvendor again
Protecting too few loses $p_H-p_L$ per room; protecting too many loses $p_L$. The critical ratio is $\frac{p_H-p_L}{p_H}$, the quantile of late demand to protect. Same mathematics as stocking newspapers.

### Worked example
$D_H\sim N(40,10^2)$, $p_H=200$, $p_L=80$. Then $P(D_H>y)=0.4$, so $z=0.253$ and $y^*=42.5$. Protect about 43 rooms and sell up to 57 early.

If the early fare were €120: $P(D_H>y)=0.6$, $z=-0.253$, $y^*=37.5$. A better alternative means less protection.

### Dynamic version
With time running down, let $V_t(x)$ be the best expected revenue with $x$ rooms and $t$ days left. The bid price is $V_t(x)-V_t(x-1)$. It **falls as time passes** with rooms still empty, and **rises whenever a room is sold**. That explains why prices jump around: nothing about costs changed, only the opportunity cost of capacity.

### Where people go wrong
Judging a refusal by its result. Refusing €80 and ending with an empty room looks foolish afterwards. If the bid price was €110, it was the right decision, and over many nights it earns more.

@num The late fare is €250, the early fare €100. Probability that late demand exceeds the protected rooms at the optimum?
= 0.4 %
c 100/250
! p_L/p_H.
@num Late demand is normal with mean 60 and SD 15; late fare €300, early fare €48. Optimal number of rooms to protect (z = 0.994 for a 16 % upper tail)?
= 74.9 ~0.2
c 60+15*0.994
? P(D > y) = 48/300 = 0.16.
! 60 + 0.994 × 15.
@num There is a 35 % chance that late demand will need this particular room, at a fare of €180. Bid price of the room (€)?
= 63
c 0.35*180
! 0.35 × 180. An offer of €60 should be refused.
@num With 5 seats left the best expected revenue is €1,240; with 4 seats left it is €1,085. Lowest fare worth accepting for one seat now (€)?
= 155
c 1240-1085
x 248 | that's average revenue per seat; the decision is marginal.
! The seat's opportunity cost: 1,240 − 1,085.
@mcq Two weeks before the date, a hotel is emptier than expected for that point in time. The bid price of a room is…
+ lower than planned, so cheaper bookings should be accepted
- higher, to recover the lost revenue | past revenue doesn't affect what a marginal room is worth now.
- unchanged, because the cost per room is unchanged
- zero
! More rooms left relative to the time left means each is less likely to be needed.
