# A0 · Maths toolkit | Toolkit

## A0.1 The derivative is the word "marginal"
@meta needs=F1.6,F3.2 widget=tangent
### The idea
Every time economics says *marginal*, it means a derivative. If cost is $C(q)$, the extra cost of a small step $h$ is $C(q+h)-C(q)$. Divide by the step and let it shrink:

$$C'(q)=\lim_{h\to 0}\frac{C(q+h)-C(q)}{h}$$

That is the slope of the tangent line, and it is marginal cost. The discrete "cost of one more unit" is the same thing with $h=1$.

> **Analogy.** The average speed of a trip is total kilometres over total hours. The speedometer shows the derivative: how fast you are going *now*. Decisions about the next minute use the speedometer.

### Derivation from the definition
Take $C(q)=50+4q+q^2$. Then

$$\frac{C(q+h)-C(q)}{h}=\frac{4h+2qh+h^2}{h}=4+2q+h\;\longrightarrow\;4+2q$$

The fixed cost of 50 vanished: **constants have derivative zero**, which is the mathematical reason fixed costs never affect a marginal decision.

### What you use it for: the linear approximation
$$f(x+\Delta)\approx f(x)+f'(x)\,\Delta$$

For small changes, slope times step is nearly exact. The error grows with $\Delta^2$ times the curvature $f''/2$. At $q=10$ above, marginal cost is 24. Two more units cost about $48$; the exact figure is $C(12)-C(10)=242-190=52$. The gap of 4 is $\tfrac12 f''\Delta^2=\tfrac12\cdot2\cdot4$, exactly.

### The three rules that cover most cases
- Power: $(x^n)'=n\,x^{n-1}$, also for negative and fractional $n$, so $(\sqrt{x})'=\frac{1}{2\sqrt{x}}$.
- Constant multiple and sum: differentiate term by term.
- Exponential and log: $(e^{kx})'=k\,e^{kx}$ and $(\ln x)'=1/x$.

### Where people go wrong
Average and marginal are different functions. Here average cost at 10 is $190/10=19$ and marginal cost is 24. Because marginal is above average, one more unit pulls the average **up**.

@num Cost is C(q) = 120 + 6q + 0.5q². Marginal cost at q = 14 (€ per unit)?
= 20
c 6 + 2*0.5*14
? Differentiate term by term; the constant disappears.
x 21.57 | that's average cost, C(14)/14.
x 13 | the derivative of 0.5q² is q, not 0.5q.
! C'(q) = 6 + q = 6 + 14 = 20.
@num Revenue is R(q) = 90q − 1.5q². Using the derivative at q = 20, approximately how much revenue do 2 extra units bring (€)?
= 60
c (90 - 2*1.5*20)*2
? Slope at 20 times a step of 2.
x 54 | that's the exact change; the question asks for the linear approximation.
! R'(20) = 90 − 60 = 30, times 2 = 60. (Exact: 54; the gap is the curvature.)
@num Output is Q(L) = 40√L with L = 64 workers. Marginal product of labour (units per extra worker)?
= 2.5
c 40*0.5*64**(-0.5)
? √L = L^0.5, so its derivative is 0.5·L^(−0.5).
x 5 | that's average product, Q/L.
! Q' = 40 · 1/(2√64) = 40/16 = 2.5.
@mcq At the current output, average cost is €19 and marginal cost is €24. If the firm makes one more unit, average cost…
+ rises, because the new unit costs more than the average
- falls, because fixed cost is spread over more units | spreading is already inside the average; the comparison with marginal cost settles the direction.
- stays the same | only when marginal equals average.
- can't be determined without fixed cost
! A new member above the average raises the average.
@mcq Why do fixed costs not appear in marginal cost?
+ the derivative of a constant is zero
- they are always small
- they are sunk by definition | a fixed cost can be avoidable; what matters here is that it doesn't change with q.
- accountants exclude them
! C(q+h) − C(q) cancels anything that doesn't depend on q.

## A0.2 Logs, growth rates and elasticity
@meta needs=F5.8,A0.1 widget=log-elasticity
### Why economists take logs of everything
The derivative of $\ln x$ is $1/x$, so a small change in the log is a **percentage change**:

$$\Delta\ln x\approx\frac{\Delta x}{x}$$

That turns products into sums and growth rates into differences. If $R=P\cdot Q$, then $\ln R=\ln P+\ln Q$, and revenue growth is approximately price growth plus quantity growth.

