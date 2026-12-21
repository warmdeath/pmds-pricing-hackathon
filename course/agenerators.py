"""Practice generators for the Advanced section: at least one per lesson."""

from __future__ import annotations

import math

from generators import Exercise, Generator

AGENERATORS: list[Generator] = []


def agen(lesson: str, topic: str):
    def wrap(fn):
        AGENERATORS.append(Generator(lesson, topic, fn))
        return fn
    return wrap


def E(prompt, answer, solution, hint, traps=None, pct=False, dec=4, **kw):
    return Exercise(prompt=prompt, answer=float(answer), solution=solution, hint=hint, traps=traps or {},
                    percent_ok=pct, decimals=dec, **kw)


# ---------------------------------------------------------------- A0 toolkit
@agen("A0.1", "a-marginal-cost")
def _(r):
    f, b, c, q = r.randint(50, 400), r.randint(2, 12), r.choice([0.25, 0.5, 1, 1.5]), r.randint(6, 30)
    m = b + 2 * c * q
    return E(f"Cost is C(q) = {f} + {b}q + {c}q². Marginal cost at q = {q}?", m, f"C' = {b} + {2 * c:g}q = {m:g}.",
             "Differentiate term by term.", {(f + b * q + c * q * q) / q: "that's average cost.",
                                             b + c * q: "the derivative of q² is 2q."})


@agen("A0.2", "a-marginal-revenue")
def _(r):
    p, e = r.choice([12, 20, 35, 50, 80]), r.choice([1.25, 1.6, 2, 2.5, 4, 5])
    return E(f"Price €{p}, price elasticity −{e}. Marginal revenue (€)?", p * (1 - 1 / e),
             f"{p} × (1 − 1/{e}) = {p * (1 - 1 / e):.2f}.", "MR = P(1 + 1/ε).", {p / e: "that's the part you subtract."})


@agen("A0.3", "a-foc-profit")
def _(r):
    a, b, c, d = r.choice([80, 100, 120, 150]), r.choice([0.5, 1, 2]), r.choice([10, 16, 20]), r.choice([0.5, 1, 1.5])
    q = (a - c) / (2 * b + 2 * d)
    return E(f"Demand P = {a} − {b}q, cost C = 300 + {c}q + {d}q². Profit-maximising quantity?", q,
             f"{a} − {2 * b:g}q = {c} + {2 * d:g}q ⇒ q = {q:.3f}.", "Marginal revenue = marginal cost.",
             {(a - c) / (b + 2 * d): "that sets price, not marginal revenue, equal to marginal cost."})


@agen("A0.4", "a-two-variables")
def _(r):
    x, y, c = r.randint(3, 12), r.randint(3, 12), r.choice([1, 2])
    a, b = 4 * x + c * y, 4 * y + c * x
    return E(f"f(x, y) = {a}x + {b}y − 2x² − 2y² − {c}xy. Value of x at the maximum?", x,
             f"{a} − 4x − {c}y = 0 and {b} − 4y − {c}x = 0 ⇒ x = {x}, y = {y}.", "Set both partials to zero and solve.",
             {a / 4: "that ignores the xy term."})


@agen("A0.5", "a-shadow-price")
def _(r):
    px, py, m = r.choice([2, 4, 5]), r.choice([2, 5, 8, 10]), r.choice([80, 120, 160, 200, 400])
    lam = m / (2 * px * py)
    return E(f"Maximise U = x·y subject to {px}x + {py}y = {m}. Shadow price of the budget?", lam,
             f"x = {m / 2 / px:g}, y = {m / 2 / py:g}; λ = y/{px} = {lam:.4f}.", "λ = marginal utility per euro at the optimum.",
             {m / 2 / px: "that's the optimal x."})


@agen("A0.6", "a-envelope")
def _(r):
    q, dc = r.choice([800, 1500, 4000, 12000]), r.choice([0.05, 0.1, 0.25, 0.4])
    return E(f"A firm sells {q:,} units at its optimal price. Unit cost rises by €{dc}. First-order change in profit (€)?",
             -q * dc, f"−{q:,} × {dc} = {-q * dc:,.0f}.", "Envelope theorem: only the direct effect.", {q * dc: "it's a loss."})


