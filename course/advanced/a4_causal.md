# A4 · Causal inference and data | Statistics

## A4.1 What a regression coefficient really is
@meta needs=F16.9,A0.8 widget=ovb
### Partialling out
In a multiple regression, what does "holding the others constant" mean mechanically? The **Frisch-Waugh-Lovell theorem** answers it. To get the coefficient on $x_1$ in a regression of $y$ on $x_1$ and $x_2$:

1. regress $x_1$ on $x_2$ and keep the residual $\tilde x_1$: the part of $x_1$ that $x_2$ doesn't explain;
2. regress $y$ on $\tilde x_1$. That slope is exactly $\hat\beta_1$.

So $\hat\beta_1$ uses **only the variation in $x_1$ that is unrelated to the controls**. If there's hardly any left, the estimate is imprecise, whatever the sample size.

### Omitted variable bias
The truth is $y=\beta_1x_1+\beta_2x_2+u$, but you leave out $x_2$. The short regression gives

$$\tilde\beta_1\ \to\ \beta_1+\beta_2\,\delta,\qquad\delta=\frac{\operatorname{Cov}(x_1,x_2)}{\operatorname{Var}(x_1)}$$

Bias equals (effect of the omitted variable) × (its slope on the included one). **Learn the sign table**:

| | $x_1,x_2$ positively related | negatively related |
| --- | --- | --- |
| $x_2$ raises $y$ | overestimate | underestimate |
| $x_2$ lowers $y$ | underestimate | overestimate |

You often can't measure $x_2$, but you can argue its signs. "The true effect is at least this large" is a useful conclusion.

> **Worked example.** Wages on education: each year appears to add 9 %. Ability adds 5 % per point, and each year of education comes with 0.4 more points of ability. Bias $=5\times0.4=2$, so the causal effect is about 7 %.

### Bad controls
More controls isn't always better. Never control for something **caused by** the treatment. To measure the effect of a degree on wages, don't control for occupation: getting a better occupation is part of how the degree works. Conditioning on a common *effect* can even create a relationship out of nothing: among actors who got famous, talent and looks appear negatively related, because either one was enough to get in. This is **collider bias**.

### The rule
Control for what happens **before** the treatment and affects both treatment and outcome. Leave out what happens after.

@num Regressing sales on advertising alone gives a slope of 3.2. Advertising is higher in high season: each unit of advertising comes with 0.5 more points of a season index, and each point adds 2.4 sales. Slope corrected for the omitted season?
= 2
c 3.2-2.4*0.5
! 3.2 − 1.2.
@num True model: y = 4x₁ − 6x₂ + u, and x₂ rises by 0.5 for each unit of x₁. What slope does a regression of y on x₁ alone converge to?
= 1
c 4-6*0.5
x 7 | the omitted variable lowers y, so the bias is negative.
! 4 + (−6)(0.5).
@num 96 % of the variance of x₁ is explained by the controls. By what factor is the standard error of its coefficient larger than if it were unrelated to them (other things equal)?
= 5
c 1/sqrt(1-0.96)
? The variance is divided by 1 − R².
x 25 | that's the variance inflation factor; the standard error is its square root.
! √(1/0.04).
@mcq You want the total effect of exercise on heart disease. Which variable should you NOT control for?
+ blood pressure measured after a year of exercise
- age | it affects both exercise and disease and comes first.
- sex
- smoking before the study
! Blood pressure is a channel through which exercise works.
@mcq A study leaves out motivation, which raises both course attendance and grades. The estimated effect of attendance on grades is…
+ too large
- too small | positive times positive gives upward bias.
- unbiased if the sample is large
- unbiased if grades are normal
! β₂ > 0 and δ > 0.

## A4.2 Standard errors you can trust
@meta needs=F15.8,A4.1 widget=cluster
### Why this matters more than the formula for β
A coefficient without a credible standard error is a number, not evidence. The classic formula assumes that errors are **independent** and have the **same variance**. Real data usually violate both, and the estimate looks more precise than it is.