### Elasticity is a slope in logs
Elasticity is the percentage change of $Q$ per one percent change of $P$:

$$\varepsilon=\frac{dQ}{dP}\cdot\frac{P}{Q}=\frac{d\ln Q}{d\ln P}$$

The two forms are equal because $d\ln Q=dQ/Q$ and $d\ln P=dP/P$. So if you plot demand on log-log axes, elasticity is simply the slope.

### The constant-elasticity family
Take $Q=A\,P^{-b}$. Then $\ln Q=\ln A-b\ln P$: a straight line in logs with slope $-b$ at **every** price. Compare with linear demand $Q=a-cP$, whose elasticity $-cP/Q$ runs from 0 to $-\infty$ along the line. Which shape you assume decides what price you will call optimal, so it is an assumption worth stating.

### The two rules you need
- **Product:** $(uv)'=u'v+uv'$. Applied to revenue $R=P(Q)\,Q$: $MR=P+Q\,P'(Q)$. The first term is the price of the extra unit; the second is what you lose by lowering the price on all the others.
- **Chain:** $[f(g(x))]'=f'(g(x))\,g'(x)$. If demand depends on price and price depends on cost, multiply the two effects.

### The key identity
Factor $P$ out of marginal revenue:

$$MR=P\left(1+\frac{Q}{P}\frac{dP}{dQ}\right)=P\left(1+\frac1\varepsilon\right)$$

With $\varepsilon=-2$, marginal revenue is half the price. With $\varepsilon=-1$ it is zero: revenue is at its maximum. With $|\varepsilon|<1$ it is negative: selling more *reduces* revenue.

> **Worked example.** Demand $Q=500P^{-1.6}$ and price €25. A 3 % price rise changes quantity by about $-1.6\times3=-4.8\,\%$ and revenue by about $3-4.8=-1.8\,\%$. The exact figures are $1.03^{-1.6}-1=-4.62\,\%$ and $1.03^{-0.6}-1=-1.76\,\%$.

@num A product sells at €30 and its price elasticity is −2.5. Marginal revenue (€)?
= 18
c 30*(1-1/2.5)
? MR = P(1 + 1/ε).
x 12 | that's P/|ε|, the part you subtract.
! 30 × (1 − 0.4) = 18.
@num Demand is Q = 800·P^(−1.4). Price rises exactly 10 %. Exact % change in quantity?
= -12.49 % ~0.05
c 100*(1.1**(-1.4)-1)
? The constant 800 cancels in the ratio.
x -14 | that's the approximation −1.4 × 10; for a 10 % step the exact figure differs.
! 1.1^(−1.4) − 1 = −0.1249.
@num Demand is Q = 120 − 2P. Price elasticity at P = 45?
= -3
c -2*45/(120-2*45)
? ε = (dQ/dP)·P/Q.
x -2 | that's the slope, not the elasticity.
x -0.33 | the ratio is P/Q, not Q/P.
! Q = 30, so ε = −2 × 45/30 = −3.
@num Price grows 4 % a year and quantity sold falls 1.5 % a year. Approximate annual growth of revenue (%)?
= 2.5 % ~0.06
c 4-1.5
! Growth rates of a product add: 4 − 1.5 (exact 2.44 %).
@mcq A log-log regression of quantity on price gives a slope of −0.7. The firm raises its price slightly. Revenue will…
+ rise, because demand is inelastic
- fall, because the slope is negative | the slope is the elasticity; revenue depends on whether it is beyond −1.
- stay the same
- fall by 0.7 %
! Revenue changes by about +1 − 0.7 = +0.3 % per 1 % of price.

## A0.3 Optimisation: first and second order conditions
@meta needs=A0.2,F6.9 widget=price-profit
### The idea
At the top of a smooth hill the ground is flat. So an interior maximum must satisfy the **first-order condition** (FOC) $f'(x^*)=0$. But valleys are flat too, so check the **second-order condition** (SOC): $f''(x^*)<0$ for a maximum.

> **Analogy.** The FOC finds the places where a marble would sit still. The SOC tells you whether it is balanced on a hilltop or resting in a bowl.

### The general profit problem
$$\max_q\;\pi(q)=R(q)-C(q)\quad\Rightarrow\quad R'(q)=C'(q),\qquad R''(q)<C''(q)$$

