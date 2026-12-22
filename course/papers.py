"""Six original mock papers in the style of first-year university exams.

These are NOT past papers of any university. Each is worth 30 points in 90
minutes and exists in VERSIONS sets of numbers, so a retake isn't a memory test.
Every numeric answer is computed here, never typed in. Written parts are marked
by the learner against a scheme: one point per mark.
"""

from __future__ import annotations

import math
import statistics as st
from dataclasses import dataclass, field

MINUTES, TOTAL, PASS, VERSIONS = 90, 30, 18, 4


@dataclass
class Part:
    text: str
    points: int
    sol: str
    answer: float | None = None        # None = written answer
    rel: float = 0.01
    abs: float = 0.0
    pct: bool = False                  # 0.25 and 25 both accepted
    marks: list[str] = field(default_factory=list)


@dataclass
class Problem:
    title: str
    text: str
    parts: list[Part]


def n(x: float, d: int = 4) -> str:
    s = f"{x:,.{d}f}"
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return "0" if s == "-0" else s.replace("-", "−")


def par(x: float) -> str:
    return f"({n(x)})" if x < 0 else n(x)


def num(text, points, answer, sol, **kw) -> Part:
    return Part(text, points, sol, float(answer), **kw)


def opn(text, marks, model) -> Part:
    return Part(text, len(marks), model, marks=marks)