@agen("A0.7", "a-surplus-integral")
def _(r):
    k, s = r.choice([30, 40, 60, 90]), r.choice([3, 4, 5, 6])
    return E(f"Inverse demand is P = {k}/√q and {s * s} units are sold at €{k / s:g}. Consumer surplus (€)?", k * s,
             f"[{2 * k}√q] − {k / s:g}·{s * s} = {2 * k * s} − {k * s} = {k * s}.", "The integral of q^(−1/2) is 2√q.",
             {2 * k * s: "subtract what buyers pay."})


@agen("A0.8", "a-ols-origin")
def _(r):
    xs = r.sample(range(1, 7), 3)
    ys = [r.randint(1, 12) for _ in xs]
    xy, xx = sum(a * b for a, b in zip(xs, ys)), sum(a * a for a in xs)
    return E(f"x = {xs}, y = {ys}. Least-squares slope through the origin?", xy / xx, f"{xy}/{xx} = {xy / xx:.4f}.",
             "b = x'y / x'x.", {sum(ys) / sum(xs): "that's the ratio of the means."})


# ---------------------------------------------------------------- A1 pricing
@agen("A1.1", "a-ces-ratio")
def _(r):
    s, up = r.choice([0.5, 1.5, 2, 3]), r.choice([10, 20, 25, 50])
    v = 100 * ((1 + up / 100) ** -s - 1)
    return E(f"Elasticity of substitution between x and y is {s}. The price of x rises {up} %. Exact % change in the ratio x/y?",
             v, f"{1 + up / 100}^(−{s}) − 1 = {v:.2f} %.", "x/y is proportional to (p_y/p_x)^σ.",
             {-s * up: "that's the small-change approximation."}, pct=True, dec=2)


@agen("A1.2", "a-min-cost")
def _(r):
    w, k, q = r.choice([4, 9, 16, 25]), r.choice([1, 4, 9]), r.choice([10, 25, 40, 60])
    c = 2 * math.sqrt(w * k) * q
    return E(f"q = √(L·K), wage {w}, capital cost {k}. Minimum cost of producing {q} units (€)?", c,
             f"2·√({w}·{k})·{q} = {c:g}.", "Unit cost is 2√(w·r).", {c / 2: "labour and capital each cost √(wr) per unit."})


@agen("A1.3", "a-optimal-price")
def _(r):
    c = r.choice([8, 12, 20, 30])
    if r.random() < 0.5:
        e = r.choice([1.5, 2, 3, 4, 5])
        return E(f"Unit cost €{c}, constant price elasticity −{e}. Optimal price (€)?", c * e / (e - 1),
                 f"{c}·{e}/({e} − 1) = {c * e / (e - 1):.2f}.", "p = c·|ε|/(|ε| − 1).", {c * (1 + 1 / e): "1/|ε| is the margin on price, not on cost."})
    q, d = r.choice([120, 200, 360]), r.choice([8, 10, 15, 20])
    return E(f"At today's optimal price a shop sells {q} units a week and would lose {d} units per extra euro. Unit cost €{c}. "
             "What is the price (€)?", c + q / d, f"{c} + {q}/{d} = {c + q / d:.2f}.", "Markup = quantity / units lost per euro.")


@agen("A1.4", "a-diversion")
def _(r):
    c, d, m = r.choice([10, 15, 25]), r.choice([0.2, 0.3, 0.4, 0.5]), r.choice([10, 20, 30])
    return E(f"Unit cost of A €{c}; {d:.0%} of the customers A loses buy your product B, with margin €{m}. "
             "Opportunity cost of selling one A (€)?", c + d * m, f"{c} + {d}·{m} = {c + d * m:g}.",
             "Add the margin on B that each sale of A puts at risk.", {c + m: "only the diverted share counts."})


@agen("A1.5", "a-screening")
def _(r):
    lo, gap, h = r.choice([8, 10, 12]), r.choice([2, 3, 4]), r.choice([0.2, 0.25, 0.4, 0.5])
    q = lo - h / (1 - h) * gap
    return E(f"High types value quality at {lo + gap} per unit, low types at {lo}; a share {h:.0%} is high; quality q costs q²/2. "
             "Optimal quality of the low version?", q, f"{lo} − {h}/{1 - h:g}·{gap} = {q:.3f}.",
             "q_L = θ_L − h/(1 − h)·(θ_H − θ_L).", {float(lo): "that's the efficient quality; the low version is degraded on purpose."})


