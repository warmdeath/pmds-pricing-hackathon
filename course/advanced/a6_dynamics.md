# A6 · Growth and choices over time | Macroeconomics

## A6.1 Why some countries are rich: the Solow model
@meta needs=4.1,A0.1 widget=solow
### Set-up
Output per worker is $y=A\,k^{\alpha}$, with $k$ capital per worker, $A$ productivity and $\alpha\approx\frac13$. A share $s$ of income is invested. Each year depreciation $\delta$, population growth $n$ and productivity growth $g$ dilute capital per effective worker:

$$\Delta k=s\,A\,k^{\alpha}-(\delta+n+g)\,k$$

The first term is concave, with diminishing returns to capital; the second is a straight line. They must cross.

> **Analogy.** A bathtub with the tap open and a hole at the bottom. The fuller it gets, the faster it drains, so the level settles by itself.

### Steady state
$$k^*=\left(\frac{sA}{\delta+n+g}\right)^{\frac{1}{1-\alpha}},\qquad y^*=A^{\frac{1}{1-\alpha}}\left(\frac{s}{\delta+n+g}\right)^{\frac{\alpha}{1-\alpha}}$$

With $\alpha=\frac13$ the exponent on saving is $\frac12$. So a country that saves **four** times as much is only **twice** as rich in the long run.

### Three lessons
1. **Saving doesn't create permanent growth.** It raises the level, with fast growth on the way there, and then stops.
2. **Sustained growth comes only from $A$**: ideas, technology, institutions.
3. **Conditional convergence.** Countries far below their own steady state grow faster. The gap closes at a rate of about $(1-\alpha)(\delta+n+g)$ per year. With 8 % in the parenthesis that is 5.3 %, a half-life of 13 years. It explains Germany and Japan after 1945. It doesn't say that every poor country catches up: each converges to *its own* steady state.

### Growth accounting
Take logs and differentiate:

$$g_Y=g_A+\alpha\,g_K+(1-\alpha)\,g_L$$

Measure $Y$, $K$ and $L$, and what remains is $g_A$, the **Solow residual**: "a measure of our ignorance". Output growth of 3 %, capital 4 %, labour 1 %: $g_A=3-1.33-0.67=1\,\%$. Applied to Italy after the mid-1990s, the residual is close to zero. That is the heart of its stagnation: not too little work or capital, but stalled productivity.

### The golden rule
Is more saving always better? Consumption in the steady state is $y^*-(\delta+n+g)k^*$, maximal when $\alpha A k^{\alpha-1}=\delta+n+g$, which gives $s_{gold}=\alpha$. Beyond that you invest just to maintain capital.

### Where people go wrong
Attributing differences in income mainly to capital. Cross-country gaps of 30 to 1 would require impossible differences in $k$. Most of the difference lies in $A$, which moves the question to why ideas and good practices don't spread. There, institutions, education and competition matter.

@num y = k^(1/3), saving rate 24 %, δ + n + g = 6 %. Steady-state capital per worker?
= 8
c (0.24/0.06)**1.5
? k* = (s/(δ + n + g))^(1/(1 − α)), exponent 3/2.
! 4^1.5.
@num With α = 1/3, country X saves 27 % and country Y 12 %; everything else is equal. Ratio of their steady-state incomes?
= 1.5
c (27/12)**0.5
x 2.25 | that's the ratio of saving rates; the exponent α/(1 − α) is 1/2.
! √2.25.
@num GDP grows 2.5 %, capital 3 %, labour 0.6 %; capital share 1/3. Productivity growth (percentage points)?
= 1.1
c 2.5-3/3-0.6*2/3
! 2.5 − 1 − 0.4.
@num Convergence speed is (1 − α)(δ + n + g) with α = 0.4 and δ + n + g = 0.07. Years to close half the gap?
= 16.5 ~0.2
c log(2)/(0.6*0.07)
! ln 2/0.042.
@mcq In the Solow model a country permanently raises its saving rate. In the long run its growth rate of income per worker…
+ returns to the rate of productivity growth, at a higher level of income
- stays permanently higher | diminishing returns exhaust the push.
- becomes zero even if productivity grows
- falls below the initial rate
! Saving changes the level, not the long-run growth rate.