"Marginal revenue equals marginal cost" is just a FOC, and the SOC says marginal cost must cut marginal revenue **from below**. Fixed cost appears nowhere. It only matters for a separate question: is the best positive output better than producing nothing?

### Worked example, start to finish
Demand $P=100-2q$; cost $C=150+10q+q^2$.

1. Profit: $\pi=(100-2q)q-150-10q-q^2=90q-3q^2-150$.
2. FOC: $90-6q=0\Rightarrow q^*=15$. Then $P^*=70$.
3. SOC: $\pi''=-6<0$ ✓ a maximum.
4. Profit: $90\cdot15-3\cdot225-150=525$.
5. Global check: $q=0$ gives $-150$, so producing is better.

### Corners and kinks
The FOC only finds **interior** smooth optima. With constraints such as $q\ge0$ or $q\le K$, compare the endpoints as well. If capacity were $K=12$, then $\pi'(12)=18>0$: the firm would still like to expand, so the answer is the corner $q=12$.

### How much does a small mistake cost?
Expand profit around the optimum. The first-order term is zero, so

$$\pi(q^*+\Delta)\approx\pi(q^*)+\tfrac12\pi''(q^*)\,\Delta^2$$

Missing by one unit here costs only 3 out of 525. Missing by five costs 75. **Near the optimum, errors are second order.** Precision matters much less than being in the right neighbourhood, which is a good reason to stop polishing and look at the next problem.

@num Demand is P = 80 − q and cost is C = 200 + 8q + 0.5q². Profit-maximising quantity?
= 24
c (80-8)/(2+1)
? Set 80 − 2q equal to 8 + q.
x 36 | that sets price equal to marginal cost; a price setter uses marginal revenue, 80 − 2q.
! MR = 80 − 2q, MC = 8 + q: 72 = 3q, q = 24.
@num Demand is P = 80 − q and cost is C = 200 + 8q + 0.5q². Maximum profit (€)?
= 664
c (80-24)*24-(200+8*24+0.5*24**2)
? The optimal quantity is 24; then profit = P·q − C.
x 864 | subtract the fixed cost of 200.
! P = 56, revenue 1,344, cost 200 + 192 + 288 = 680, profit 664.
@num Profit is π(q) = 90q − 3q² − 150, maximised at q = 15. How much profit is lost by producing 19 instead (€)?
= 48
c (90*15-3*15**2)-(90*19-3*19**2)
? Loss = ½·|π''|·Δ².
! ½ × 6 × 4² = 48.
@num Marginal profit is 90 − 6q, but capacity is only 11 units. Value of one extra unit of capacity (€, at the margin)?
= 24
c 90-6*11
? At the corner the FOC doesn't hold; marginal profit there is what more capacity is worth.
x 0 | marginal profit is zero only at the unconstrained optimum q = 15.
! Marginal profit at 11 is 90 − 66 = 24.
@mcq At a point where marginal revenue equals marginal cost, marginal cost is falling faster than marginal revenue. This point is…
+ a profit minimum
- a profit maximum | the FOC holds, but the SOC fails.
- impossible
- the shutdown point
! π'' = R'' − C'' > 0 there: a valley.

## A0.4 Many variables: partial derivatives and the gradient
@meta needs=A0.3 widget=contours
### The idea
Profit usually depends on several choices at once: two prices, or price and advertising. The **partial derivative** $\partial\pi/\partial x$ changes one variable and freezes the rest. It is the mathematical form of *ceteris paribus*.

At a maximum, no single dial can improve things, so **every** partial must be zero:

$$\frac{\partial\pi}{\partial x}=0,\qquad\frac{\partial\pi}{\partial y}=0$$

This is a system of equations: the best $x$ usually depends on $y$, so you solve them together.

### Contours and the gradient
Picture the function as a landscape and draw its height lines. The **gradient** $(\partial f/\partial x,\ \partial f/\partial y)$ points straight uphill, perpendicular to the contour. Moving along a contour keeps $f$ constant, so $f_x\,dx+f_y\,dy=0$ and

$$\frac{dy}{dx}\Big|_{f\ \text{const}}=-\frac{f_x}{f_y}$$

With utility as $f$, that slope is the marginal rate of substitution. With a production function, it is the technical rate of substitution. One formula, many names.

### Worked example: price and advertising
Units sold are $q=200-4p+10a-a^2/2$ with $p$ the price, $a$ advertising in hundreds of euros, unit cost 10. Profit in euros:

$$\pi=(p-10)\left(200-4p+10a-\tfrac{a^2}{2}\right)-100a$$

- $\partial\pi/\partial p=200-4p+10a-\frac{a^2}{2}-4(p-10)=0$
- $\partial\pi/\partial a=(p-10)(10-a)-100=0$

The second says: advertise until the extra units $(10-a)$ times the margin just pay for the €100. A **higher margin makes advertising worth more**, and advertising in turn supports a higher price. That interaction is a **cross-partial**, $\partial^2\pi/\partial p\,\partial a>0$: the two choices are complements.

### Second-order conditions
For two variables a maximum needs $f_{xx}<0$ and $f_{xx}f_{yy}-f_{xy}^2>0$. The second part rules out a **saddle**: a maximum along each axis that is a valley along the diagonal.

### Where people go wrong
Optimising one dial at a time and stopping. If the choices interact, the best $p$ found at the old $a$ is no longer best at the new $a$. Either solve jointly or iterate until nothing moves.

@num f(x, y) = 60x + 40y − 2x² − y² − 2xy. At the maximum, x equals?
= 10
c (60-40)/2
? Partials: 60 − 4x − 2y = 0 and 40 − 2y − 2x = 0. Subtract one from the other.
x 15 | that ignores the xy interaction: 60/4.
! From the second, 2y = 40 − 2x; then 60 − 4x − 40 + 2x = 0, x = 10, y = 10.
@num Utility is U = x^0.5·y^0.5 at x = 16, y = 4. Marginal rate of substitution, U_x/U_y (units of y per unit of x)?
= 0.25
c (0.5*16**-0.5*4**0.5)/(0.5*16**0.5*4**-0.5)
? The powers cancel: for this utility MRS = y/x.
x 4 | that's x/y, the inverse.
! MRS = y/x = 4/16.
@num Units sold are q = 300 − 5p + 8a, unit cost is €20, price is €40, and each unit of a costs €150. Partial effect on profit of one more unit of a, with price fixed (€)?
= 10
c (40-20)*8-150
? Extra units times margin, minus what a costs.
x 170 | margin is price minus unit cost, not the price.
! 8 × 20 − 150 = 10.
@num For f(x, y) with f_xx = −4, f_yy = −3 and f_xy = 4, compute f_xx·f_yy − f_xy².
= -4
c (-4)*(-3)-4**2
! 12 − 16 = −4: negative, so the critical point is a saddle.
@mcq A firm finds its best price holding advertising fixed, then its best advertising holding that price fixed, then stops. When is this a mistake?
+ when the best price depends on the level of advertising
- always | with no interaction (cross-partial zero) one pass is enough.
- never
- only when costs are linear
! A non-zero cross-partial means changing one dial moves the other's optimum.

## A0.5 Constraints: the Lagrangian and shadow prices
@meta needs=A0.4,F6.10 widget=consumer-choice
### The problem
Real choices come with limits: a budget, a capacity, a number of hours. Maximise $f(x,y)$ subject to $g(x,y)=c$.

### The geometry gives the answer
On the constraint, walk towards higher $f$. You can improve as long as the constraint **crosses** a contour of $f$. You stop where it is **tangent**: there the two gradients are parallel, $\nabla f=\lambda\nabla g$. The Lagrangian packages that:

$$\mathcal{L}=f(x,y)+\lambda\,\bigl[c-g(x,y)\bigr]$$

Set all partials to zero, including the one for $\lambda$, which returns the constraint.

> **Analogy.** You are climbing a hill but must stay on a marked path. The highest point *of the path* is where the path stops going up, which is where it runs along a height line.

### What λ means
$\lambda$ is the **shadow price**: how much the best value of $f$ rises if the limit is relaxed by one unit,

$$\lambda=\frac{d f^*}{dc}$$

This is the most useful number in the whole method. It says what an extra hour, euro or square metre is worth to you, so you know the most you should pay for one.

### Worked example
Spend 120 on $x$ and $y$ at prices 2 and 3 to maximise $U=xy$.

$$\mathcal{L}=xy+\lambda(120-2x-3y)$$

- $y=2\lambda$ and $x=3\lambda$, so $\frac{y}{2}=\frac{x}{3}$: the marginal value **per euro** is equal across goods.
- Substitute: $2\cdot3\lambda+3\cdot2\lambda=120\Rightarrow\lambda=10$, $x=30$, $y=20$, $U=600$.
- Check the shadow price: with 121 to spend, $U^*=121^2/24=610.04$. The gain is 10.04, close to $\lambda=10$.