@agen("A1.6", "a-littlewood")
def _(r):
    mu, sd = r.choice([(40, 10), (60, 15), (100, 20)])
    ratio, z = r.choice([(0.5, 0.0), (0.4, 0.2533), (0.3, 0.5244), (0.2, 0.8416), (0.1, 1.2816)])
    ph = r.choice([100, 200, 300])
    y = mu + z * sd
    return E(f"Late demand is N({mu}, {sd}²); late fare €{ph}, early fare €{ph * ratio:g}. Units to protect for late customers? "
             f"(upper tail {ratio:.0%} ↔ z = {z})", y, f"P(D > y) = {ratio}, y = {mu} + {z}·{sd} = {y:.1f}.",
             "P(D > y) = early fare / late fare.", {mu - z * sd: "use the upper tail: protect more when the early fare is low."} if z else {}, dec=2)


# ---------------------------------------------------------------- A2 strategy
@agen("A2.1", "a-price-equilibrium")
def _(r):
    a, b, d, c = r.choice([100, 120, 200]), r.choice([4, 5, 6]), r.choice([1, 2, 3]), r.choice([5, 10, 20])
    p = (a + b * c) / (2 * b - d)
    return E(f"Two symmetric firms have demand q₁ = {a} − {b}p₁ + {d}p₂ and unit cost €{c}. Nash equilibrium price (€)?", p,
             f"({a} + {b * c})/(2·{b} − {d}) = {p:.3f}.", "Best response, then impose p₁ = p₂.",
             {(a / (b - d) + c) / 2: "that's the price if both were set jointly.", (a + b * c) / (2 * b): "that ignores the rival's price."})


@agen("A2.2", "a-stackelberg")
def _(r):
    m = r.choice([36, 48, 60, 72, 96, 120])
    c = r.choice([6, 10, 20])
    return E(f"Market P = {m + c} − Q, unit cost €{c}. How much more does a Stackelberg leader earn than a Cournot firm (€)?",
             m * m / 72, f"m = {m}: m²/8 − m²/9 = {m * m / 72:g}.", "With m = a − c: leader m²/8, Cournot m²/9.",
             {m * m / 8: "that's the leader's whole profit."})


@agen("A2.3", "a-critical-delta")
def _(r):
    n = r.choice([20, 30, 40])
    c = n + r.choice([10, 20, 30])
    d = c + r.choice([15, 25, 40])
    v = (d - c) / (d - n)
    return E(f"Colluding pays {c} per period, deviating pays {d} once, and Nash play pays {n}. Critical discount factor?", v,
             f"({d} − {c})/({d} − {n}) = {v:.4f}.", "δ* = (D − C)/(D − N).", {(c - n) / (d - n): "the gain from deviating is D − C."})


@agen("A2.4", "a-separating")
def _(r):
    lo, gap, tl, th = r.choice([40, 50, 60]), r.choice([20, 30, 40]), r.choice([1, 1.5]), r.choice([2, 2.5, 4])
    e = tl * gap
    v = lo + gap - e / th
    return E(f"High types earn {lo + gap} and low types {lo} if identified. Education e costs e/{tl:g} to low types and e/{th:g} to high types. "
             "High types' net payoff in the cheapest separating equilibrium?", v, f"e* = {tl:g}·{gap} = {e:g}; {lo + gap} − {e:g}/{th:g} = {v:g}.",
             "The smallest e that low types won't imitate.", {float(lo + gap): "subtract the cost of the signal."})


@agen("A2.5", "a-incentive-rate")
def _(r):
    ra, k, s2 = r.choice([0.5, 1, 2, 3]), r.choice([1, 2]), r.choice([0.25, 0.5, 1, 2])
    b = 1 / (1 + ra * k * s2)
    return E(f"Linear contract: risk aversion {ra}, effort cost k = {k}, noise variance {s2}. Optimal commission rate?", b,
             f"1/(1 + {ra}·{k}·{s2}) = {b:.4f}.", "β* = 1/(1 + r·k·σ²).", {1.0: "that's only for a risk-neutral agent."})


@agen("A2.6", "a-nash-bargain")
def _(r):
    t, a, d1, d2 = r.choice([100, 200, 500]), r.choice([0.4, 0.5, 0.6]), r.choice([10, 20, 30]), r.choice([10, 20, 40])
    x = d1 + a * (t - d1 - d2)
    return E(f"Total {t} to share; your outside option is {d1}, theirs {d2}; your bargaining power is {a}. Your payoff?", x,
             f"{d1} + {a}·({t} − {d1} − {d2}) = {x:g}.", "Outside option plus your share of the surplus.",
             {a * t: "split the surplus, not the total."})


