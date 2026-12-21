# A5 · Risk, value and options | Accounting & finance

## A5.1 Expected utility and the price of risk
@meta needs=2.7,A0.1 widget=risk-utility
### Why expected value isn't enough
Nobody would swap a safe million for a coin flip between zero and two million. An extra euro is worth less when you have many, so utility $u(w)$ is **concave**, and people maximise $E[u(w)]$.

By Jensen's inequality, $E[u(W)]\le u(E[W])$ for concave $u$. The gap in euros is the **risk premium**: with certainty equivalent $CE=u^{-1}(E[u(W)])$,

$$\text{premium}=E[W]-CE$$

### How risk-averse? Arrow-Pratt
Expand $u$ around the mean. For a small risk with variance $\sigma^2$:

$$\text{premium}\approx\tfrac12\,A(w)\,\sigma^2,\qquad A(w)=-\frac{u''(w)}{u'(w)}$$

The premium grows with the **variance**, so doubling a bet quadruples its cost. And small bets are almost free: a risk-averse person should accept any small favourable gamble.

*Relative* risk aversion, $R=w\,A(w)$, is measured per percentage of wealth. The standard family is CRRA, $u=\frac{w^{1-\gamma}}{1-\gamma}$, with $\gamma=1$ giving $\ln w$. Estimates usually fall between 1 and 4. The premium as a fraction of wealth is about $\frac\gamma2$ times the variance of the percentage return.

### Worked example
Log utility, wealth 100, even bet of ±50. $CE=\sqrt{150\cdot50}=86.6$, so the premium is 13.4. The approximation gives $\frac12\cdot\frac{1}{100}\cdot2500=12.5$.

### Insurance
A loss $L$ with probability $p$. At the **fair** premium $pL$, a risk-averse person insures fully. With a loading, insure only partly, or take a deductible. The practical rule: insure what would ruin you (house, liability, disability); don't insure what merely annoys you (phone, small appliances), because there the loading exceeds the risk premium, which is almost zero.

### Bet sizing: Kelly
Bet a fraction $f$ of your wealth again and again, winning $b$ per euro with probability $p$. Maximising long-run growth, $E[\ln W]$, gives

$$f^*=p-\frac{1-p}{b}$$

With $p=0.55$ at even odds, bet **10 %** of your wealth. Betting 20 % gives no growth at all, although every bet is favourable. More than double Kelly and you go broke almost surely. **A good bet at the wrong size is a bad bet.**

### Where the model fails
People weigh losses about twice as heavily as gains, judge from a reference point, and overweight small probabilities (Kahneman and Tversky). That explains buying lottery tickets *and* insurance in the same week.

@num Log utility, wealth 100. Certainty equivalent of ending with 160 or 40 with equal probability?
= 80
c sqrt(160*40)
? With log utility the certainty equivalent is the geometric mean.
x 100 | that's the expected value.
! √6,400.
@num Relative risk aversion 3, portfolio return SD 20 %. Approximate risk premium as a % of wealth per year?
= 6 % ~0.05
c 100*0.5*3*0.2**2
! ½ × 3 × 0.04.
@num You win €2 per euro bet with probability 0.4, and otherwise lose the euro. Kelly fraction of wealth (%)?
= 10 % ~0.05
c 100*(0.4-0.6/2)
! 0.4 − 0.6/2.
@num A phone worth €800 has a 5 % yearly chance of being lost. Insurance costs €70. How much above the fair premium is it (€)?
= 30
c 70-0.05*800
! 70 − 40.
@num A risky project has a risk premium of €200 for you. If all its possible gains and losses doubled, the premium would be about (€)?
= 800
c 200*4
x 400 | variance grows with the square of the scale.
! Four times the variance.
@mcq You're offered a favourable bet that you can repeat many times. You bet three times the Kelly fraction each time. In the long run…
+ you almost surely lose nearly everything
- you grow faster but with more volatility | beyond Kelly, growth falls, and beyond twice Kelly it is negative.
- you grow at the same speed
- your expected log wealth is maximal
! Volatility drag exceeds the advantage.

## A5.2 Portfolios and the CAPM, derived
@meta needs=3.6,F13.7,A0.5 widget=tangency
### Step 1: how much risk?
Mix a safe asset ($r_f$) with a risky one (mean $\mu$, SD $\sigma$). With weight $w$ in the risky one, return is $r_f+w(\mu-r_f)$ and variance $w^2\sigma^2$. Maximise return minus $\frac\gamma2$ variance:

$$w^*=\frac{\mu-r_f}{\gamma\,\sigma^2}$$

With $\mu-r_f=5\,\%$, $\sigma=18\,\%$, $\gamma=3$: $w^*=51\,\%$. All mixes lie on a line in the (SD, return) plane with slope $\frac{\mu-r_f}{\sigma}$, the **Sharpe ratio**.

### Step 2: which risky assets?
Choose the combination with the steepest line: the **tangency portfolio**. It doesn't depend on $\gamma$. This is *two-fund separation*: cautious and bold people hold the **same** risky basket in different doses.

At the tangency, each asset must give the same reward per unit of risk *it contributes*. The marginal contribution of asset $i$ to portfolio risk is its **covariance** with the portfolio, not its own variance. So

$$\frac{\mu_i-r_f}{\operatorname{Cov}(r_i,r_T)}=\text{same for all }i$$

### Step 3: equilibrium
If everybody holds the tangency portfolio, it must be the whole market. Apply the condition to $i$ and to the market itself:

$$\mu_i-r_f=\beta_i(\mu_M-r_f),\qquad\beta_i=\frac{\operatorname{Cov}(r_i,r_M)}{\operatorname{Var}(r_M)}$$

That's the CAPM. **Only risk you can't diversify away is paid.** A gold-mining share that swings wildly but independently of the market has $\beta\approx0$ and earns about $r_f$.

### Diversification has a floor
With $n$ equal shares, each with variance $\sigma^2$ and pairwise correlation $\rho$:

$$\sigma_p^2=\frac{\sigma^2}{n}+\left(1-\frac1n\right)\rho\sigma^2\ \to\ \rho\sigma^2$$

With $\sigma=40\,\%$ and $\rho=0.25$, SD falls from 40 % with one share to $\sqrt{0.016+0.036}=22.8\,\%$ with ten, and to 20 % in the limit. Most of the benefit comes from the first 20 or so.

### Does it work?
As a benchmark, yes: it gives discount rates and separates skill (**alpha**) from exposure (beta). As a description of returns, only partly: small firms, cheap firms (value) and recent winners (momentum) have earned more than their beta predicts. Multi-factor models (Fama and French) add those exposures.

### In practice
The input you know least, $\mu$, matters most. Small errors in expected returns produce extreme "optimal" weights. Equal weights or a cheap global index fund often beat sophisticated optimisation out of sample.

@num Expected excess return 6 %, SD 20 %, risk aversion γ = 5. Optimal share in the risky asset (%)?
= 30 % ~0.1
c 100*0.06/(5*0.2**2)
! 0.06/0.2.
@num A share has SD 45 % and correlation 0.4 with the market, whose SD is 18 %. Beta?
= 1
c 0.4*0.45/0.18
? β = ρ·σᵢ/σ_M.
x 2.5 | that ignores the correlation.
! 0.4 × 2.5.
@num Equal-weighted portfolio of 25 shares, each with SD 30 % and pairwise correlation 0.2. Portfolio SD (%)?
= 14.45 % ~0.1
c 100*sqrt(0.09/25+(24/25)*0.2*0.09)
! √(0.0036 + 0.01728).
@num Risk-free rate 2 %, market premium 5 %. A fund with beta 1.2 returned 9 %. Alpha (percentage points)?
= 1
c 9-(2+1.2*5)
! 9 − 8.
@mcq Two investors agree on all the data but one is far more risk-averse. According to the theory, she should hold…
+ the same risky portfolio, but less of it
- safer shares within the risky part | adjust the dose, not the composition.
- only bonds
- fewer different shares
! Two-fund separation.

## A5.3 What is a business worth? DCF done properly
@meta needs=3.5,F13.10,A0.7 widget=dcf
### The principle
A business is worth the cash it will generate for its owners, discounted at a rate that reflects its risk. Everything else is a shortcut.

### Step 1: free cash flow
$$FCF=EBIT(1-t)+\text{depreciation}-\text{investment}-\Delta\text{working capital}$$

It starts from **operating** profit, before interest: financing enters through the discount rate, and counting it in both places is the classic mistake.

### Step 2: growth isn't free
To grow at rate $g$, a firm earning $ROIC$ on new capital must reinvest the fraction $g/ROIC$ of its after-tax profit. So

$$V_0=\frac{NOPAT_1\left(1-\frac{g}{ROIC}\right)}{WACC-g}$$

If $ROIC=WACC$, growth cancels out: $V=\frac{NOPAT_1}{WACC}$ **whatever $g$ is**. Growth creates value only when the return on new investment exceeds the cost of capital. Below it, growth *destroys* value. This is the most useful formula in corporate finance.

### Step 3: explicit years plus terminal value
Forecast 5–10 years, then assume steady growth:

$$V_0=\sum_{t=1}^{T}\frac{FCF_t}{(1+WACC)^t}+\frac{1}{(1+WACC)^T}\cdot\frac{FCF_{T+1}}{WACC-g}$$

The terminal value is often 60–80 % of the total, so test it. $g$ can't exceed long-run growth of the economy, or the firm eventually becomes larger than the economy.

> **Worked example.** FCF of 10, 12 and 14 for three years, then growing 2 %; WACC 9 %. Explicit part: $9.17+10.10+10.81=30.08$. Terminal value at year 3: $\frac{14.28}{0.07}=204$, worth $157.5$ today. Total 187.6, of which 84 % is terminal. With WACC at 8 % the total becomes 219.6: **one point changes the value by 17 %**.

### Step 4: from the business to a share
Subtract net debt, add non-operating assets, divide by the number of shares, *including* options likely to be exercised.

### Sanity checks
- Multiples: does the implied price-to-earnings make sense next to similar firms?
- Reverse DCF: which growth would justify *today's price*? Judging whether that is plausible is easier than forecasting from scratch.

### Where people go wrong
Forecasting a "hockey stick" while keeping investment low; nominal cash flows with real rates; adding an arbitrary "risk premium" to the rate for something that belongs in the cash-flow scenarios.

@num EBIT €50m, tax 24 %, depreciation €8m, investment €15m, working capital rises by €4m. Free cash flow (€m)?
= 27
c 50*0.76+8-15-4
! 38 + 8 − 15 − 4.
@num Next year's after-tax operating profit is €20m, growth 4 %, return on new capital 16 %, WACC 9 %. Value of the business (€m)?
= 300
c 20*(1-0.04/0.16)/(0.09-0.04)
? First find the share of profit that must be reinvested, g/ROIC.
x 400 | that treats growth as free; a quarter of the profit must be reinvested.
! 20 × 0.75/0.05.
@num After-tax operating profit next year €20m, return on new capital 9 %, WACC 9 %. Value with 5 % growth minus value with zero growth (€m)?
= 0 ~0.01
c 20*(1-0.05/0.09)/(0.09-0.05)-20/0.09
! When ROIC = WACC growth adds nothing.
@num The free cash flow in year 6 will be €12m, growing 2 % forever; WACC 8 %. Present value today of the terminal value measured at the end of year 5 (€m)?
= 136.1 ~0.3
c 12/0.06/1.08**5
? The perpetuity formula gives the value one year before the first cash flow.
x 126 | year-6 cash flow gives a value at year 5, so discount 5 years, not 6.
! 200/1.4693.
@num A business is worth €450m, has debt of €130m, cash of €30m and 14 million shares. Value per share (€)?
= 25
c (450-130+30)/14
! 350/14.
@mcq A retailer earning 6 % on new shops, with a cost of capital of 9 %, announces rapid expansion. Its value per share should…
+ fall
- rise, because profits will grow | profits grow, but by less than the capital used is worth.
- stay the same
- rise only if financed with debt
! Growth at ROIC < WACC destroys value.

## A5.4 Options: pricing by replication
@meta needs=3.7,A5.1 widget=option
### What it is
A **call** gives the right, not the obligation, to buy at the strike $K$: it pays $\max(S-K,0)$. A **put** gives the right to sell: $\max(K-S,0)$. The buyer's loss is limited to the price paid, so uncertainty is an ally: what goes wrong can't cost more, what goes right has no limit.

### One step, no probabilities
A share is worth 100 and next period will be 120 or 90. Interest is 5 %. What is a call with $K=105$ worth? It pays 15 or 0.

Build it yourself: buy $\Delta$ shares and borrow.

$$\Delta=\frac{15-0}{120-90}=0.5$$

Half a share pays 60 or 45; the option pays 15 or 0. In both cases the difference is 45, a certain debt, which today is $45/1.05=42.86$. So the option costs $50-42.86=7.14$. **Any other price would be free money.**

Note what we never asked: the probability of going up. Two people who disagree completely about the future agree on the option's price, given the share price.

### Risk-neutral shortcut
The same number comes from inventing the probability that makes the share earn the safe rate:

$$q=\frac{(1+r)-d}{u-d}=\frac{1.05-0.9}{1.2-0.9}=0.5,\qquad C=\frac{q\cdot15+(1-q)\cdot0}{1.05}=7.14$$

$q$ isn't anyone's belief. It's a price, written as a probability.

### Black-Scholes
Let the steps become infinitely small:

$$C=S\,\Phi(d_1)-Ke^{-rT}\Phi(d_2),\qquad d_{1}=\frac{\ln(S/K)+(r+\sigma^2/2)T}{\sigma\sqrt T},\quad d_2=d_1-\sigma\sqrt T$$

A useful approximation at the money: $C\approx0.4\,S\,\sigma\sqrt T$. With $S=100$, $\sigma=20\,\%$, one year and $r=0$: about 8 (exact 7.97).

Everything is observable except $\sigma$, so traders use the formula backwards: from price to **implied volatility**. An option's price *is* a statement about uncertainty.

### Put-call parity
A call plus cash $Ke^{-rT}$ and a put plus a share pay the same at expiry, so

$$C+Ke^{-rT}=P+S$$

It holds whatever the model. If it's violated by more than transaction costs, somebody corrects it within seconds.

### Options that aren't called options
Shares of an indebted firm are a call on its assets with strike equal to the debt: that's why shareholders of a firm close to bankruptcy like risky projects. A deposit guarantee, a money-back guarantee and a flexible ticket are puts.

@num A share at €50 will be €60 or €45; interest is zero. Price of a call with strike €54 (€)?
= 2
c ((50-45)/(60-45))*6
? Risk-neutral probability q = (50 − 45)/(60 − 45).
! q = 1/3 and 6/3 = 2.
@num A share at €50 will be €60 or €45. Shares needed to replicate a call with strike €54?
= 0.4
c 6/15
! (6 − 0)/(60 − 45).
@num S = 80, K = 80, one year, interest zero, call price 6.40. Price of the put with the same strike?
= 6.4
c 6.4+80-80
! Parity: P = C + K − S.
@num Approximate at-the-money call price: S = €150, volatility 30 %, 3 months, using 0.4·S·σ·√T (€)?
= 9
c 0.4*150*0.3*sqrt(0.25)
? √T with T in years: √0.25.
! 0.4 × 150 × 0.3 × 0.5.
@num S = 100, K = 95, present value of K is 93, call price 11. No-arbitrage price of the put?
= 4
c 11+93-100
! C + PV(K) − S.
@mcq Good news raises the probability that a share will go up, and the share price has already adjusted. In the binomial model, the option's price…
+ changes only through the share price
- rises further because the good outcome is now more likely | the probability is already contained in the share price.
- can't be determined
- falls
! Replication uses the current share price, not the probabilities.

## A5.5 Waiting has value: real options and optimal stopping
@meta needs=A5.4,2.7 widget=stopping
### NPV leaves something out
"Invest if NPV > 0" assumes now or never. If you can wait and learn, investing today also **kills the option to wait**. The correct rule: invest when NPV exceeds the value of that option.

> **Worked example.** A plant costs 100. Next year you'll learn whether it's worth 150 or 70, equally likely; discounting at 10 %.
>
> - Invest today, before knowing: $\frac{110}{1.1}-100=0$.
> - Wait: build only in the good case. $\frac{0.5\times(150-100)}{1.1}=22.7$.
>
> Waiting is worth 22.7, although the project looks neutral. It's the value of not investing in the bad case.

The value of waiting grows with **uncertainty** and with **irreversibility**, and falls with what you lose by waiting: profits, or a rival who gets in first. This explains why firms demand returns well above the cost of capital, and why uncertainty freezes investment.

### Backward induction with a deadline
You're selling a house. Each month brings one offer, uniform between 100 and 200 (thousand); refused offers disappear, and there are $n$ months left. Let $V_n$ be the value with $n$ offers to come. The last one must be accepted: $V_1=150$. Before that, accept if the offer beats $V_{n-1}$:

$$V_n=E\bigl[\max(X,V_{n-1})\bigr]$$

For a uniform on $[0,1]$: $V_n=\frac{1+V_{n-1}^2}{2}$, so 0.5, 0.625, 0.695, 0.742, 0.775. In thousands: 150, 162.5, 169.5, 174.2, 177.5.

**The reservation price falls as the deadline approaches.** Refusing 165 with four months to go is right; refusing it with one is a mistake. Nothing about the house changed.

### Search without a deadline
Each new search costs $c$ and offers come from $F$. Keep searching until you get at least $R$, where

$$\int_R^{\infty}(x-R)\,dF(x)=c$$

expected improvement equals cost. For a uniform on $[0,1]$: $\frac{(1-R)^2}{2}=c$. If $c=0.02$, $R=0.8$. Past offers are irrelevant.

### The secretary problem
You see $n$ candidates one at a time, can only rank them, and must decide on the spot. To maximise the chance of getting *the best*: look at the first $n/e\approx37\,\%$ without choosing, then take the first who beats them all. It succeeds 37 % of the time, even with a million candidates.

### The common thread
Compare the best thing you can do **now** with the value of **continuing optimally**. Dynamic programming is just that sentence, applied from the end backwards.

@num Investing costs 200. Next year the project will be worth 300 or 140 with equal probability; discount rate 10 %. Value of waiting and investing only if it's good?
= 45.45 ~0.1
c 0.5*100/1.1
! 0.5 × 100/1.1.
@num Investing 200 today gives a project worth 300 or 140 next year with equal probability; discount rate 10 %. NPV of investing today?
= 0
c 220/1.1-200
! 220/1.1 − 200.
@num Offers are uniform on [0, 100], one per week, refused offers are lost, and two weeks remain including this one. Lowest offer worth accepting this week?
= 50
c 50
? What do you expect from the last offer?
! The value of continuing is the average of the last offer.
@num Offers are uniform on [0, 100], one per week, refused offers are lost, with three offers still to come. Expected value under the best policy?
= 69.53 ~0.1
c 100*(1+((1+0.5**2)/2)**2)/2
? V₁ = 0.5, V₂ = (1 + 0.25)/2, V₃ = (1 + V₂²)/2.
! V₂ = 0.625 and V₃ = (1 + 0.390625)/2.
@num Prices are uniform on [0, 1] in quality terms and each new search costs 0.045. Reservation value R, with (1 − R)²/2 equal to the search cost?
= 0.7
c 1-sqrt(2*0.045)
! 1 − √0.09.
@mcq Uncertainty about future demand rises but its average stays the same. For an irreversible investment that can be postponed, the firm should…
+ wait more often
- invest sooner, since the average is unchanged | the option to wait becomes more valuable with volatility.
- invest exactly as before
- never invest
! More to learn makes keeping the option open worth more.