### Inequality constraints
For $g\le c$, either the limit **binds** ($\lambda>0$) or it doesn't ($\lambda=0$). This is *complementary slackness*. A resource you don't use up has a shadow price of zero, however expensive it was to buy.

### Allocation rule worth remembering
With one scarce resource shared among many uses, equalise the marginal gain **per unit of the resource** across everything you do, and set to zero anything whose first unit earns less than $\lambda$.

@num Maximise U = x·y subject to 4x + 5y = 200. Optimal x?
= 25
c 200/(2*4)
? With equal exponents, half the budget goes to each good.
x 20 | that's y = 100/5.
! y/4 = x/5 ⇒ spend 100 on each good; x = 100/4 = 25.
@num Maximise U = x·y subject to 4x + 5y = 200. Shadow price of the budget, λ?
= 5
c 200/(2*4*5)
? λ = marginal utility of x per euro = y/4 at the optimum.
! x = 25, y = 20, so λ = y/4 = 5.
@num A workshop's best weekly profit is €9,000 with 40 machine hours, and the shadow price of an hour is €35. Approximate best profit with 44 hours (€)?
= 9140
c 9000+35*4
! 9,000 + 35 × 4 = 9,140, for small changes.
@num Two projects share 12 hours. Project A earns 40√h and project B earns 30√h, where h is the hours given to each. Hours for A at the optimum?
= 7.68
c 12*40**2/(40**2+30**2)
? Set 20/√a = 15/√b, so a/b = (40/30)².
x 6.86 | hours split with the squares of 40 and 30, not in proportion to 40 : 30.
! a : b = 16 : 9 and a + b = 12, so a = 7.68.
@mcq A factory's warehouse is only 70 % full. The shadow price of warehouse space is…
+ zero
- the rent per square metre | rent is what it costs, not what more of it would add.
- 70 % of the rent
- negative
! The constraint doesn't bind, so relaxing it changes nothing.

## A0.6 Comparative statics and the envelope theorem
@meta needs=A0.5 widget=envelope
### The question
You have solved for the best choice. Now something outside your control changes: a cost, a tax, a rival's price. How does your **choice** move, and how does your **payoff** move? They have different answers, and the second is far easier.

### How the choice moves: differentiate the FOC
Let $x^*(\theta)$ satisfy $\pi_x(x^*,\theta)=0$. Differentiate with respect to $\theta$:

$$\pi_{xx}\frac{dx^*}{d\theta}+\pi_{x\theta}=0\quad\Rightarrow\quad\frac{dx^*}{d\theta}=-\frac{\pi_{x\theta}}{\pi_{xx}}$$

At a maximum $\pi_{xx}<0$, so **the sign is the sign of $\pi_{x\theta}$**. If a change raises the marginal benefit of $x$, choose more $x$. No functional form needed.

### How the payoff moves: the envelope theorem
Let $V(\theta)=\pi(x^*(\theta),\theta)$. By the chain rule

$$V'(\theta)=\underbrace{\pi_x}_{=\,0}\frac{dx^*}{d\theta}+\pi_\theta=\pi_\theta(x^*,\theta)$$

The re-optimisation term vanishes because you were already at a flat top. **To first order, only the direct effect matters.**

> **Worked example.** Demand $q=100-2p$, unit cost $c=20$. Profit $(p-c)(100-2p)$ gives $p^*=35$, $q^*=30$, profit 450. If cost rises by €1, how much profit is lost? Envelope: $\partial\pi/\partial c=-q^*=-30$. Exact: at $c=21$, $p^*=35.5$, $q^*=29$, profit $14.5\times29=420.5$, a loss of 29.5. Re-optimising saved only 0.50.

### Pass-through
From the same example $p^*=\frac{50+c}{2}$: each euro of cost raises price by **50 cents**. With linear demand a monopolist passes on half. With constant elasticity $\varepsilon$, price is $c\cdot\frac{|\varepsilon|}{|\varepsilon|-1}$, so it passes on **more** than a euro. Pass-through depends on the curvature of demand, not on greed.

### Why it's so useful
- Shadow prices (A0.5) are envelope results.
- The first-price auction bid (A3.1) is derived in two lines with it.
- In practice: to value a small change in conditions, multiply it by the quantity it applies to and stop there.