# ---------------------------------------------------------------- A3 auctions
@agen("A3.1", "a-bid-best-response")
def _(r):
    k, v, top = r.choice([1, 2, 3, 4]), r.choice([40, 60, 90, 120]), 200
    b = v * k / (k + 1)
    return E(f"You estimate that a bid b wins with probability (b/{top}){'^' + str(k) if k > 1 else ''}. Your value is {v}. Best bid in a pay-your-bid auction?",
             b, f"v − b = b/{k} ⇒ b = {k}/{k + 1}·{v} = {b:g}.", "v − b = H(b)/H'(b).", {float(v): "bidding your value leaves no surplus."})


@agen("A3.2", "a-optimal-reserve")
def _(r):
    top, v0 = r.choice([100, 200, 500, 1000]), r.choice([0, 20, 40, 60])
    return E(f"Values are uniform on [0, {top}]; the seller values the object at {v0}. Revenue-maximising reserve?", (top + v0) / 2,
             f"2r − {top} = {v0} ⇒ r = {(top + v0) / 2:g}.", "Virtual value 2v − v̄ equals the seller's value.",
             {float(v0): "the optimal reserve is above the seller's own value."})


@agen("A3.3", "a-winners-curse")
def _(r):
    n, m = r.choice([(2, 0.56), (3, 0.85), (5, 1.16), (10, 1.54), (20, 1.87)])
    s, sd = r.choice([40, 80, 120]), r.choice([5, 8, 10])
    return E(f"Common value; your unbiased estimate is {s}, error SD {sd}, {n} bidders (expected maximum of {n} standard normals: {m}). "
             "Estimate corrected for winning?", s - m * sd, f"{s} − {m}·{sd} = {s - m * sd:g}.", "The winner's estimate is too high by about m·σ.",
             {s + m * sd: "winning is bad news: correct downwards."})


@agen("A3.4", "a-vcg-slots")
def _(r):
    c1 = r.choice([100, 200, 300])
    c2 = int(c1 * r.choice([0.4, 0.5, 0.6]))
    v = sorted(r.sample(range(2, 13), 3), reverse=True)
    t = v[1] * c1 + v[2] * c2 - v[1] * c2
    return E(f"Ad slots with {c1} and {c2} clicks; values per click {v[0]}, {v[1]} and {v[2]}. VCG payment of the bidder in the top slot?", t,
             f"({v[1]}·{c1} + {v[2]}·{c2}) − {v[1]}·{c2} = {t}.", "Others' value without the bidder minus others' value with them.",
             {float(v[1] * c1): "that's the generalised second price."})


# ---------------------------------------------------------------- A4 causal
@agen("A4.1", "a-omitted-bias")
def _(r):
    b, b2, d = r.choice([1, 2, 3, 5]), r.choice([-4, -2, 2, 3]), r.choice([0.2, 0.5, 0.8])
    v = b + b2 * d
    return E(f"True model y = {b}x₁ {'+' if b2 > 0 else '−'} {abs(b2)}x₂ + u, and x₂ rises by {d} per unit of x₁. Slope of y on x₁ alone?", v,
             f"{b} + ({b2})({d}) = {v:g}.", "Short slope = β₁ + β₂·δ.", {b - b2 * d: "check the sign of the bias.", float(b): "that needs x₂ to be unrelated to x₁."})


@agen("A4.2", "a-design-effect")
def _(r):
    m, rho, t = r.choice([21, 51, 101, 201]), r.choice([0.01, 0.02, 0.05, 0.1]), r.choice([3, 4, 5])
    v = t / math.sqrt(1 + (m - 1) * rho)
    return E(f"Naive t-statistic {t}; {m} observations per cluster; within-cluster correlation {rho}. Corrected t?", v,
             f"design effect {1 + (m - 1) * rho:g}; {t}/√{1 + (m - 1) * rho:g} = {v:.3f}.", "Design effect 1 + (m − 1)ρ; divide t by its square root.",
             {t / (1 + (m - 1) * rho): "use the square root of the design effect."})