### Unequal variance: robust errors
Spending varies more among rich customers than among poor ones. The slope is still unbiased, but the classic standard error is wrong. The **sandwich** formula fixes it by using each observation's own squared residual:

$$\widehat{\operatorname{Var}}(\hat\beta)=(X'X)^{-1}\Bigl(\sum\hat u_i^2x_ix_i'\Bigr)(X'X)^{-1}$$

In practice: always report robust errors. They cost nothing.

### Correlated observations: clustering
Test a new price in 20 shops and watch 500 customers in each. Do you have 10,000 observations? Customers of the same shop share the manager, the weather and the neighbourhood. With $m$ observations per cluster and within-cluster correlation $\rho$, the variance is multiplied by the **design effect**

$$1+(m-1)\rho$$

With $m=500$ and $\rho=0.02$ this is $10.98$. Your 10,000 customers are worth about **911** independent ones, and standard errors are 3.3 times larger than naive software reports. A naive $t=4$ becomes $1.2$.

> **Analogy.** Asking 500 people in the same room about the temperature isn't 500 measurements of the climate.

### The rule
**Cluster at the level at which the treatment was assigned.** If prices changed by shop, cluster by shop. What counts is then the number of *clusters*; with fewer than about 30, use a small-sample correction such as the wild bootstrap.

### Many tests
Test 20 useless ideas at 5 % and the chance of at least one false discovery is $1-0.95^{20}=64\,\%$. Bonferroni divides the threshold by the number of tests: $0.05/20=0.0025$. A pre-registered plan is better than any correction, because it removes the temptation to keep looking.

### Reading a result
Statistically significant is not the same as large. Report the interval and ask whether both ends would lead to the same decision. If so, you know enough; if not, you need more data, whatever the $p$-value.

@num A test runs in 40 shops with 101 customers each and within-shop correlation 0.05. Design effect?
= 6
c 1+100*0.05
! 1 + (101 − 1) × 0.05.
@num There are 4,040 customers in clusters with a design effect of 6. Effective number of independent observations?
= 673.3 ~1
c 4040/6
! 4,040/6.
@num A naive t-statistic is 3.6 and the design effect is 9. Corrected t-statistic?
= 1.2
c 3.6/sqrt(9)
? Standard errors grow with the square root of the design effect.
x 0.4 | divide by √9, not by 9.
! 3.6/3.
@num You test 12 independent hypotheses at the 5 % level and none is true. Probability of at least one false positive (%)?
= 45.96 % ~0.1
c 100*(1-0.95**12)
! 1 − 0.95¹².
@mcq A law was passed in 8 of 20 regions and you have 100,000 individuals. The most honest description of your sample size for the effect of the law is closest to…
+ 20 regions
- 100,000 individuals | people in a region share the same law and the same shocks.
- 8 regions
- 100,000 divided by 20
! Precision comes from the units at which treatment varies.

## A4.3 Experiments: potential outcomes and power
@meta needs=F17.4,F15.10,A4.2 widget=power
### The fundamental problem
Each person has two potential outcomes, $Y(1)$ with treatment and $Y(0)$ without. The effect is the difference, and you **never see both**. Comparing treated with untreated people gives

$$\underbrace{E[Y|T{=}1]-E[Y|T{=}0]}_{\text{what you see}}=\underbrace{E[Y(1)-Y(0)\,|\,T{=}1]}_{\text{effect on the treated}}+\underbrace{E[Y(0)|T{=}1]-E[Y(0)|T{=}0]}_{\text{selection bias}}$$

People in hospital are sicker than people outside; that doesn't mean hospitals make you sick. **Randomisation makes selection bias zero**, because the coin doesn't know anything about $Y(0)$.

### How many observations?
Two groups of size $n$ each, outcome SD $\sigma$, effect $\Delta$ you want to detect. For 80 % power at a two-sided 5 % level:

$$n=\frac{2(1.96+0.84)^2\sigma^2}{\Delta^2}\approx\frac{16\,\sigma^2}{\Delta^2}$$

**The 16 rule** is worth memorising. Halving the detectable effect takes four times the sample.

For conversion rates $\sigma^2=p(1-p)$. To detect a rise from 4 % to 4.5 %: $n\approx16\times0.0406/0.005^2=26{,}000$ per group. This is why small shops can't A/B test small changes, and why they should test bold ones.

### The curse of low power
With 20 % power, a result only reaches significance when luck exaggerates it. *Conditional on being significant*, the estimate is on average more than double the true effect, and sometimes has the wrong sign. An underpowered study doesn't just miss effects: **it finds exaggerated ones**.

### Cheap ways to gain power
- **Baseline data.** Subtracting a prediction from pre-experiment behaviour multiplies the variance by $1-\rho^2$. With $\rho=0.7$ you need half the sample (this is CUPED).
- Assign individuals, not groups, if they don't influence one another.
- Measure an outcome closer to the action.

### When randomisation isn't enough
Some don't comply with what they're assigned. Compare by **assignment** (intention to treat), never by what they chose: choosing brings selection bias back. If units influence each other, such as buyers competing for the same stock, treated and control contaminate each other and the difference is biased. Randomise whole markets or time periods.

@num Outcome SD 30, effect to detect 4, 80 % power at 5 %. Observations per group with the rule 16σ²/Δ²?
= 900
c 16*900/16
! 16 × 900/16.
@num Baseline conversion is 10 % (variance 0.09). Observations per group to detect a rise of 1 percentage point with the rule 16σ²/Δ²?
= 14400
c 16*0.09/0.01**2
! 16 × 0.09/0.0001.
@num Adjusting for pre-period spending, correlated 0.8 with the outcome, multiplies the needed sample by what factor?
= 0.36
c 1-0.8**2
! 1 − 0.64.
@num In an experiment 60 % of the people offered a course take it; nobody else can. Those offered earn on average €90 more than the others. Effect of the course on those who take it (€)?
= 150
c 90/0.6
? Only 60 % of the offered group was actually treated.
! 90/0.6 (this is an instrumental-variable estimate).
@mcq A small study with low power finds a surprisingly large significant effect. The best reading is that…
+ the true effect is probably smaller than reported
- the effect must be real and large, because it was found despite low power | significance in a small study requires an exaggerated estimate.
- the study proves nothing at all
- power would only matter if it weren't significant
! Selecting on significance inflates estimates.

## A4.4 Instrumental variables: borrowing a coin flip
@meta needs=A4.1,A4.3 widget=iv
### The classic trap
You have prices and quantities for 200 weeks and regress quantity on price. The slope comes out *positive*. Do people buy more when it's dearer? No: in weeks of strong demand both price and quantity rise. Each point is an equilibrium, a crossing of **two** shifting curves. The regression traces neither.

### The idea
Find something that moves the price **for reasons unrelated to demand**: frost that ruins the harvest, a tax change, the cost of an input. That variation shifts supply along a fixed demand curve and draws it for you. Call it $Z$. With $Z$ taking two values (Wald estimator):

$$\hat\beta_{IV}=\frac{E[Q|Z{=}1]-E[Q|Z{=}0]}{E[P|Z{=}1]-E[P|Z{=}0]}=\frac{\text{effect of }Z\text{ on }Q}{\text{effect of }Z\text{ on }P}$$

### Two conditions
1. **Relevance:** $Z$ really moves $P$. You can test this. Rule of thumb: first-stage $F>10$; recent work asks for much more, about 100, for normal confidence intervals.
2. **Exclusion:** $Z$ affects $Q$ **only through** $P$. You can't test this. You have to argue it, and most weak papers fail here.

> **Worked example.** In frost weeks, coffee costs €6.00 instead of €5.00, and 80 bags are sold instead of 100. $\hat\beta=\frac{80-100}{6-5}=-20$ bags per euro. At the averages, elasticity is about $-20\times\frac{5.5}{90}=-1.2$.

### Two-stage least squares
With several instruments and controls: regress $P$ on $Z$, take the prediction $\hat P$, then regress $Q$ on $\hat P$. $\hat P$ contains only the "clean" part of the price. Use software for the second stage: its standard errors must account for the first.

### A weak instrument is worse than none
If $Z$ barely moves $P$, you divide by almost zero. Tiny violations of exclusion get multiplied: with a first-stage effect of 0.05, a direct effect of 0.02 creates a bias of 0.4.

### Whose effect is it?
IV estimates the effect for **compliers**: those whose behaviour the instrument changed. If distance to a university pushes some to enrol, you learn the return for those on the margin, not for people who would have gone anyway. This is the *local average treatment effect* (Imbens and Angrist, Nobel 2021).

@num When a port strike raises the price of a good from €8 to €10, weekly sales fall from 500 to 440. IV estimate of the demand slope (units per euro)?
= -30
c (440-500)/(10-8)
! −60/2.
@num A strike raises price from €8 to €10 and lowers sales from 500 to 440. Price elasticity at the midpoint?
= -0.574 ~0.005
c -30*9/470
? Slope times midpoint price over midpoint quantity.
! −30 × 9/470.
@num An instrument raises schooling by 0.2 years and earnings by 1.8 %. IV estimate of the return to one year of schooling (%)?
= 9 % ~0.05
c 1.8/0.2
! 1.8/0.2.
@num An instrument moves the treatment by 0.1 but also has a small direct effect of 0.03 on the outcome. Bias of the IV estimate?
= 0.3
c 0.03/0.1
! The direct effect is divided by the weak first stage.
@mcq To estimate demand for fish you want an instrument for its price. Which is the most credible?
+ storms at sea in the previous days
- the price of meat | it shifts demand for fish directly.
- the number of customers in the market | that is demand.
- last week's price of fish
! Storms reduce the catch and have little reason to change how much fish people want.

## A4.5 Difference-in-differences
@meta needs=A4.3 widget=did
### The idea
A city raises its minimum wage and you see employment fall by 2 %. Is it the law? Perhaps employment was falling everywhere. Compare with a similar city that changed nothing, and subtract **its** change:

$$\hat\tau=(\bar Y_{T,\text{after}}-\bar Y_{T,\text{before}})-(\bar Y_{C,\text{after}}-\bar Y_{C,\text{before}})$$

The first difference removes everything fixed about the treated city; the second removes everything that changed for both. As a regression, it is the coefficient on the interaction:

$$Y=\alpha+\gamma\,\text{Treated}+\lambda\,\text{Post}+\tau\,(\text{Treated}\times\text{Post})+u$$

### The assumption: parallel trends
Without the treatment, both groups would have moved by the same amount. **Levels may differ; trends may not.** It's about an unobservable, so you support it indirectly: plot several periods before. If the two lines moved together for years and separate exactly at the reform, that's convincing.

> **Worked example.** Card and Krueger (1994): fast-food restaurants in New Jersey, which raised its minimum wage, and in Pennsylvania, which didn't. Employment per restaurant: NJ 20.44 → 21.03; PA 23.33 → 21.17. Difference: $0.59-(-2.16)=+2.75$. Employment did not fall, against the simple competitive model. The debate it started changed the field.

### What breaks it
- **Anticipation:** people react before the date, so the "before" is already contaminated.
- **Something else happened to one group only** at the same time.
- **Ashenfelter's dip:** people join a training programme because they have just had a bad year. They would have recovered anyway, and the programme takes the credit.
- **Logs or levels:** if one group is 10 times bigger, parallel in euros isn't parallel in percent. Choose before looking.
- **Staggered adoption:** with different start dates and effects that grow over time, the usual regression uses already-treated units as controls and can even get the **sign** wrong. Use the newer estimators (Callaway and Sant'Anna; Sun and Abraham).

### Synthetic control
With only one treated unit and no perfect twin, build one: a weighted average of other units that reproduces its history before the event. The gap afterwards is the effect. It was used for German reunification and for California's tobacco law.

@num Treated shops: sales 200 before, 230 after. Control shops: 180 before, 195 after. Difference-in-differences estimate?
= 15
c (230-200)-(195-180)
x 30 | that's the before-after change; part of it happened everywhere.
x 35 | that's the after comparison; the shops were different to begin with.
! 30 − 15.
@num In the regression Y = 50 + 8·Treated + 5·Post − 3·(Treated × Post), average outcome of the treated group after the reform?
= 60
c 50+8+5-3
! Add all four coefficients.
@num Before treatment the treated group was growing by 4 per year and the control group by 1 per year. After one year the simple difference-in-differences estimate is 7. If those trends had continued, what is the effect net of them?
= 4
c 7-(4-1)
! 7 − 3: the trends weren't parallel.
@num Treated unit's sales go from 100 to 130 and the control's from 1,000 to 1,200. Difference-in-differences in growth rates (percentage points)?
= 10
c 30-20
? In levels the answer would be −170, which shows how much the choice matters.
! 30 % − 20 %.
@mcq Which evidence supports parallel trends best?
+ the two groups moved together in the years before the reform
- the two groups had the same level just before the reform | equal levels are neither necessary nor sufficient.
- the estimated effect is significant
- the groups have the same size
! Past co-movement makes the counterfactual believable.

## A4.6 Regression discontinuity
@meta needs=A4.3 widget=rd
### The idea
A scholarship goes to everyone scoring 70 or more. Winners differ from losers in talent, so comparing averages is useless. But a student with 70.1 and one with 69.9 are practically identical, and which side they landed on is nearly luck. **Just around the threshold, the rule is a randomised experiment.**

$$\tau=\lim_{x\downarrow c}E[Y|X{=}x]-\lim_{x\uparrow c}E[Y|X{=}x]$$

Fit a line on each side and measure the **jump** at the cut-off.

### Choosing the window
Wide window: more data, but the lines must fit further away, so **bias**. Narrow window: little bias, much **noise**. Good software chooses the bandwidth to balance the two. Always show that the result survives half and double. Use local straight lines, not high-order polynomials, which oscillate wildly at the edges, precisely where you are measuring.

### The assumption and how to attack it
Nothing else jumps at the cut-off, and nobody can place themselves precisely on one side.

- **Manipulation:** if teachers round 69 up to 70, those just above are special. Draw the histogram of scores: a pile-up just above the line is the fingerprint (McCrary's test).
- **Balance:** age, sex and past grades must *not* jump. If they do, something is wrong.
- **Placebo:** at fake thresholds you should find nothing.

### Fuzzy version
Sometimes the threshold only changes the **probability** of treatment, from 20 % to 70 %. Then it's an instrument: divide the jump in the outcome by the jump in treatment. A jump of 3 in the outcome gives $3/0.5=6$.

### Strength and limit
Internal validity is the best you can get without an experiment. But it's an effect **for people at the margin**. It says nothing about the student who scored 95.

### Where to look for them
Ages of eligibility, income limits, grade cut-offs, 50 % of votes, firm-size thresholds (in Italy, 15 employees for certain dismissal rules), star ratings rounded to half a star. Luca (2016) used Yelp's rounding: an extra displayed star raised restaurant revenue by 5–9 %.

@num Just above the cut-off the fitted outcome is 48.5 and just below it is 44.0. Effect at the threshold?
= 4.5
c 48.5-44
! The jump.
@num Lines fitted near a cut-off of 60: below, Y = 10 + 0.5·X; above, Y = 16 + 0.45·X. Estimated effect at the cut-off?
= 3
c (16+0.45*60)-(10+0.5*60)
? Evaluate both lines at 60, not at zero.
x 6 | that's the gap between intercepts at X = 0.
! 43 − 40.
@num Crossing an income limit raises the probability of receiving a benefit from 10 % to 60 %, and average spending jumps by €45. Effect of the benefit on spending for those affected (€)?
= 90
c 45/0.5
! 45/0.5: a fuzzy discontinuity.
@num There are 340 exam scores in the interval just below the pass mark and 560 just above, where about equal numbers would be expected. Under a fair split, z-score of 560 out of 900 (mean 450, SD 15)?
= 7.33 ~0.05
c (560-450)/15
! 110/15: strong evidence of manipulation.
@mcq Average family income also jumps at the threshold of a scholarship programme. This suggests that…
+ the groups on each side aren't comparable, so the estimate isn't credible
- the scholarship raised family income | income was determined before the scholarship.
- the bandwidth is too narrow
- nothing, since income isn't the outcome
! Characteristics fixed beforehand shouldn't jump.

## A4.7 Prediction is a different job
@meta needs=F16.8,A4.1 widget=overfit
### Two questions, two toolkits
"What will sales be next week?" is **prediction**. "What happens to sales if I raise the price?" is **causation**. A model can be excellent at one and useless for the other. Umbrellas predict rain perfectly well; opening one doesn't cause it.

For causation you care about one unbiased $\hat\beta$. For prediction you care about $\hat y$ on **new** data, and you'll accept biased coefficients if the errors get smaller.

### Bias, variance and the U-shaped curve
Expected squared error on new data splits as

$$E[(y-\hat f)^2]=\underbrace{\text{bias}^2}_{\text{too rigid}}+\underbrace{\text{variance}}_{\text{too flexible}}+\underbrace{\sigma^2}_{\text{irreducible}}$$

A straight line through curved data misses systematically. A tenth-degree polynomial chases the noise. As flexibility grows, training error always falls, while test error falls and then **rises**. The minimum of that U is what you want.

### Never grade a model on its own homework
Split the data: train on one part, measure on the rest. With **k-fold cross-validation**, divide into $k$ blocks, leave each one out in turn and average the errors. With time series, always train on the past and test on the future: shuffling lets the model see tomorrow.

**Leakage** is the most common failure in practice: a variable that wouldn't be known at prediction time sneaks in. If the results look too good to be true, look for it.

### Shrinkage
Least squares with many variables has enormous variance. Penalise size:

$$\min_\beta\ \sum(y_i-x_i'\beta)^2+\lambda\sum|\beta_j|\quad\text{(lasso)},\qquad\cdots+\lambda\sum\beta_j^2\quad\text{(ridge)}$$

Lasso sets many coefficients to exactly zero; ridge shrinks them all. In the simplest case (standardised, uncorrelated variables) ridge gives $\frac{\hat\beta}{1+\lambda}$. Choose $\lambda$ by cross-validation. Don't read the surviving lasso variables as "the causes": among correlated variables it keeps one almost at random.

### Using both
Decisions often need prediction **and** causation. Predicting *who will leave* tells you nothing about *whom a discount would convince*. Those most likely to leave may leave anyway. You need the **effect** by type of customer, which means an experiment plus a predictive model on top.

@num A model has bias 3, variance 7 and irreducible noise variance 12. Expected squared error on new data?
= 28
c 3**2+7+12
x 22 | bias enters squared.
! 9 + 7 + 12.
@num With standardised, uncorrelated predictors, least squares gives a coefficient of 2.4. Ridge estimate with λ = 0.5?
= 1.6
c 2.4/1.5
! 2.4/(1 + 0.5).
@num Cross-validation errors for polynomial degrees 1 to 5 are 14.2, 9.8, 9.1, 9.6 and 12.3. Which degree would you choose?
= 3 ~0.01
c 3
! The minimum of the validation error, 9.1.
@num The true coefficient is 1.0. Estimator A is unbiased with SD 0.8; estimator B has expected value 0.7 and SD 0.3. Mean squared error of B?
= 0.18
c 0.3**2+0.3**2
? Bias squared plus variance.
! 0.09 + 0.09; A's is 0.64, so the biased one is better.
@mcq A model predicts very accurately which customers will cancel. The company sends all of them a discount, with little effect. The most likely reason is that…
+ the model predicts who leaves, not who can be persuaded to stay
- the model is overfitted | it predicts well; the question was causal.
- the sample was too small
- discounts never work
! Targeting needs the treatment effect, not the risk.