@num Demand is q = 240 − 3p and unit cost is c. By how many cents does the monopoly price rise when c rises by 1 euro?
= 50
c 100*0.5
? Solve p*: the average of the choke price and the cost.
x 100 | full pass-through happens under perfect competition with flat costs, not here.
! p* = (80 + c)/2, so dp*/dc = 0.5.
@num A monopolist with constant elasticity −3 sets p = c·|ε|/(|ε| − 1). Cost rises by €2. Price rises by (€)?
= 3
c 2*3/2
! The factor is 3/2, so 2 × 1.5 = 3: more than full pass-through.
@num A firm sells 5,000 units at its optimal price. Unit cost rises by €0.20. First-order change in annual profit (€)?
= -1000
c -5000*0.20
? Envelope: only the direct effect, quantity times the cost change.
! −5,000 × 0.20 = −1,000; re-optimising recovers only a second-order amount.
@num Demand is q = 100 − 2p. Cost rises from €20 to €30 and the firm re-optimises. Actual fall in profit (€)?
= 250
c 0.5*(50-20)**2-0.5*(50-30)**2
? Optimal profit is (50 − c)²/2.
x 300 | that's the envelope approximation, 30 units × €10; for a big change it overstates the loss.
! 900/2 − 400/2 = 450 − 200 = 250.
@mcq A subsidy raises the marginal benefit of training workers but nothing else is known about the functions. What can you say about a firm that was already choosing training optimally?
+ it will train more
- nothing without the functional form | the sign follows from the cross-partial alone.
- it will train less
- its training won't change, by the envelope theorem | the envelope theorem is about the payoff, not the choice.
! dx*/dθ has the sign of the cross-partial, which is positive.

## A0.7 Integrals: adding up the margin
@meta needs=A0.1,F5.11 widget=riemann
### The idea
Differentiation takes a total and gives the margin. Integration takes the margin and gives back the total:

$$\int_0^{Q}C'(q)\,dq=C(Q)-C(0)$$

Slice the area under marginal cost into thin strips: each strip is "marginal cost × a little output". Their sum is **variable cost**. The fixed cost $C(0)$ can't be recovered from the margin, which is why it needs separate information.

### The working rules
$$\int x^n\,dx=\frac{x^{n+1}}{n+1}\ (n\neq-1),\qquad\int\frac1x\,dx=\ln x,\qquad\int e^{kx}dx=\frac{e^{kx}}{k}$$

### Use 1: consumer surplus without triangles
Willingness to pay for the $q$-th unit is the height of inverse demand $P(q)$. Surplus is the area between it and the price:

$$CS=\int_0^{Q}\bigl[P(q)-P^*\bigr]dq$$

For linear demand that is the familiar triangle. For anything curved you need the integral. Take $P(q)=60/\sqrt{q}$ and $Q=36$, so $P^*=10$:

$$\int_0^{36}60q^{-1/2}dq-360=\bigl[120\sqrt{q}\bigr]_0^{36}-360=720-360=360$$

### Use 2: expected value of a continuous variable
With density $f$, probabilities are areas and

$$E[X]=\int x\,f(x)\,dx$$

For a uniform on $[a,b]$, $f=\frac{1}{b-a}$ and $E[X]=\frac{a+b}{2}$. For the exponential with rate $r$, $E[X]=1/r$.

### Use 3: present value of a stream
A constant flow $F$ per year discounted continuously at rate $r$ for $T$ years is worth

$$\int_0^{T}Fe^{-rt}dt=\frac{F}{r}\left(1-e^{-rT}\right)$$

Let $T\to\infty$ and you get $F/r$, the perpetuity formula.

> **Analogy.** The derivative is the speedometer; the integral is the odometer. Each can be rebuilt from the other, except for the kilometres that were on the odometer when you started.