@agen("A4.3", "a-sample-size")
def _(r):
    p, d = r.choice([(0.05, 0.01), (0.1, 0.01), (0.1, 0.02), (0.2, 0.02), (0.02, 0.005)])
    n = 16 * p * (1 - p) / d ** 2
    return E(f"Baseline conversion {p:.0%}. Observations per group to detect +{100 * d:g} percentage points (rule 16σ²/Δ²)?", n,
             f"16·{p}·{1 - p:g}/{d}² = {n:,.0f}.", "σ² = p(1 − p).", {n / 2: "check the constant: 16 per group.", 16 * p / d ** 2: "the variance is p(1 − p)."}, dec=0)


@agen("A4.4", "a-wald")
def _(r):
    dp, slope, q0, p0 = r.choice([0.5, 1, 2]), -r.choice([10, 20, 30, 40]), r.choice([300, 500]), r.choice([4, 6, 8])
    return E(f"A supply shock raises price from €{p0} to €{p0 + dp:g}; sales go from {q0} to {q0 + slope * dp:g}. IV estimate of the demand slope?",
             slope, f"{slope * dp:g}/{dp:g} = {slope}.", "Effect on quantity divided by effect on price.",
             {slope * dp: "divide by the price change."} if dp != 1 else {1 / slope: "quantity over price, not the reverse."})


@agen("A4.5", "a-did")
def _(r):
    t0, c0, trend, eff = r.choice([80, 120, 200]), r.choice([60, 100, 150]), r.randint(-10, 15), r.choice([-12, -6, 5, 9, 14])
    return E(f"Treated: {t0} before, {t0 + trend + eff} after. Control: {c0} before, {c0 + trend} after. Difference-in-differences?", eff,
             f"({trend + eff}) − ({trend}) = {eff}.", "Change of the treated minus change of the control.",
             {float(trend + eff): "that's the before-after change.", float(t0 + trend + eff - c0 - trend): "that compares levels after."})


@agen("A4.6", "a-rd-jump")
def _(r):
    c, a, b, b2, j = r.choice([40, 50, 60, 70]), r.choice([5, 10, 20]), r.choice([0.3, 0.5, 0.8]), r.choice([0.2, 0.4, 0.6]), r.choice([2, 3, 5])
    a2 = a + b * c + j - b2 * c
    return E(f"Near a cut-off of {c}: below, Y = {a} + {b}·X; above, Y = {a2:g} + {b2}·X. Effect at the cut-off?", j,
             f"{a2 + b2 * c:g} − {a + b * c:g} = {j}.", "Evaluate both lines at the cut-off.", {a2 - a: "that's the gap at X = 0."})


@agen("A4.7", "a-mse")
def _(r):
    b, v, n = r.choice([1, 2, 3, 4]), r.choice([2, 5, 8]), r.choice([4, 10, 12])
    return E(f"A model has bias {b}, variance {v}, irreducible noise variance {n}. Expected squared error on new data?", b * b + v + n,
             f"{b}² + {v} + {n} = {b * b + v + n}.", "Bias² + variance + noise.", {float(b + v + n): "square the bias."})


# ---------------------------------------------------------------- A5 finance
@agen("A5.1", "a-certainty-equivalent")
def _(r):
    a, b = r.choice([(160, 40), (90, 40), (225, 100), (200, 50), (180, 80)])
    return E(f"Log utility. Certainty equivalent of ending with {a} or {b} with equal probability?", math.sqrt(a * b),
             f"√({a}·{b}) = {math.sqrt(a * b):g}.", "exp(E[ln W]): the geometric mean.", {(a + b) / 2: "that's the expected value."})


@agen("A5.1", "a-kelly")
def _(r):
    p, b = r.choice([(0.55, 1), (0.6, 1), (0.4, 2), (0.5, 1.5), (0.3, 3)])
    f = 100 * (p - (1 - p) / b)
    return E(f"A repeated bet wins €{b} per euro with probability {p} and otherwise loses the euro. Kelly fraction (%)?", f,
             f"{p} − {1 - p:g}/{b} = {f:.2f} %.", "f* = p − (1 − p)/b.", {100 * p: "subtract (1 − p)/b."}, pct=True, dec=2)


@agen("A5.2", "a-optimal-weight")
def _(r):
    m, s, g = r.choice([0.04, 0.05, 0.06]), r.choice([0.15, 0.2, 0.25]), r.choice([2, 3, 4, 5])
    w = 100 * m / (g * s * s)
    return E(f"Expected excess return {m:.0%}, SD {s:.0%}, risk aversion {g}. Optimal share in the risky asset (%)?", w,
             f"{m}/({g}·{s}²) = {w:.1f} %.", "w = (μ − r)/(γσ²).", {100 * m / (g * s): "divide by the variance, not the SD."}, pct=True, dec=2)