def Phi(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


# --------------------------------------------------------------- Microeconomics
def micro1(v: int) -> list[Problem]:
    a, b, c, d, t = [(120, 2, 30, 3, 10), (200, 4, 40, 2, 6), (300, 5, 20, 3, 8), (180, 1, 60, 5, 12)][v]
    P = (a + c) / (b + d)
    Q = a - b * P
    Pb = (a + c + d * t) / (b + d)
    Qt = a - b * Pb
    bs, ss = (Pb - P) / t, (P - (Pb - t)) / t
    more = "buyers" if bs > ss else "sellers"
    p1 = Problem("A tax on a competitive market",
        f"Demand is Qd = {a} − {b}P and supply is Qs = −{c} + {d}P (P in €, Q in thousand units). "
        f"The government then charges sellers a tax of €{t} per unit.",
        [num("Find the equilibrium price before the tax.", 1, P, f"{a} − {b}P = −{c} + {d}P, so {b + d}P = {a + c} and P = {n(P)}."),
         num("Find the equilibrium quantity before the tax.", 1, Q, f"Q = {a} − {b} × {n(P)} = {n(Q)}."),
         num("Find the price buyers pay after the tax.", 2, Pb, f"Sellers keep P − {t}, so {a} − {b}P = −{c} + {d}(P − {t}). Then {b + d}P = {a + c + d * t} and P = {n(Pb)}."),
         num("Find the tax revenue (in thousand €).", 1, t * Qt, f"Quantity is {a} − {b} × {n(Pb)} = {n(Qt)}. Revenue = {t} × {n(Qt)} = {n(t * Qt)}."),
         num("Find the deadweight loss (in thousand €).", 1, 0.5 * t * (Q - Qt), f"½ × tax × fall in quantity = ½ × {t} × ({n(Q)} − {n(Qt)}) = {n(0.5 * t * (Q - Qt))}."),
         opn("Who bears more of this tax, buyers or sellers, and why?",
             [f"States that {more} bear more (buyers' share {n(100 * bs, 1)} %, sellers' share {n(100 * ss, 1)} %).",
              "Explains that the side whose quantity reacts less to price (the less elastic side) bears more, whoever hands over the money."],
             f"The buyers' price rises by {n(Pb - P)} and the sellers' net price falls by {n(P - Pb + t)}, so {more} bear more. "
             f"The slopes are {b} for demand and {d} for supply: the less responsive side can't walk away from the market as easily.")])
    m, px, py, k = [(240, 4, 6, 4), (360, 6, 9, 2.25), (480, 8, 5, 4), (600, 10, 12, 2.25)][v]
    x, y = m / 2 / px, m / 2 / py
    p2 = Problem("Consumer choice",
        f"A consumer has utility U(x, y) = √x · √y, income €{m}, and faces prices px = €{px} and py = €{py}.",
        [num("Find the optimal quantity of x.", 1, x, f"With equal exponents, half of income goes to each good: x = {m / 2:g} / {px} = {n(x)}."),
         num("Find the optimal quantity of y.", 1, y, f"y = {m / 2:g} / {py} = {n(y)}."),
         num("Find the marginal rate of substitution at the optimum: units of y given up per extra unit of x (positive number).", 1, px / py, f"MRS = y / x = {n(y)} / {n(x)} = {n(px / py)}, which equals px / py."),
         num(f"px rises to €{n(px * k)}. Find the new optimal quantity of x.", 1, x / k, f"x = {m / 2:g} / {n(px * k)} = {n(x / k)}."),
         num("At the new prices, find the income needed to reach the ORIGINAL utility.", 2, m * math.sqrt(k),
             f"Best utility from income M is M / (2√(px·py)). When px is multiplied by {n(k)}, M must be multiplied by √{n(k)} = {n(math.sqrt(k))}: €{n(m * math.sqrt(k))}."),
         opn(f"Buying the ORIGINAL bundle at the new prices would cost €{n(px * k * x + py * y)}. Why is the income in the previous part lower than that?",
             ["Says that the consumer substitutes away from x, which has become relatively more expensive, towards y.",
              "Concludes that the same utility can be reached with a cheaper bundle than the original one."],
             "At the new prices the original bundle is no longer the cheapest way to reach the old utility. Moving along the same indifference curve towards y gives the same utility for less money. This is the substitution effect.")])
    F, c1, e, p = [(100, 10, 1, 40), (400, 5, 1, 55), (128, 4, 2, 44), (450, 6, 0.5, 46)][v]
    qm = math.sqrt(F / e)
    atc = F / qm + c1 + e * qm
    qs = (p - c1) / 2 / e
    prof = p * qs - F - c1 * qs - e * qs * qs
    et = "" if e == 1 else n(e)
    p3 = Problem("A competitive firm",
        f"A firm in a competitive market has total cost TC = {F} + {c1}Q + {et}Q². All firms, including possible entrants, have the same costs.",
        [num("Find the output at which average total cost is lowest.", 2, qm, f"ATC = {F}/Q + {c1} + {et}Q. Setting its derivative to zero gives Q² = {F}/{n(e)}, so Q = {n(qm)}."),
         num("Find the lowest average total cost.", 1, atc, f"{F}/{n(qm)} + {c1} + {n(e)} × {n(qm)} = {n(atc)}."),
         num(f"The market price is €{p}. Find the output that maximises profit.", 1, qs, f"P = MC: {p} = {c1} + {n(2 * e)}Q, so Q = {n(qs)}."),
         num("Find the profit at that output.", 1, prof, f"Revenue {n(p * qs)} − cost {n(p * qs - prof)} = {n(prof)}."),
         opn("What happens to the market price in the long run, and why?",
             ["Positive economic profit attracts entry, which shifts market supply to the right and lowers the price.",
              f"Entry stops when the price equals the lowest average total cost (€{n(atc)}), where economic profit is zero."],
             f"Firms enter while price is above minimum ATC. Supply grows and the price falls to €{n(atc)}. Zero economic profit still means a normal return, because opportunity costs are included in cost.")])
    A, B, mc = [(100, 2, 20), (90, 1, 10), (160, 4, 40), (70, 0.5, 20)][v]
    qM = (A - mc) / 2 / B
    pM = A - B * qM
    Bt = "" if B == 1 else n(B)
    p4 = Problem("Monopoly", f"A monopolist faces demand P = {A} − {Bt}Q and has constant marginal cost €{mc} with no fixed cost.",
        [num("Find the output that maximises profit.", 1, qM, f"MR = {A} − {n(2 * B)}Q = {mc}, so Q = {n(qM)}."),
         num("Find the price.", 1, pM, f"P = {A} − {n(B)} × {n(qM)} = {n(pM)}."),
         num("Find the deadweight loss compared with perfect competition.", 2, 0.5 * (pM - mc) * qM,
             f"Competitive output is ({A} − {mc})/{n(B)} = {n(2 * qM)}. Loss = ½ × ({n(pM)} − {mc}) × ({n(2 * qM)} − {n(qM)}) = {n(0.5 * (pM - mc) * qM)}."),
         num("Find the price elasticity of demand at the monopoly price (with its sign).", 1, -pM / B / qM,
             f"dQ/dP = {n(-1 / B)}, so ε = {n(-1 / B)} × {n(pM)}/{n(qM)} = {n(-pM / B / qM)}. Check: (P − MC)/P = {n((pM - mc) / pM)} = 1/|ε|."),
         opn("Suppose the monopolist could charge every buyer exactly their willingness to pay. What happens to output and to the deadweight loss, and who gets the surplus?",
             [f"Output rises to the competitive level ({n(2 * qM)}) and the deadweight loss disappears.",
              "The seller takes all the surplus; consumer surplus is zero, so efficient does not mean good for buyers."],
             "Every unit worth at least marginal cost is sold, so nothing is wasted. But the whole area between demand and marginal cost goes to the firm.")])
    return [p1, p2, p3, p4]


def micro2(v: int) -> list[Problem]:
    p0, p1_, q0, q1 = [(10, 12, 500, 400), (20, 25, 300, 270), (8, 10, 1200, 900), (50, 60, 90, 80)][v]
    mc, e = [(12, 4), (30, 2.5), (9, 1.5), (40, 5)][v]
    dq, dp = (q1 - q0) / ((q1 + q0) / 2), (p1_ - p0) / ((p1_ + p0) / 2)
    dr = p1_ * q1 - p0 * q0
    a = Problem("Elasticity and markups",
        f"A shop raises the price of product A from €{p0} to €{p1_} and weekly sales fall from {q0} to {q1}. "
        f"Product B has constant marginal cost €{mc} and constant price elasticity of demand −{n(e)}.",
        [num("Find the price elasticity of demand for A with the midpoint method (with its sign).", 2, dq / dp,
             f"%ΔQ = {n(q1 - q0)}/{n((q1 + q0) / 2)} = {n(dq)}; %ΔP = {n(p1_ - p0)}/{n((p1_ + p0) / 2)} = {n(dp)}. ε = {n(dq / dp)}.", rel=0.015),
         num("Find the change in weekly revenue from A (with its sign).", 1, dr, f"{p1_} × {q1} − {p0} × {q0} = {n(dr)}."),
         num("Find the price of B that maximises profit.", 2, mc / (1 - 1 / e), f"(P − MC)/P = 1/|ε| = {n(1 / e)}, so P = {mc} / (1 − {n(1 / e)}) = {n(mc / (1 - 1 / e))}."),
         opn("Why would a shop with one marginal cost for all its products still set different percentage markups?",
             ["Markups depend on how price-sensitive the buyers of each product are: the less elastic the demand, the higher the markup."],
             "The markup rule sets (P − MC)/P equal to 1/|ε|, and elasticities differ between products.")])
    A, c = [(120, 30), (150, 30), (80, 20), (200, 50)][v]
    q = (A - c) / 3
    P = A - 2 * q
    b = Problem("Two firms", f"Two firms sell the same product. Market demand is P = {A} − Q, where Q = q₁ + q₂. Each has constant marginal cost €{c}. They choose quantities at the same time (Cournot).",
        [num("Find the equilibrium output of each firm.", 2, q, f"Best response: q₁ = ({A - c} − q₂)/2. By symmetry q = {A - c}/3 = {n(q)}."),
         num("Find the market price.", 1, P, f"{A} − 2 × {n(q)} = {n(P)}."),
         num("Find each firm's profit.", 1, q * q, f"({n(P)} − {c}) × {n(q)} = {n(q * q)}."),
         num("Find the highest TOTAL profit the two could earn as a cartel.", 1, (A - c) ** 2 / 4, f"Monopoly output is {n((A - c) / 2)} at price {n((A + c) / 2)}: total profit {n((A - c) ** 2 / 4)}."),
         num("Suppose they set prices instead of quantities (Bertrand). Find the equilibrium price.", 1, c, f"With identical products each undercuts the other until price equals marginal cost, €{c}."),
         opn("Why is the cartel hard to keep going if the firms meet only once?",
             ["At the cartel output each firm gains by producing more, because price is still well above its marginal cost.",
              "With one meeting there is no future punishment, so both expand and the agreement collapses to the Cournot outcome."],
             "Cooperating is not a best response: given the other's cartel output, a firm earns more by expanding. Without repetition or an enforceable contract nothing stops it.")])
    R, T, Pn, Sx = [(10, 15, 4, 1), (8, 12, 5, 2), (20, 26, 12, 5), (6, 11, 2, 0)][v]
    g = Problem("A repeated game",
        f"Two firms choose a High or a Low price every month. If both choose High, each earns {R}. If both choose Low, each earns {Pn}. "
        f"If one chooses High and the other Low, the High firm earns {Sx} and the Low firm {T}. "
        "From the second part on, the game repeats forever and both use this rule: price High until someone prices Low, then Low forever.",
        [num("The game is played once. Find each firm's payoff in the Nash equilibrium.", 1, Pn, f"Low is dominant ({T} > {R} and {Pn} > {Sx}), so both choose Low and earn {Pn}."),
         num("Find the smallest discount factor δ per month at which High can be sustained.", 2, (T - R) / (T - Pn),
             f"{R}/(1 − δ) ≥ {T} + δ·{Pn}/(1 − δ) gives δ ≥ ({T} − {R})/({T} − {Pn}) = {n((T - R) / (T - Pn))}."),
         num("With δ = 1/(1 + r), find the highest monthly interest rate r (in percent) at which High can be sustained.", 1, 100 * (R - Pn) / (T - R),
             f"r ≤ ({R} − {Pn})/({T} − {R}) = {n((R - Pn) / (T - R))}, that is {n(100 * (R - Pn) / (T - R), 1)} %.", pct=True),
         opn("What happens if both firms know that the game ends after exactly 24 months?",
             ["In the last month there is no future, so both choose Low.",
              "By backward induction the same then holds in month 23, and so on: Low in every month."],
             "The threat of punishment needs a future. A known last round removes it there, and the argument unravels back to the first month.")])
    A2, c2, ex = [(100, 20, 16), (90, 10, 20), (120, 40, 12), (80, 10, 10)][v]
    qm, qo = (A2 - c2) / 2, (A2 - c2 - ex) / 2
    x = Problem("Pollution", f"Demand is P = {A2} − Q. The industry's marginal cost is {c2} + Q. Each unit also causes €{ex} of damage to people outside the market.",
        [num("Find the market quantity without any policy.", 1, qm, f"{A2} − Q = {c2} + Q, so Q = {n(qm)}."),
         num("Find the socially optimal quantity.", 1, qo, f"{A2} − Q = {c2} + Q + {ex}, so Q = {n(qo)}. A tax of €{ex} per unit achieves it."),
         num("Find the deadweight loss without any policy.", 1, 0.5 * ex * (qm - qo), f"½ × {ex} × ({n(qm)} − {n(qo)}) = {n(0.5 * ex * (qm - qo))}."),
         opn("To cut pollution, a government can give every firm the same limit or hand out permits that firms may trade. Why can trading reach the same total at lower cost?",
             ["Firms differ in how costly it is to reduce pollution; those with low costs cut more and sell permits.",
              "Trade continues until the marginal cost of cutting is equal across firms, which minimises total cost."],
             "A uniform limit makes some firms do expensive cuts while cheap cuts elsewhere are left undone. Trading moves the work to where it is cheapest.")])
    W, L, pr = [(100, 64, .25), (144, 80, .5), (400, 300, .2), (225, 125, .4)][v]
    eu = (1 - pr) * math.sqrt(W) + pr * math.sqrt(W - L)
    i = Problem("Insurance", f"A person has wealth €{W} (thousand) and utility u(w) = √w. With probability {n(pr)} they lose €{L} (thousand).",
        [num("Find expected utility without insurance.", 1, eu, f"{n(1 - pr)} × √{W} + {n(pr)} × √{W - L} = {n(eu)}."),
         num("Find the highest premium (in thousand €) they would pay for full insurance.", 2, W - eu * eu,
             f"√({W} − premium) = {n(eu)}, so premium = {W} − {n(eu * eu)} = {n(W - eu * eu)}. The fair premium is {n(pr * L)}, so they'd pay {n(W - eu * eu - pr * L)} extra to avoid the risk."),
         opn("The insurer can't tell high-risk from low-risk customers and charges one premium based on the average risk. What can go wrong?",
             ["Low-risk people find the premium too high for them and leave, so the pool of customers gets riskier (adverse selection).",
              "The insurer must raise the premium, which drives out more people; the market can shrink or collapse."],
             "Hidden information makes the buyers a selected group. The average risk of those who buy is higher than the average of the population, which pushes the price up again.")])
    return [a, b, g, x, i]


# ------------------------------------------------------------------- Statistics
def stat1(v: int) -> list[Problem]:
    data = [[12, 15, 11, 18, 14, 16, 13, 21], [34, 28, 40, 31, 37, 29, 33, 48], [5, 9, 7, 6, 12, 8, 7, 10], [102, 98, 110, 95, 107, 101, 99, 120]][v]
    m, md, s = st.mean(data), st.median(data), st.stdev(data)
    big = max(data)
    a = Problem("Describing a sample", "A café records the number of customers in 8 randomly chosen hours: " + ", ".join(map(str, data)) + ".",
        [num("Find the sample mean.", 1, m, f"Sum {sum(data)} / 8 = {n(m)}."),
         num("Find the median.", 1, md, f"Sorted: {', '.join(map(str, sorted(data)))}. The middle two average to {n(md)}."),
         num("Find the sample standard deviation.", 2, s, f"Squared deviations sum to {n(sum((x - m) ** 2 for x in data))}. Divide by 7 and take the root: {n(s)}."),
         opn(f"The value {big} was typed by mistake as {big * 10}. Which of mean, median and standard deviation change, and which would you report?",
             ["The mean and the standard deviation rise a lot; the median doesn't change.",
              "Reports the median (or checks and corrects the value first), because it resists extreme values."],
             f"The largest value stays the largest, so the median is unaffected. The mean rises by {n(big * 9 / 8)}. First check the entry; if it can't be checked, report the median.")])
    p, se, f = [(.02, .9, .05), (.01, .95, .04), (.05, .8, .1), (.03, .85, .06)][v]
    fl = p * se + (1 - p) * f
    b = Problem("Fraud alarm", f"{n(100 * p)} % of a bank's payments are fraudulent. A system flags {n(100 * se)} % of fraudulent payments and, by mistake, {n(100 * f)} % of honest ones.",
        [num("Find the probability that a payment is flagged.", 2, fl, f"{n(p)} × {n(se)} + {n(1 - p)} × {n(f)} = {n(fl, 5)}.", pct=True, rel=0.015),
         num("A payment is flagged. Find the probability that it is fraudulent.", 2, p * se / fl, f"{n(p * se, 5)} / {n(fl, 5)} = {n(p * se / fl)}.", pct=True, rel=0.015),
         num("Out of 10,000 payments, how many honest ones do you expect to be flagged?", 1, 10000 * (1 - p) * f, f"10,000 × {n(1 - p)} × {n(f)} = {n(10000 * (1 - p) * f)}."),
         opn(f"The system catches {n(100 * se)} % of fraud. Why is a flagged payment still more likely than not to be honest?",
             ["Fraud is rare, so there are far more honest payments than fraudulent ones (low base rate).",
              "Even a small error rate applied to that large group gives more false alarms than true ones."],
             f"In 10,000 payments, about {n(10000 * p * se)} flagged ones are fraud and {n(10000 * (1 - p) * f)} are honest. P(flag | fraud) is not P(fraud | flag).")])
    mu, sd, x0, nn, y = [(500, 40, 560, 16, 510), (70, 10, 82, 25, 73), (250, 20, 276, 100, 254), (12, 3, 15, 36, 12.9)][v]
    z, zz = (x0 - mu) / sd, (y - mu) / (sd / math.sqrt(nn))
    c = Problem("Normal model", f"The daily sales of a shop (in units) are normally distributed with mean {mu} and standard deviation {sd}, and days are independent. "
        "Useful values: Φ(1) = 0.8413, Φ(1.2) = 0.8849, Φ(1.3) = 0.9032, Φ(1.5) = 0.9332, Φ(1.645) = 0.95, Φ(1.8) = 0.9641, Φ(2) = 0.9772.",
        [num(f"Find the probability that sales on one day exceed {x0}.", 1, 1 - Phi(z), f"z = ({x0} − {mu})/{sd} = {n(z)}; 1 − Φ({n(z)}) = {n(1 - Phi(z))}.", pct=True, abs=0.001),
         num("Find the level of sales exceeded on only 5 % of days.", 1, mu + 1.645 * sd, f"{mu} + 1.645 × {sd} = {n(mu + 1.645 * sd)}."),
         num(f"Find the probability that the AVERAGE over {nn} days exceeds {n(y)}.", 2, 1 - Phi(zz),
             f"The standard error is {sd}/√{nn} = {n(sd / math.sqrt(nn))}, so z = {n(zz)} and the probability is {n(1 - Phi(zz))}.", pct=True, abs=0.001),
         opn("Suppose daily sales were strongly skewed instead of normal. Which of the answers above would still be roughly right for a large number of days, and why?",
             ["The one about the average: by the central limit theorem the mean of many independent days is approximately normal.",
              "The ones about a single day would be wrong, because they use the shape of the daily distribution itself."],
             "Averaging makes the distribution of the mean close to normal whatever the original shape, if the variance is finite and there are enough days. It does nothing to a single day.")])
    k, xb, sx, m0, tc = [(25, 52, 10, 48, 2.064), (36, 103, 12, 98, 2.030), (16, 8.1, 1.2, 7.5, 2.131), (64, 71, 16, 66, 1.998)][v]
    err = sx / math.sqrt(k)
    t = (xb - m0) / err
    rej = abs(t) > tc
    d = Problem("Estimating a mean", f"A random sample of {k} deliveries has mean time {n(xb)} minutes and sample standard deviation {n(sx)}. The company claims the true mean is {n(m0)}. The two-sided 5 % critical value of t with {k - 1} degrees of freedom is {tc:.3f}.",
        [num("Find the standard error of the mean.", 1, err, f"{n(sx)}/√{k} = {n(err)}."),
         num("Find the lower end of the 95 % confidence interval.", 1, xb - tc * err, f"{n(xb)} − {tc:.3f} × {n(err)} = {n(xb - tc * err)}."),
         num("Find the upper end of the 95 % confidence interval.", 1, xb + tc * err, f"{n(xb)} + {tc:.3f} × {n(err)} = {n(xb + tc * err)}."),
         num("Find the t statistic for the company's claim.", 2, t, f"({n(xb)} − {n(m0)})/{n(err)} = {n(t)}.", rel=0.015),
         opn("What do you conclude at the 5 % level, and how does the confidence interval show the same thing?",
             [f"{'Rejects' if rej else 'Does not reject'} the claim, because |t| = {n(abs(t))} is {'above' if rej else 'below'} {tc:.3f}.",
              f"The interval {'does not contain' if rej else 'contains'} {n(m0)}; a 95 % interval holds exactly the values a two-sided 5 % test would not reject."],
             ("The data are hard to square with the claim." if rej else "Not rejecting isn't proof that the claim is true: the data are compatible with it, and with other values in the interval too."))])
    if v % 2 == 0:
        e = Problem("Reading a claim", "A newspaper writes: “The trial gave a p-value of 0.03, so there is a 97 % chance that the treatment works, and the effect is large.”",
            [opn("Explain what is wrong with this sentence and what the p-value does tell you.",
                 ["The p-value is the probability of data at least this extreme if the treatment had NO effect.",
                  "It is not the probability that the treatment works (or doesn't).",
                  "That probability would also need how plausible the effect was beforehand.",
                  "The p-value says nothing about size; for that, look at the estimate and its confidence interval."],
                 "0.03 means: if the treatment did nothing, results this extreme would turn up 3 % of the time. Turning that into a chance that it works needs prior plausibility. A tiny effect can have a small p-value in a big sample.")])
    else:
        e = Problem("Reading a claim", "An online shop writes: “We asked visitors to our site to fill in a survey. 4,000 people answered and 92 % are satisfied, so with so many answers we know that 92 % of our customers are satisfied.”",
            [opn("Explain what is wrong with this conclusion and how to do better.",
                 ["People chose whether to answer, and those who answer may differ from those who don't (selection bias).",
                  "Visitors to the site are not the same group as all customers.",
                  "A large sample shrinks random error, not bias.",
                  "Better: draw a random sample of customers and follow up on those who don't answer."],
                 "The standard error is tiny (about 0.4 percentage points), but it measures only luck in sampling. If unhappy customers left the site, more answers make you more confident in the wrong number.")])
    return [a, b, c, d, e]


def stat2(v: int) -> list[Problem]:
    ma, mb, sa, sb, r, w = [(8, 4, 20, 10, .2, .5), (10, 5, 25, 12, .1, .4), (9, 3, 18, 8, 0.0, .5), (12, 6, 30, 15, .3, .6)][v]
    cov = r * sa * sb
    var = w * w * sa * sa + (1 - w) ** 2 * sb * sb + 2 * w * (1 - w) * cov
    ws = (sb * sb - cov) / (sa * sa + sb * sb - 2 * cov)
    a = Problem("Two risky assets", f"Asset A has expected return {ma} % and standard deviation {sa} %. Asset B has {mb} % and {sb} %. Their correlation is {n(r)}. You hold {n(100 * w)} % in A and the rest in B.",
        [num("Find the portfolio's expected return in percent.", 1, w * ma + (1 - w) * mb, f"{n(w)} × {ma} + {n(1 - w)} × {mb} = {n(w * ma + (1 - w) * mb)} %.", pct=True),
         num("Find the portfolio's standard deviation in percent.", 2, math.sqrt(var), f"Variance = {n(w * w * sa * sa)} + {n((1 - w) ** 2 * sb * sb)} + {n(2 * w * (1 - w) * cov)} = {n(var)}. Root: {n(math.sqrt(var))} %.", pct=True),
         num("Find the share in A (in percent) that gives the lowest possible risk.", 2, 100 * ws,
             f"w = (σB² − cov)/(σA² + σB² − 2cov) = ({sb * sb} − {n(cov)})/({sa * sa} + {sb * sb} − {n(2 * cov)}) = {n(ws)}, that is {n(100 * ws, 2)} %.", pct=True, rel=0.015),
         opn("B has a lower risk than A. Why does the lowest-risk portfolio still hold some A?",
             ["The two returns don't move together perfectly, so bad results in one are often offset by the other.",
              "Starting from 100 % B, a little A adds almost no variance of its own and spreads the risk, so total risk falls."],
             "Risk depends on co-movement, not only on each asset's own variance. This works whenever the correlation is below σB/σA.")])
    k, p = [(10, .1), (12, .05), (8, .2), (15, .08)][v]
    p0 = (1 - p) ** k
    p1 = k * p * (1 - p) ** (k - 1)
    b = Problem("Defects", f"Each item from a machine is defective with probability {n(p)}, independently. A box holds {k} items.",
        [num("Find the probability that a box has no defective item.", 1, p0, f"{n(1 - p)}^{k} = {n(p0)}.", pct=True, rel=0.015),
         num("Find the probability of at least two defective items.", 2, 1 - p0 - p1, f"P(1) = {k} × {n(p)} × {n(1 - p)}^{k - 1} = {n(p1)}. 1 − {n(p0)} − {n(p1)} = {n(1 - p0 - p1)}.", pct=True, rel=0.02),
         num("Find the expected number of defective items in 50 boxes.", 1, 50 * k * p, f"50 × {k} × {n(p)} = {n(50 * k * p)}."),
         opn("The machine sometimes overheats, and then it makes several defective items in a row. Which assumption fails, and how does the real spread of defects per box compare with the binomial?",
             ["Independence fails (the defect probability also isn't constant over time).",
              "Defects cluster, so the spread is larger: more boxes with none and more with many than the binomial predicts."],
             "The average can be the same while the variance is larger. A plan based on the binomial would underestimate how often a very bad box appears.")])
    m, x1, x2 = [(1000, 100, 130), (2000, 160, 196), (800, 120, 148), (1500, 90, 123)][v]
    q1, q2 = x1 / m, x2 / m
    se = math.sqrt(q1 * (1 - q1) / m + q2 * (1 - q2) / m)
    c = Problem("A test of two web pages", f"{m:,} visitors see the old page and {x1} buy. Another {m:,}, chosen at random, see the new page and {x2} buy.",
        [num("Find the difference in purchase rates, new minus old, in percentage points.", 1, 100 * (q2 - q1), f"{n(100 * q2, 2)} % − {n(100 * q1, 2)} % = {n(100 * (q2 - q1), 2)} points.", pct=True),
         num("Find the standard error of the difference, in percentage points. Use each group's own rate (don't pool).", 2, 100 * se,
             f"√({n(q1)} × {n(1 - q1)}/{m} + {n(q2)} × {n(1 - q2)}/{m}) = {n(se, 5)}, that is {n(100 * se, 3)} points.", pct=True, rel=0.02),
         num("Find the z statistic.", 1, (q2 - q1) / se, f"{n(q2 - q1)} / {n(se, 5)} = {n((q2 - q1) / se)}.", rel=0.03),
         opn("Suppose the team had looked at the result every day and stopped on the first day with p < 0.05. Why can't that p-value be trusted?",
             ["Every look is another chance for luck to cross the line, so the real false-alarm rate is well above 5 %.",
              "Fix the sample size beforehand, or use a method designed for repeated looks."],
             "The 5 % guarantee holds for one planned look. Stopping when it looks good selects lucky moments and also exaggerates the estimated effect.")])
    N, xb, yb, sxx, sxy, syy = [(27, 10, 50, 100, 200, 1025), (42, 20, 15, 400, 200, 260), (18, 5, 100, 64, -192, 1600), (52, 8, 30, 100, 150, 1025)][v]
    sl = sxy / sxx
    ssr = syy - sl * sxy
    ses = math.sqrt(ssr / (N - 2) / sxx)
    d = Problem("Regression by hand", f"For {N} observations of x and y: x̄ = {xb}, ȳ = {yb}, Σ(x − x̄)² = {sxx}, Σ(x − x̄)(y − ȳ) = {n(sxy)}, Σ(y − ȳ)² = {syy:,}.",
        [num("Find the OLS slope.", 1, sl, f"{n(sxy)}/{sxx} = {n(sl)}."),
         num("Find the intercept.", 1, yb - sl * xb, f"{yb} − {par(sl)} × {xb} = {n(yb - sl * xb)}."),
         num("Find R².", 1, sl * sxy / syy, f"Explained {n(sl * sxy)} / total {n(syy)} = {n(sl * sxy / syy)}.", pct=True),
         num("Find the t statistic of the slope, assuming constant error variance.", 2, sl / ses,
             f"Residual sum of squares {n(ssr)}; divided by {N - 2} it is {n(ssr / (N - 2))}. SE = √({n(ssr / (N - 2))}/{sxx}) = {n(ses)}. t = {n(sl / ses)}.", rel=0.015),
         opn("The slope is statistically significant. Give two different reasons why it still may not show the effect of x on y.",
             ["Names an omitted variable that moves with x and also affects y.",
              "Names a second reason: y causes x, a selected sample, or badly measured x."],
             "Significance rules out luck as the only explanation. It doesn't rule out a third factor, reverse causation or selection. A randomised or as-if-random change in x would.")])
    b1, b2, de = [(6, 0.5, 4), (5, 0.8, 3), (7, 0.4, 6), (4, 1.2, 2.5)][v]
    e = Problem("A missing variable", f"In truth, wages (in %) rise by {b1} for each year of schooling and by {n(b2)} for each ability point, holding the other fixed. People with one more year of schooling have on average {n(de)} more ability points.",
        [num("You regress wages on schooling only. Find the coefficient on schooling you should expect.", 2, b1 + b2 * de, f"{b1} + {n(b2)} × {n(de)} = {n(b1 + b2 * de)}."),
         opn("Would a sample ten times larger fix the problem? Explain.",
             ["No: a larger sample shrinks the standard error, not the bias.",
              "The estimate would settle ever more tightly around the wrong number; you need ability data or a source of schooling that is unrelated to ability."],
             "Omitted-variable bias comes from what is missing in the model, not from sampling luck.")])
    return [a, b, c, d, e]


# -------------------------------------------------------- Accounting and finance
def fin1(v: int) -> list[Problem]:
    X, I, C, S, L, W, D = [(50000, 2400, 30000, 6000, 6, 3000, 4000), (82000, 3600, 45000, 5000, 8, 4500, 6000), (36000, 1200, 20000, 2000, 5, 2500, 1500), (120000, 6000, 80000, 8000, 9, 7000, 9000)][v]
    dep = (C - S) / L
    adj = X + 0.75 * I - dep - W - D
    a = Problem("Year-end adjustments", f"A small company's draft profit for the year to 31 December is €{X:,}. You find that:\n"
        f"1. On 1 October it paid €{I:,} for 12 months of insurance and recorded all of it as an expense.\n"
        f"2. Equipment bought on 1 January for €{C:,} (life {L} years, residual value €{S:,}, straight line) has not been depreciated.\n"
        f"3. December wages of €{W:,} will be paid in January and have not been recorded.\n"
        f"4. A deposit of €{D:,} for work to be done in February was recorded as revenue.",
        [num("Find the depreciation for the year.", 1, dep, f"({C:,} − {S:,})/{L} = {n(dep)}."),
         num("Find the correct insurance expense for the year.", 1, I / 4, f"3 of 12 months: {n(I / 4)}. The other {n(0.75 * I)} is a prepaid asset."),
         num("Find the corrected profit.", 3, adj, f"{X:,} + {n(0.75 * I)} (insurance) − {n(dep)} (depreciation) − {W:,} (wages) − {D:,} (deposit) = {n(adj)}."),
         opn("None of the four corrections changes the bank balance. Why make them at all?",
             ["Profit should match revenue earned in the period with the costs used to earn it, whenever cash moves (accrual basis).",
              "Without them this year's profit is misleading and next year's is wrong in the other direction, so results can't be compared."],
             "Accrual accounting measures performance; cash flow measures liquidity. Both are useful, and that's why there are separate statements.")])
    NI, dp, ar, inv, ap, cap, div, loan = [(40, 12, 9, 6, 4, 30, 8, 10), (75, 20, 25, 10, 5, 45, 15, 5), (28, 9, -4, 7, 3, 25, 6, 12), (110, 35, 30, 18, -8, 70, 20, 25)][v]
    cfo = NI + dp - ar - inv + ap
    mv = lambda x: f"rose by {x}" if x >= 0 else f"fell by {-x}"  # noqa: E731
    b = Problem("Cash flow", f"In thousand €: net income {NI}, depreciation {dp}. Receivables {mv(ar)}, inventory {mv(inv)}, payables {mv(ap)}. The company bought machines for {cap} in cash, paid dividends of {div} and took new loans of {loan}. (Dividends count as financing.)",
        [num("Find cash flow from operations.", 2, cfo, f"{NI} + {dp} − {par(ar)} − {par(inv)} + {par(ap)} = {n(cfo)}."),
         num("Find cash flow from financing.", 1, loan - div, f"{loan} − {div} = {n(loan - div)}.", abs=1e-6),
         num("Find the total change in cash.", 1, cfo - cap + loan - div, f"{n(cfo)} − {cap} + {par(loan - div)} = {n(cfo - cap + loan - div)}.", abs=1e-6),
         opn("How can a growing company report good profits and still run out of cash?",
             ["Sales on credit raise profit before customers pay, and inventory must be bought before it is sold.",
              "Growth also needs investment: machines are paid for now but reach profit slowly as depreciation."],
             "Growth ties up cash in receivables, stock and equipment. Profit doesn't show this; the cash flow statement does.")])
    rev, ni, ass, eq = [(500, 40, 400, 160), (900, 45, 600, 200), (240, 36, 300, 150), (1500, 60, 1000, 250)][v]
    c = Problem("Return on equity", f"In thousand €: revenue {rev:,}, net income {ni}, total assets {ass:,}, equity {eq}. Use these year-end figures.",
        [num("Find the net profit margin in percent.", 1, 100 * ni / rev, f"{ni}/{rev} = {n(100 * ni / rev, 2)} %.", pct=True),
         num("Find asset turnover.", 1, rev / ass, f"{rev}/{ass} = {n(rev / ass)}."),
         num("Find the equity multiplier (assets divided by equity).", 1, ass / eq, f"{ass}/{eq} = {n(ass / eq)}."),
         num("Find the return on equity in percent.", 1, 100 * ni / eq, f"{n(100 * ni / rev, 2)} % × {n(rev / ass)} × {n(ass / eq)} = {n(100 * ni / eq, 2)} %.", pct=True),
         opn("Two companies have the same return on equity. One gets it from a high margin, the other from a high equity multiplier. Why might an investor prefer the first?",
             ["A high multiplier means a lot of debt relative to equity.",
              "Debt magnifies losses as well as gains and brings fixed interest payments, so the second company's return is riskier."],
             "Splitting ROE into margin × turnover × leverage shows where it comes from. The same number can rest on good business or on borrowed money.")])
    u0, c0, u1, c1, u2, c2, sold = [(100, 10, 200, 12, 100, 15, 280), (50, 20, 150, 22, 100, 26, 220), (200, 5, 300, 6, 200, 8, 550), (80, 30, 120, 33, 100, 36, 240)][v]
    units, cost = u0 + u1 + u2, u0 * c0 + u1 * c1 + u2 * c2
    left = units - sold
    ff = cost - left * c2 if left <= u2 else cost - u2 * c2 - (left - u2) * c1
    wac = cost / units
    d = Problem("Inventory", f"Opening stock: {u0} units at €{c0}. Purchases during the year: {u1} units at €{c1}, then {u2} units at €{c2}. {sold} units were sold during the year. The average-cost method uses one average for the whole year.",
        [num("Find the cost of goods sold with FIFO.", 2, ff, f"Goods available cost {cost:,}. The {left} units left are valued at the latest price{'s' if left > u2 else ''}: {n(cost - ff)}. COGS = {n(ff)}."),
         num("Find the cost of goods sold with weighted average cost.", 2, wac * sold, f"Average {cost:,}/{units} = {n(wac)}. × {sold} = {n(wac * sold, 2)}."),
         opn("Prices rose during the year. Which method reports the higher profit, and did the company earn more cash with it?",
             ["FIFO: it charges the older, cheaper units to COGS, so profit and closing inventory are higher.",
              "No: purchases and sales are the same, so cash before tax is the same; only the split between COGS and inventory differs."],
             "An accounting choice moves profit between years. Compare companies only after checking which method each uses.")])
    pv, i, t = [(20000, .05, 5), (150000, .04, 10), (12000, .08, 4), (60000, .06, 8)][v]
    pay = pv * i / (1 - (1 + i) ** -t)
    e = Problem("A loan", f"A company borrows €{pv:,} at {n(100 * i)} % a year and repays it with {t} equal payments at the end of each year.",
        [num("Find the annual payment.", 2, pay, f"{pv:,} × {n(i)} / (1 − {n(1 + i)}^−{t}) = {n(pay, 2)}."),
         num("Find the interest part of the first payment.", 1, pv * i, f"{pv:,} × {n(i)} = {n(pv * i)}."),
         num("Find the amount still owed right after the first payment.", 1, pv * (1 + i) - pay, f"{pv:,} − ({n(pay, 2)} − {n(pv * i)}) = {n(pv * (1 + i) - pay, 2)}."),
         opn("Every payment is the same. Why does its interest part shrink from year to year?",
             ["Interest is charged on the amount still owed, which falls with each payment, so more of the fixed payment repays the loan."],
             "The split changes while the total stays fixed.")])
    return [a, b, c, d, e]


def fin2(v: int) -> list[Problem]:
    I, L, R, C, tax, r, st_ = [(100, 5, 70, 35, .25, .10, 8), (240, 6, 135, 60, .30, .08, 15), (60, 4, 50, 25, .20, .12, 5), (400, 8, 180, 90, .25, .09, 20)][v]
    dep = I / L
    cf = lambda rev: (rev - C - dep) * (1 - tax) + dep  # noqa: E731
    af = (1 - (1 + r) ** -L) / r
    f0 = cf(R)
    npv = f0 * af - I
    a = Problem("An investment", f"In thousand €: a machine costs {I} today and lasts {L} years (straight-line depreciation to zero, no resale value). Each year it brings {R} of revenue and {C} of cash costs. The tax rate is {n(100 * tax)} %, the discount rate {n(100 * r)} %. The company already spent {st_} on a market study last year.",
        [num("Find the annual cash flow after tax.", 2, f0, f"Taxable profit {R} − {C} − {n(dep)} = {n(R - C - dep)}; after tax {n((R - C - dep) * (1 - tax))}; add back depreciation: {n(f0)}."),
         num("Find the net present value.", 2, npv, f"Annuity factor {n(af)}. {n(f0)} × {n(af)} − {I} = {n(npv, 2)}.", rel=0.02, abs=0.1),
         num("Find the payback period in years (undiscounted, with decimals).", 1, I / f0, f"{I}/{n(f0)} = {n(I / f0, 2)}.", rel=0.015),
         num("Find the net present value if revenue is 10 % lower every year.", 1, cf(0.9 * R) * af - I,
             f"Cash flow falls by {n(0.1 * R)} × {n(1 - tax)} = {n(0.1 * R * (1 - tax))} to {n(cf(0.9 * R))}. NPV = {n(cf(0.9 * R) * af - I, 2)}.", rel=0.02, abs=0.1),
         opn("How should the market study affect the decision, and why is depreciation, which isn't a cash cost, part of the calculation?",
             ["The study is a sunk cost: it is spent whatever is decided, so leave it out.",
              "Depreciation matters only because it lowers taxable profit, and so the tax actually paid."],
             f"Compare the future with and without the project. The study is the same in both. The depreciation tax shield is worth {n(dep * tax)} a year.")])
    cp, T, y = [(5, 5, .04), (3, 10, .05), (6, 7, .05), (4, 8, .03)][v]
    price = lambda yy: sum(10 * cp / (1 + yy) ** k for k in range(1, T + 1)) + 1000 / (1 + yy) ** T  # noqa: E731
    b = Problem("A bond", f"A bond has face value €1,000, pays a {cp} % coupon once a year and matures in {T} years. The market yield is {n(100 * y)} %.",
        [num("Find its price.", 2, price(y), f"{10 * cp} × (1 − {n(1 + y)}^−{T})/{n(y)} + 1,000/{n(1 + y)}^{T} = {n(price(y), 2)}.", rel=0.003),
         num("Find its price if the yield rises by one percentage point.", 1, price(y + .01), f"The same formula at {n(100 * y + 1)} %: {n(price(y + .01), 2)}, a change of {n(100 * (price(y + .01) / price(y) - 1), 2)} %.", rel=0.003),
         num("Find its current yield (coupon divided by price) at the original price, in percent.", 1, 1000 * cp / price(y), f"{10 * cp}/{n(price(y), 2)} = {n(1000 * cp / price(y), 2)} %.", pct=True),
         opn("Another bond is identical but matures in 25 years. Whose price reacts more to a change in yields, and why?",
             ["The 25-year bond's.",
              "More of its value comes from payments far in the future, and discounting for more years multiplies the effect of a change in the yield."],
             "Sensitivity to the yield is roughly the bond's duration, the average waiting time for its payments.")])
    rf, mp, co, vm, fc, wt = [(2, 5, 480, 400, 9, .4), (3, 6, 270, 225, 11, .5), (1, 5, 256, 320, 4.5, .7), (2.5, 4, 450, 300, 8, .25)][v]
    be = co / vm
    req = rf + be * mp
    c = Problem("Risk and return", f"The risk-free rate is {n(rf)} % and the market risk premium is {mp} %. Stock K has covariance {co} with the market; the market's variance is {vm} (both in %²). An analyst expects K to return {n(fc)} %.",
        [num("Find the beta of K.", 1, be, f"{co}/{vm} = {n(be)}."),
         num("Find the return the CAPM requires from K, in percent.", 1, req, f"{n(rf)} + {n(be)} × {mp} = {n(req)} %.", pct=True),
         num("Find K's alpha according to the analyst, in percentage points (with its sign).", 1, fc - req, f"{n(fc)} − {n(req)} = {n(fc - req)}. {'Positive: K looks cheap.' if fc > req else 'Negative: K looks expensive.'}", abs=0.011, pct=True),
         num(f"You put {n(100 * wt)} % in K and the rest in a market index fund. Find the portfolio's beta.", 1, wt * be + 1 - wt, f"{n(wt)} × {n(be)} + {n(1 - wt)} × 1 = {n(wt * be + 1 - wt)}."),
         opn("A biotech stock can double or become worthless depending on one trial, whatever the economy does. Why can its required return still be low?",
             ["The risk is specific to the company, so it can be diversified away in a large portfolio.",
              "Investors are paid only for risk that moves with the market (beta), and here beta is low."],
             "If this risk earned a premium, diversified investors would buy the stock, push up its price and compete the premium away.")])
    E, D, re, rd, tx, F1, g, sh = [(600, 400, 10, 5, .25, 50, 2, 40), (700, 300, 12, 6, .30, 80, 3, 50), (500, 500, 9, 4, .25, 36, 1, 20), (800, 200, 11, 5, .20, 90, 2.5, 60)][v]
    wacc = E / (E + D) * re + D / (E + D) * rd * (1 - tx)
    ev = F1 / ((wacc - g) / 100)
    d = Problem("Valuing a company", f"A company is financed with {100 * E // (E + D)} % equity and {100 * D // (E + D)} % debt (market values). Its cost of equity is {re} %, its cost of debt {rd} % before tax, and the tax rate is {n(100 * tx)} %. Next year's free cash flow is €{F1} million and grows by {n(g)} % a year forever. Net debt is €{D} million and there are {sh} million shares.",
        [num("Find the weighted average cost of capital in percent.", 2, wacc, f"{n(E / (E + D))} × {re} + {n(D / (E + D))} × {rd} × {n(1 - tx)} = {n(wacc)} %.", pct=True),
         num("Find the value of the whole company in million €.", 1, ev, f"{F1}/({n(wacc / 100)} − {n(g / 100)}) = {n(ev, 2)}.", rel=0.02),
         num("Find the value per share in €.", 1, (ev - D) / sh, f"({n(ev, 2)} − {D})/{sh} = {n((ev - D) / sh, 2)}.", rel=0.03),
         opn("A colleague raises the growth rate to one point below the cost of capital. What happens to the value, and why is a growth rate like that not believable forever?",
             ["The value explodes, because it divides by the difference between the cost of capital and growth; small changes then matter enormously.",
              "No company can grow faster than the whole economy forever, or it would end up larger than the economy."],
             "Terminal growth should stay at or below long-run nominal growth of the economy. Always show how the value changes with g and the cost of capital.")])
    q, dm, dl, vo, fx, buy, keep = [(10000, 4, 3, 1, 20000, 9, .3), (5000, 10, 6, 2, 30000, 21, .4), (20000, 2, 1.5, .5, 24000, 4.6, .25), (8000, 6, 5, 2, 40000, 15, .5)][v]
    mk = q * (dm + dl + vo) + fx * (1 - keep)
    diff = q * buy - mk
    e = Problem("Make or buy", f"A company makes {q:,} parts a year. Per part: materials €{n(dm)}, labour €{n(dl)}, variable overhead €{n(vo)}. Fixed overhead of €{fx:,} a year is allocated to the parts; {n(100 * keep)} % of it would remain even if production stopped. A supplier offers the part for €{n(buy)}.",
        [num("Find the yearly cost of buying minus the yearly cost that would be avoided (positive = buying costs more).", 2, diff,
             f"Avoidable: {q:,} × {n(dm + dl + vo)} + {n(1 - keep)} × {fx:,} = {n(mk)}. Buying: {n(q * buy)}. Difference {n(diff)}."),
         opn("The accounts show a full cost per part that includes all the allocated overhead. Why is that the wrong number for this decision, and what else should the company consider?",
             ["Only costs that change with the decision count; overhead that stays is paid either way.",
              "Names another relevant point: what the freed capacity could earn, quality, delivery or dependence on the supplier."],
             "Full cost is built for reporting, not for this choice. The freed space and staff also have an opportunity value, which could turn the decision around.")])
    return [a, b, c, d, e]


PAPERS = [
    ("MI-1", "Microeconomics", "Markets, consumers and firms", micro1, "General course 1.1 to 1.8"),
    ("MI-2", "Microeconomics", "Strategy, externalities and information", micro2, "General course 1.3 to 1.10 and 2.1 to 2.7"),
    ("ST-1", "Statistics", "Data, probability and inference", stat1, "Fundamentals statistics units"),
    ("ST-2", "Statistics", "Risk, comparisons and regression", stat2, "Fundamentals statistics units, Advanced A4"),
    ("AF-1", "Accounting and finance", "Statements, inventory and loans", fin1, "Fundamentals accounting units, general course 3.1 to 3.5"),
    ("AF-2", "Accounting and finance", "Investments and valuation", fin2, "General course 3.4 to 3.7, Advanced A5"),
]


def paper(pid: str):
    return next((p for p in PAPERS if p[0] == pid.upper()), None)


def problems(pid: str, version: int) -> list[Problem]:
    return paper(pid)[3](version % VERSIONS)


def export() -> list[dict]:
    out = []
    for pid, course, title, fn, topics in PAPERS:
        versions = [[{"title": pr.title, "text": pr.text,
                      "parts": [{"text": p.text, "points": p.points, "sol": p.sol,
                                 **({"answer": p.answer, "rel": p.rel, "abs": p.abs, "pct": p.pct} if p.answer is not None
                                    else {"marks": p.marks})} for p in pr.parts]} for pr in fn(v)] for v in range(VERSIONS)]
        out.append({"id": pid, "course": course, "title": title, "topics": topics, "versions": versions})
    return out


def selftest_problems() -> list[str]:
    bad = []
    for pid, *_ in PAPERS:
        for v in range(VERSIONS):
            prs = problems(pid, v)
            parts = [p for pr in prs for p in pr.parts]
            if sum(p.points for p in parts) != TOTAL:
                bad.append(f"{pid} v{v}: {sum(p.points for p in parts)} points, not {TOTAL}")
            for p in parts:
                if p.answer is None and (not p.marks or len(p.marks) != p.points):
                    bad.append(f"{pid} v{v}: written part without a scheme")
                if p.answer is not None and not math.isfinite(p.answer):
                    bad.append(f"{pid} v{v}: bad answer in {p.text[:50]}")
    return bad