## A6.2 Consumption over time and the Euler equation
@meta needs=3.5,A0.5 widget=euler
### The question
You earn different amounts at different ages, but you'd rather not live on pasta at 25 and champagne at 50. How much should you consume each year? The same calculation explains saving, interest rates and how families react to a tax cut.

### Two periods
Maximise $u(c_1)+\beta u(c_2)$ subject to the lifetime budget

$$c_1+\frac{c_2}{1+r}=y_1+\frac{y_2}{1+r}$$

One euro less today costs $u'(c_1)$ and gives $(1+r)$ euros tomorrow, each worth $\beta u'(c_2)$ today. At the optimum there's no gain in either direction:

$$u'(c_1)=\beta(1+r)\,u'(c_2)$$

This is the **Euler equation**, the A0.5 rule applied to "consumption now" and "consumption later".

### What it says
If $\beta(1+r)=1$, consumption is **constant**, whatever the path of income. Timing doesn't matter, only the total. With CRRA utility:

$$\frac{c_2}{c_1}=\bigl[\beta(1+r)\bigr]^{1/\gamma}$$

Consumption grows if the reward for waiting exceeds impatience. $1/\gamma$ measures how willing you are to move consumption over time.

### Permanent versus temporary
With constant consumption over $N$ years and $r\approx0$, a one-off windfall of €10,000 with 50 years to live raises spending by about €200 a year. A permanent raise of €10,000 a year raises it by the whole €10,000. So **the same tax cut has very different effects depending on whether people think it will last**. This is Friedman's permanent income hypothesis.

### Why the data disagree a little
In surveys, households spend 20–40 % of a small windfall within months, far more than 2 %. Two reasons:

- **Borrowing limits.** If you can't borrow against tomorrow's income, you're stuck at $c_1=y_1$ and spend each extra euro.
- **Precaution.** With uncertain income and convex $u'$, uncertainty itself raises saving.

This is why transfers to people with little liquid wealth stimulate demand more.

### Link with asset prices
Turn the equation around. For any asset with return $R$:

$$1=E\left[\beta\frac{u'(c_2)}{u'(c_1)}\,R\right]$$

An asset that pays when consumption is low is worth more, and can have a low average return: insurance. One that pays well when times are already good must offer more. The CAPM (A5.2) is a special case of this line.

### For you, now
If you expect to earn much more in ten years, the model says that saving hard at 20 at the expense of everything isn't optimal, and that investing in yourself comes first. The precautionary motive says to keep a buffer anyway, because a borrowing limit hurts exactly when you need the money.

@num Income 20 now and 63 next period, interest rate 5 %, and β(1 + r) = 1, so consumption is equal in both periods. Consumption per period?
= 40.98 ~0.05
c (20+63/1.05)/(1+1/1.05)
? Present value of income divided by (1 + 1/(1 + r)).
! 80/1.95238.
@num Log utility (γ = 1), β = 0.95, r = 8 %. Growth of consumption between periods (%)?
= 2.6 % ~0.02
c 100*(0.95*1.08-1)
! 0.95 × 1.08 − 1.
@num CRRA utility with γ = 4, β(1 + r) = 1.0824. Growth of consumption (%)?
= 2 % ~0.02
c 100*(1.0824**0.25-1)
! 1.0824^(1/4) − 1.
@num With zero interest and constant consumption, someone with 40 years to live wins €60,000. Rise in yearly consumption (€)?
= 1500
c 60000/40
! 60,000/40.
@num Log utility, β = 1, r = 0, income 10 today and 50 tomorrow, and no possibility of borrowing. Consumption today?
= 10
c 10
? The unconstrained plan is 30 in each period.
x 30 | that needs borrowing 20, which isn't allowed.
! The limit binds, so consumption equals income.
@mcq A government gives every family a one-off €500. To raise spending quickly, it should aim it at families that…
+ have little cash and can't borrow
- have the highest incomes | they smooth the windfall over many years.
- have the longest life expectancy
- save the most
! For constrained families, extra income goes straight into spending.