@num Marginal cost is 5 + 0.4q. Variable cost of producing 50 units (€)?
= 750
c 5*50+0.2*50**2
? Integrate from 0 to 50.
x 1250 | that's marginal cost at 50 times 50; earlier units were cheaper.
! 5 × 50 + 0.2 × 2,500 = 250 + 500.
@num Inverse demand is P = 80 − 0.5q and the price is €30. Consumer surplus (€)?
= 2500
c 0.5*(80-30)*100
? Quantity is 100 at that price.
! ∫(50 − 0.5q)dq from 0 to 100 = 5,000 − 2,500.
@num Inverse demand is P = 60/√q and 36 units are sold at €10. Consumer surplus (€)?
= 360
c 120*sqrt(36)-10*36
? The integral of 60·q^(−1/2) is 120√q.
x 720 | that's total willingness to pay; subtract the 360 actually paid.
! 720 − 360.
@num A contract pays a continuous €10,000 a year for 8 years, discounted at a continuous 5 %. Present value (€)?
= 65936 ~20
c 10000/0.05*(1-exp(-0.4))
? (F/r)(1 − e^(−rT)).
x 80000 | that's the undiscounted total.
! 200,000 × (1 − e^(−0.4)) = 200,000 × 0.32968.
@mcq You know a firm's marginal cost at every output level. What can't you work out?
+ its fixed cost
- its variable cost at a given output | that's the area under marginal cost.
- the cost of moving from 10 to 20 units
- the output where marginal cost equals the price
! Integration recovers totals up to a constant, and that constant is fixed cost.

## A0.8 Vectors and matrices for data
@meta needs=F16.5,F16.9 widget=scatter-regression
### Why bother
A dataset is already a matrix: one row per observation, one column per variable. Matrix notation lets you write a regression with 2 or 200 variables in the same line.

### Three operations
- **Dot product:** $a\cdot b=\sum a_ib_i$. It is a weighted sum, and it measures alignment. If both vectors have mean zero, $a\cdot b/(n-1)$ is their covariance. If $a\cdot b=0$ they are **orthogonal**: uncorrelated.
- **Matrix × vector:** $X\beta$ takes the dot product of each row with $\beta$. It produces all $n$ predictions at once.
- **Inverse:** $A^{-1}A=I$. It solves $Ax=b$ as $x=A^{-1}b$. For two by two:

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

When the determinant $ad-bc$ is zero, the inverse doesn't exist.

### Least squares in one line
Choose $\beta$ to minimise the sum of squared residuals $(y-X\beta)'(y-X\beta)$. The first-order condition is

$$X'(y-X\hat\beta)=0\quad\Rightarrow\quad\hat\beta=(X'X)^{-1}X'y$$

Read the first equation: **the residuals are orthogonal to every regressor.** Whatever is left over has no linear relation with anything you included. Geometrically, $X\hat\beta$ is the shadow of $y$ on the plane spanned by the columns of $X$.

### Worked example without an intercept
$x=(1,2,3)$, $y=(2,3,7)$. Then $x'x=14$, $x'y=2+6+21=29$, so $\hat\beta=29/14=2.071$. Residuals: $(-0.071,\,-1.143,\,0.786)$. Check: $1(-0.071)+2(-1.143)+3(0.786)=0$ ✓.

### Multicollinearity
If two columns are nearly proportional, $X'X$ is nearly singular: its determinant is close to zero, the inverse explodes, and so do the standard errors. The data can't tell the two variables apart. If they are *exactly* proportional, such as a price in euros and the same price in cents, the regression has no unique solution.

> **Analogy.** Two people always push the car together. You can measure the total push precisely and still have no idea who is stronger.

@num x = (1, 2, 4) and y = (3, 5, 8). Regression through the origin: slope b = x'y / x'x?
= 2.142857 ~0.005
c (1*3+2*5+4*8)/(1+4+16)
? x'y = 3 + 10 + 32.
! 45/21 = 2.143.
@num Determinant of the matrix with rows (4, 6) and (2, 5)?
= 8
c 4*5-6*2
! ad − bc = 20 − 12.
@num Solve 4a + 6b = 26 and 2a + 5b = 17 for b.
= 2
c (4*17-2*26)/8
? Multiply the second equation by 2 and subtract the first.
! (4 × 17 − 2 × 26)/8 = 16/8 = 2, and a = 3.5.
@num Two mean-zero variables over 5 observations have dot product 24. Their sample covariance?
= 6
c 24/(5-1)
x 4.8 | divide by n − 1 for the sample covariance.
! 24/4.
@mcq A regression includes temperature in °C and the same temperature in °F. What happens?
+ with an intercept, X'X can't be inverted, so there is no unique solution
- both coefficients are halved but correct | infinitely many splits fit equally well.
- the standard errors shrink because there is more data
- nothing, the variables are different numbers
! °F = 1.8·°C + 32 is an exact linear combination of the °C column and the intercept.