@agen("A5.3", "a-value-driver")
def _(r):
    n, g, roic, w = r.choice([10, 20, 50]), r.choice([0.02, 0.03, 0.04]), r.choice([0.08, 0.12, 0.16, 0.2]), r.choice([0.08, 0.09, 0.1])
    v = n * (1 - g / roic) / (w - g)
    return E(f"Next year's after-tax operating profit €{n}m, growth {g:.0%}, return on new capital {roic:.0%}, WACC {w:.0%}. Value (€m)?", v,
             f"{n}·(1 − {g}/{roic})/({w} − {g}) = {v:.2f}.", "Reinvest g/ROIC of the profit, then use the growing perpetuity.",
             {n / (w - g): "growth isn't free: subtract the reinvestment."}, dec=2)


@agen("A5.4", "a-binomial-call")
def _(r):
    s, u, d = r.choice([50, 80, 100]), r.choice([1.2, 1.25, 1.3]), r.choice([0.8, 0.9])
    k = s
    q = (1 - d) / (u - d)
    c = q * (s * u - k)
    return E(f"A share at €{s} will be €{s * u:g} or €{s * d:g}; interest is zero. Price of a call with strike €{k} (€)?", c,
             f"q = {q:.4f}; {q:.4f}·{s * u - k:g} = {c:.4f}.", "Risk-neutral probability, then expected payoff.",
             {(s * u - k) / 2: "that uses a 50 % probability instead of the risk-neutral one."})


@agen("A5.5", "a-option-to-wait")
def _(r):
    i, up, dn, p, rr = 100, r.choice([140, 150, 180]), r.choice([60, 80, 90]), r.choice([0.4, 0.5, 0.6]), r.choice([0.05, 0.1])
    v = p * (up - i) / (1 + rr)
    now = (p * up + (1 - p) * dn) / (1 + rr) - i
    return E(f"Investing costs {i}. Next year the project will be worth {up} (probability {p}) or {dn}; discount rate {rr:.0%}. "
             "Value of waiting and investing only if it's good?", v, f"{p}·{up - i}/{1 + rr:g} = {v:.3f} (investing now: {now:.2f}).",
             "In the bad case you don't invest.", {now: "that's the NPV of investing today."})


# ---------------------------------------------------------------- A6 dynamics
@agen("A6.1", "a-solow")
def _(r):
    if r.random() < 0.5:
        s, d = r.choice([(0.24, 0.06), (0.2, 0.05), (0.36, 0.04), (0.18, 0.08)])
        return E(f"y = k^(1/3), saving rate {s:.0%}, δ + n + g = {d:.0%}. Steady-state capital per worker?", (s / d) ** 1.5,
                 f"({s}/{d})^1.5 = {(s / d) ** 1.5:.3f}.", "k* = (s/(δ + n + g))^(1/(1 − α)).", {s / d: "raise it to 3/2."})
    y, k, l_ = r.choice([2, 2.5, 3, 4]), r.choice([1.5, 3, 4.5]), r.choice([0.3, 0.6, 1.2])
    a = y - k / 3 - 2 * l_ / 3
    return E(f"GDP grows {y} %, capital {k} %, labour {l_} %; capital share 1/3. Productivity growth (percentage points)?", a,
             f"{y} − {k / 3:g} − {2 * l_ / 3:g} = {a:.2f}.", "g_Y − α·g_K − (1 − α)·g_L.", {y - k - l_: "weight by the shares."}, dec=2)


@agen("A6.2", "a-smoothing")
def _(r):
    y1, y2, i = r.choice([20, 30, 40]), r.choice([42, 63, 84]), r.choice([0, 0.05])
    c = (y1 + y2 / (1 + i)) / (1 + 1 / (1 + i))
    return E(f"Income {y1} now and {y2} next period, interest rate {i:.0%}, consumption equal in both periods. Consumption per period?", c,
             f"({y1} + {y2}/{1 + i:g})/(1 + 1/{1 + i:g}) = {c:.3f}.", "Present value of income over the annuity factor.",
             {float(y1): "that's consuming only today's income."}, dec=3)
