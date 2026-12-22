"use strict";
/* Interactive charts for the Advanced section, in the format of WIDGETS in app.html.
   Loaded before the main script; helpers (f2, Phi, phi, rng, gauss, sv) are resolved
   when a chart is drawn. Default values match each lesson's worked example. */
const readout = (out, rows) => { out.innerHTML = rows.filter(Boolean).map(([k, v]) => `<span>${k} <b>${v}</b></span>`).join(""); };
const maxOf = (f, a, b, n = 600) => { let bx = a, by = -Infinity; for (let k = 0; k <= n; k++) { const x = a + ((b - a) * k) / n, y = f(x); if (y > by) { by = y; bx = x; } } return [bx, by]; };
const cloud = (p, pts, cls = "bard", r = 3) => { for (const [x, y] of pts) if (x >= p.o.x[0] && x <= p.o.x[1] && y >= p.o.y[0] && y <= p.o.y[1]) p.svg.append(sv("circle", { cx: p.sx(x), cy: p.sy(y), r, class: cls })); };
const seg = (p, x0, y0, x1, y1, cls) => p.path([[x0, y0], [x1, y1]], cls);
const under = (p, f, a, b, cls) => { if (b <= a) return; const pts = [[a, 0]]; for (let k = 0; k <= 80; k++) { const x = a + ((b - a) * k) / 80; pts.push([x, f(x)]); } pts.push([b, 0]); p.poly(pts, cls); };
const fitLine = (pts) => { const n = pts.length, mx = pts.reduce((a, q) => a + q[0], 0) / n, my = pts.reduce((a, q) => a + q[1], 0) / n; let sxy = 0, sxx = 0; for (const [x, y] of pts) { sxy += (x - mx) * (y - my); sxx += (x - mx) ** 2; } const b = sxy / sxx; return { a: my - b * mx, b }; };
const zOf = (prob) => { let lo = -6, hi = 6; for (let k = 0; k < 60; k++) { const m = (lo + hi) / 2; if (Phi(m) < prob) lo = m; else hi = m; } return lo; };

const ADV_WIDGETS = {
  "tangent": {
    title: "The derivative as a slope", caption: "Cost C(q) = 50 + 4q + q² (teal). Orange: the line through q and q + h. Shrink h and it becomes the tangent, whose slope is marginal cost.",
    controls: [["q", "Output q", 1, 16, 0.5, 10], ["h", "Step h", 0.05, 8, 0.05, 6]],
    plots: [{ x: [0, 25], y: [0, 700], xl: "Output q", yl: "Cost" }],
    draw(v, [p], out) {
      const C = (q) => 50 + 4 * q + q * q, s = (C(v.q + v.h) - C(v.q)) / v.h, mc = 4 + 2 * v.q;
      p.reset(); p.fn(C, "d"); p.fn((x) => C(v.q) + s * (x - v.q), "s", Math.max(0, v.q - 6), 25); p.dot(v.q, C(v.q), "q", { dy: 18 }); p.dot(v.q + v.h, C(v.q + v.h));
      readout(out, [["Slope through the two points", f2(s, 2)], ["Marginal cost 4 + 2q", f2(mc, 2)], ["Gap (equals h)", f2(s - mc, 2)], ["Average cost", f2(C(v.q) / v.q, 2)]]);
    },
  },
  "log-elasticity": {
    title: "Constant elasticity is a straight line in logs", caption: "Demand Q = 500·P^(−e). Left: levels. Right: logs, where the slope is the elasticity at every point.",
    controls: [["e", "Elasticity e (absolute)", 0.3, 3, 0.1, 1.6], ["P", "Price", 5, 60, 1, 25], ["d", "Price change %", -30, 30, 1, 3]],
    plots: [{ x: [4, 60], y: [0, 50], xl: "Price", yl: "Quantity" }, { x: [1.3, 4.2], y: [0, 6], xl: "ln price", yl: "ln quantity" }],
    draw(v, [p, l], out) {
      const Q = (x) => 500 * Math.pow(x, -v.e), P2 = v.P * (1 + v.d / 100);
      p.reset({ y: [0, Q(4) * 0.6] }); p.fn(Q, "d"); p.dot(v.P, Q(v.P), f2(Q(v.P), 2)); if (v.d) p.dot(P2, Q(P2));
      l.reset({ y: [Math.min(0, Math.log(Q(66))), 6.4] }); l.fn((x) => Math.log(500) - v.e * x, "d"); l.dot(Math.log(v.P), Math.log(Q(v.P)), `slope −${f2(v.e, 1)}`);
      readout(out, [["Quantity, approx.", f2(-v.e * v.d, 2) + "%"], ["Quantity, exact", f2(100 * (Math.pow(1 + v.d / 100, -v.e) - 1), 2) + "%"], ["Revenue, exact", f2(100 * (Math.pow(1 + v.d / 100, 1 - v.e) - 1), 2) + "%"]]);
    },
  },
  "contours": {
    title: "Profit as a landscape", caption: "Price and advertising from the worked example. Each curve joins choices with equal profit; the arrow is the gradient, straight uphill and at right angles to the curve.",
    controls: [["pr", "Price p", 16, 50, 0.5, 26], ["a", "Advertising a (€100)", 0, 14, 0.25, 3]],
    plots: [{ x: [14, 52], y: [0, 15], xl: "Price", yl: "Advertising (€100)" }],
    draw(v, [p], out) {
      const f = (x, a) => (x - 10) * (200 - 4 * x + 10 * a - a * a / 2) - 100 * a, S = f;
      let best = [0, 0, -1e9]; for (let x = 14; x <= 52; x += 0.1) for (let a = 0; a <= 15; a += 0.1) { const y = S(x, a); if (y > best[2]) best = [x, a, y]; }
      p.reset();
      for (const share of [0.97, 0.9, 0.8, 0.65, 0.45]) {
        const L = best[2] * share, pts = [];
        for (let k = 0; k <= 120; k++) { const t = (2 * Math.PI * k) / 120, dx = Math.cos(t) * 2.6, dy = Math.sin(t); let lo = 0, hi = 30; for (let m = 0; m < 40; m++) { const r = (lo + hi) / 2; if (S(best[0] + dx * r, best[1] + dy * r) > L) lo = r; else hi = r; } pts.push([best[0] + dx * lo, best[1] + dy * lo]); }
        let run = []; for (const q of pts) { if (q[0] >= 14 && q[0] <= 52 && q[1] >= 0 && q[1] <= 15) run.push(q); else { p.path(run, "d"); run = []; } } p.path(run, "d");
      }
      const gx = 200 - 4 * v.pr + 10 * v.a - v.a * v.a / 2 - 4 * (v.pr - 10), ga = (v.pr - 10) * (10 - v.a) - 100;
      const ux = gx * (p.sx(1) - p.sx(0)) ** -1, uy = ga * (p.sy(0) - p.sy(1)) ** -1, n = Math.hypot(ux, uy) || 1, len = Math.min(60, Math.hypot(gx, ga) / 2);
      const X = p.sx(v.pr), Y = p.sy(v.a); p.svg.append(sv("line", { x1: X, y1: Y, x2: X + (ux / n) * len, y2: Y - (uy / n) * len, class: "s" }));
      p.dot(best[0], best[1], "best", { dx: 8, dy: 16 }); p.dot(v.pr, v.a);
      readout(out, [["Profit", "€" + f2(S(v.pr, v.a), 0)], ["∂π/∂p", f2(gx, 1)], ["∂π/∂a", f2(ga, 1)], ["Best", `p ${f2(best[0], 1)}, a ${f2(best[1], 1)}, €${f2(best[2], 0)}`]]);
    },
  },
  "consumer-choice": {
    title: "Budget line and best choice", caption: "Utility x^a·y^(1−a). The best affordable point is where an indifference curve (teal) touches the budget line (orange). The other points on the line reach only lower curves.",
    controls: [["a", "Weight on x", 0.1, 0.9, 0.05, 0.5], ["px", "Price of x", 1, 8, 0.25, 2], ["py", "Price of y", 1, 8, 0.25, 3], ["m", "Income", 40, 200, 5, 120]],
    plots: [{ x: [0, 100], y: [0, 100], xl: "x", yl: "y" }],
    draw(v, [p], out) {
      const x = (v.a * v.m) / v.px, y = ((1 - v.a) * v.m) / v.py, U = Math.pow(x, v.a) * Math.pow(y, 1 - v.a), top = Math.max(v.m / v.px, v.m / v.py) * 1.1;
      p.reset({ x: [0, top], y: [0, top] }); const ic = (u) => (q) => Math.pow(u / Math.pow(q, v.a), 1 / (1 - v.a));
      p.poly([[0, 0], [0, v.m / v.py], [v.m / v.px, 0]], "fs"); seg(p, 0, v.m / v.py, v.m / v.px, 0, "s");
      for (const [k, c] of [[0.75, "dash"], [1, "d"], [1.25, "dash"]]) { const pts = []; for (let q = top / 300; q <= top; q += top / 300) { const w = ic(U * k)(q); if (w <= top) pts.push([q, w]); } p.path(pts, c); }
      p.dot(x, y, `(${f2(x, 1)}, ${f2(y, 1)})`);
      readout(out, [["Spent on x", f2(100 * v.a, 0) + "%"], ["MUx/px = MUy/py", f2((v.a * U) / x / v.px, 3)], ["Utility", f2(U, 2)]]);
    },
  },
  "envelope": {
    title: "The envelope theorem", caption: "Demand q = 100 − 2p. Teal: best profit at each unit cost, re-optimising the price. Orange: profit if the price stays at the optimum for the starting cost. They touch with the same slope, −q*.",
    controls: [["c", "Starting unit cost", 5, 45, 1, 20], ["dc", "Cost change", -10, 10, 0.5, 6]],
    plots: [{ x: [0, 50], y: [0, 1300], xl: "Unit cost", yl: "Profit" }],
    draw(v, [p], out) {
      const V = (c) => 2 * ((50 - c) / 2) ** 2, ps = (50 + v.c) / 2, qs = 100 - 2 * ps, fix = (c) => (ps - c) * qs, c2 = Math.max(0, Math.min(50, v.c + v.dc));
      p.reset(); p.fn(V, "d"); p.fn(fix, "s"); p.dot(v.c, V(v.c), f2(V(v.c), 0)); p.vline(c2, 0, 1300);
      readout(out, [["Slope at the start", f2(-qs, 1)], ["Envelope estimate", f2(-qs * (c2 - v.c), 1)], ["Exact change", f2(V(c2) - V(v.c), 1)], ["Gain from re-optimising", f2(V(c2) - fix(c2), 1)]]);
    },
  },
  "riemann": {
    title: "Area as many thin slices", caption: "Consumer surplus under P = 60/√q when Q = 36 units sell at €10. Each bar is one slice; more slices get closer to the exact integral, 360.",
    controls: [["n", "Number of slices", 2, 60, 1, 8]],
    plots: [{ x: [0, 40], y: [0, 60], xl: "Quantity", yl: "Price" }],
    draw(v, [p], out) {
      const P = (q) => 60 / Math.sqrt(q), w = 36 / v.n; let s = 0; p.reset();
      for (let k = 0; k < v.n; k++) { const y = P((k + 0.5) * w); s += (y - 10) * w; const top = Math.min(60, y); p.poly([[k * w, 10], [k * w, top], [(k + 0.93) * w, top], [(k + 0.93) * w, 10]], "fd"); }
      p.fn(P, "d", 1, 40); p.hline(10, 0, 36, "s"); p.vline(36, 0, 10);
      readout(out, [["Sum of the slices", f2(s, 1)], ["Exact integral", "360"], ["Error", f2(100 * (s / 360 - 1), 1) + "%"]]);
    },
  },
  "isoquant": {
    title: "Cheapest way to produce", caption: "Output √(L·K). Teal: every mix that produces q. Orange: the cheapest cost line that touches it. Change the wage and the mix slides along the curve.",
    controls: [["w", "Wage", 1, 25, 0.5, 9], ["r", "Capital cost", 1, 16, 0.5, 4], ["q", "Output q", 20, 80, 5, 60]],
    plots: [{ x: [0, 160], y: [0, 160], xl: "Labour L", yl: "Capital K" }],
    draw(v, [p], out) {
      const L = v.q * Math.sqrt(v.r / v.w), K = v.q * Math.sqrt(v.w / v.r), C = 2 * v.q * Math.sqrt(v.w * v.r), top = Math.max(160, 1.25 * Math.max(L, K));
      p.reset({ x: [0, top], y: [0, top] }); p.fn((l) => (v.q * v.q) / l, "d", (v.q * v.q) / top, top); const kTop = C / v.r;
      seg(p, Math.max(0, (C - v.r * top) / v.w), Math.min(top, kTop), Math.min(top, C / v.w), Math.max(0, (C - v.w * top) / v.r), "s"); p.dot(L, K, `L ${f2(L, 0)}, K ${f2(K, 0)}`);
      readout(out, [["Cost", "€" + f2(C, 0)], ["Cost per unit = marginal cost", "€" + f2(C / v.q, 2)], ["K/L", f2(K / L, 2)]]);
    },
  },
  "markup": {
    title: "Same data today, different best prices", caption: "Three demand curves with the same sales and slope at today's price of €20 (100 units). Profit with linear (teal), exponential (green) and constant-elasticity demand (orange).",
    controls: [["e", "Elasticity today (absolute)", 1.2, 5, 0.1, 2.5], ["c", "Unit cost", 2, 19, 0.5, 10]],
    plots: [{ x: [5, 60], y: [0, 1500], xl: "Price", yl: "Profit" }],
    draw(v, [p], out) {
      const b = (100 * v.e) / 20, D = [(x) => Math.max(0, 100 - b * (x - 20)), (x) => 100 * Math.exp((-v.e / 20) * (x - 20)), (x) => 100 * Math.pow(x / 20, -v.e)], pi = D.map((q) => (x) => (x - v.c) * q(x));
      const best = [(20 + 100 / b + v.c) / 2, v.c + 20 / v.e, (v.c * v.e) / (v.e - 1)], hi = Math.max(40, Math.min(120, best[2] * 1.4)), mx = Math.max(...best.map((x, k) => pi[k](Math.min(x, hi))));
      p.reset({ x: [Math.min(v.c, 15), hi], y: [0, mx * 1.25] }); pi.forEach((f, k) => p.fn(f, ["d", "g", "s"][k])); p.vline(20, 0, mx * 1.2); p.text(20, mx * 1.18, "today", { dx: 4 }); best.forEach((x, k) => x <= hi && p.dot(x, pi[k](x)));
      readout(out, [["Linear", "€" + f2(best[0], 2)], ["Exponential", "€" + f2(best[1], 2)], ["Constant elasticity", "€" + f2(best[2], 2)]]);
    },
  },
  "cannibal": {
    title: "Two products, one owner", caption: "Demand for each is 100 − 4·own price + d·other price, unit cost 10. Total profit when both carry the same price: orange marks prices chosen one by one, green the joint optimum.",
    controls: [["d", "Cross effect d (negative = complements)", -3, 3, 0.25, 2]],
    plots: [{ x: [0, 60], y: [0, 2000], xl: "Common price", yl: "Total profit" }],
    draw(v, [p], out) {
      const q = (x) => Math.max(0, 100 - (4 - v.d) * x), f = (x) => 2 * (x - 10) * q(x), sep = 140 / (8 - v.d), joint = (100 / (4 - v.d) + 10) / 2, hi = Math.min(100 / (4 - v.d), 110);
      p.reset({ x: [0, hi], y: [Math.min(0, f(0)) / 4, Math.max(50, f(joint) * 1.25)] }); p.fn(f, "d"); p.vline(sep, 0, f(sep), "s"); p.vline(joint, 0, f(joint), "g"); p.dot(sep, f(sep), "one by one", { anchor: "end", dx: -8 }); p.dot(joint, f(joint), "joint");
      readout(out, [["Diversion ratio", f2(v.d / 4, 2)], ["One by one", "€" + f2(sep, 2)], ["Joint", "€" + f2(joint, 2)], ["Extra profit", f2(f(joint) - f(sep), 0)]]);
    },
  },
  "screening": {
    title: "How bad should the basic version be?", caption: "Quality q costs q²/2; the premium quality is θH. Curve: total profit per customer for each basic quality. The dashed line is the efficient quality θL, and the best one lies below it.",
    controls: [["H", "High type θH", 7, 14, 0.5, 10], ["L", "Low type θL", 2, 7, 0.5, 6], ["h", "Share of high types", 0.05, 0.9, 0.05, 0.4]],
    plots: [{ x: [0, 8], y: [0, 50], xl: "Quality of the basic version", yl: "Profit per customer" }],
    draw(v, [p], out) {
      const f = (q) => v.h * ((v.H * v.H) / 2 - (v.H - v.L) * q) + (1 - v.h) * (v.L * q - q * q / 2), qL = Math.max(0, v.L - (v.h / (1 - v.h)) * (v.H - v.L)), top = f(qL);
      p.reset({ y: [Math.max(0, Math.min(f(0), f(8)) * 0.9), top * 1.06] }); p.fn(f, "g"); p.vline(v.L, 0, top); p.dot(qL, top, `best ${f2(qL, 2)}`);
      readout(out, [["Basic price", "€" + f2(v.L * qL, 2)], ["Premium price", "€" + f2(v.H * v.H - (v.H - v.L) * qL, 2)], ["Information rent", "€" + f2((v.H - v.L) * qL, 2)], qL ? null : ["", "drop the basic version"]]);
    },
  },
  "littlewood": {
    title: "How many rooms to protect", caption: "Late demand is normal. Curve: expected value of protecting one more room, late fare × P(demand is higher). Protect until it falls to the early fare (orange).",
    controls: [["mu", "Average late demand", 10, 90, 1, 40], ["sd", "SD of late demand", 2, 30, 1, 10], ["H", "Late fare", 100, 400, 5, 200], ["l", "Early fare", 10, 390, 5, 80]],
    plots: [{ x: [0, 100], y: [0, 400], xl: "Rooms already protected", yl: "€" }],
    draw(v, [p], out) {
      const lo = Math.min(v.l, v.H - 1), f = (y) => v.H * (1 - Phi((y - v.mu) / v.sd)), y = Math.max(0, Math.min(100, v.mu + v.sd * zOf(1 - lo / v.H)));
      p.reset({ y: [0, v.H * 1.1] }); p.fn(f, "d"); p.hline(lo, 0, 100, "s"); p.vline(y, 0, f(y)); p.dot(y, f(y), `protect ${f2(y, 1)}`);
      readout(out, [["P(late demand > protected)", f2(lo / v.H, 3)], ["Sell early, at most", f2(100 - y, 0) + " of 100"]]);
    },
  },
  "reaction-curves": {
    title: "Two firms reacting to each other", caption: "Demand 100 − b·own + d·rival. Teal: firm 1's best price for each price of firm 2. Orange: firm 2's. The dashed path shows the firms taking turns from p₂ = 5.",
    controls: [["b", "Own-price effect b", 3, 7, 0.25, 4], ["d", "Rival-price effect d", 0, 2.75, 0.25, 2], ["c1", "Unit cost, firm 1", 0, 25, 1, 10], ["c2", "Unit cost, firm 2", 0, 25, 1, 10]],
    plots: [{ x: [0, 50], y: [0, 50], xl: "Firm 1's price", yl: "Firm 2's price" }],
    draw(v, [p], out) {
      const k = v.d / (2 * v.b), a1 = (100 + v.b * v.c1) / (2 * v.b), a2 = (100 + v.b * v.c2) / (2 * v.b), p1 = (a1 + k * a2) / (1 - k * k), p2 = a2 + k * p1;
      p.reset(); seg(p, a1, 0, a1 + 50 * k, 50, "d"); seg(p, 0, a2, 50, a2 + 50 * k, "s"); let y = 5, path = []; for (let i = 0; i < 6; i++) { const x = a1 + k * y; path.push([x, y]); y = a2 + k * x; path.push([x, y]); } p.path(path, "dash"); p.dot(p1, p2, "equilibrium", { dy: 20 });
      const pr = (a, c, o) => (a - c) * Math.max(0, 100 - v.b * a + v.d * o); readout(out, [["Prices", `€${f2(p1, 2)} and €${f2(p2, 2)}`], ["Slope", f2(k, 3)], ["Profits", `${f2(pr(p1, v.c1, p2), 0)} and ${f2(pr(p2, v.c2, p1), 0)}`]]);
    },
  },
  "stackelberg": {
    title: "The value of moving first", caption: "Price = a − total output, m = a − cost. Teal: the leader's profit for each quantity, counting the follower's reaction. Compare it with the Cournot profit (dashed).",
    controls: [["m", "Market size m", 30, 120, 5, 90], ["q", "Leader's quantity", 0, 120, 1, 30]],
    plots: [{ x: [0, 90], y: [0, 1100], xl: "Leader's quantity", yl: "Leader's profit" }],
    draw(v, [p], out) {
      const f = (q) => ((v.m - q) * q) / 2, q = Math.min(v.q, v.m), top = (v.m * v.m) / 8; p.reset({ x: [0, v.m], y: [0, top * 1.2] }); p.fn(f, "d"); p.hline((v.m * v.m) / 9, 0, v.m); p.dot(v.m / 2, top, "best: m/2"); p.dot(q, f(q));
      readout(out, [["Follower produces", f2((v.m - q) / 2, 1)], ["Leader earns", f2(f(q), 0)], ["Follower earns", f2(((v.m - q) / 2) ** 2, 0)], ["Cournot, each", f2((v.m * v.m) / 9, 0)]]);
    },
  },
  "collusion": {
    title: "Cheat or cooperate?", caption: "n firms share a profit of 100 per period. Teal: value of cooperating forever. Orange: taking everything until it's detected, then zero. Cooperation holds to the right of the crossing.",
    controls: [["n", "Number of firms", 2, 12, 1, 3], ["k", "Periods until cheating is detected", 1, 6, 1, 1], ["d", "Discount factor δ", 0.05, 0.97, 0.01, 0.8]],
    plots: [{ x: [0, 0.97], y: [0, 700], xl: "Discount factor δ", yl: "Present value" }],
    draw(v, [p], out) {
      const C = (d) => 100 / v.n / (1 - d), D = (d) => (100 * (1 - Math.pow(d, v.k))) / (1 - d), crit = Math.pow(1 - 1 / v.n, 1 / v.k);
      p.reset({ y: [0, Math.max(200, v.k * 130)] }); p.fn(C, "d"); p.fn(D, "s"); if (crit < 0.97) p.dot(crit, C(crit), `δ* = ${f2(crit, 3)}`, { anchor: "end", dx: -8 }); p.vline(v.d, 0, 1e6);
      readout(out, [["Critical δ", f2(crit, 3)], ["Cooperate", f2(C(v.d), 0)], ["Cheat", f2(D(v.d), 0)], ["", C(v.d) >= D(v.d) ? "cooperation holds" : "someone cheats"]]);
    },
  },
  "signalling": {
    title: "When a signal separates", caption: "Net pay after signalling at level e: high type (teal), low type (orange). Dashed: what you get without the signal. It separates where low types lose from imitating and high types still gain (shaded).",
    controls: [["w", "Pay if believed high", 70, 140, 5, 100], ["tH", "High type's ease θH", 1, 4, 0.1, 2], ["tL", "Low type's ease θL", 0.5, 3, 0.1, 1], ["e", "Signal level e", 0, 200, 1, 40]],
    plots: [{ x: [0, 160], y: [0, 140], xl: "Signal level e", yl: "Net pay" }],
    draw(v, [p], out) {
      const lo = v.tL * (v.w - 60), hi = v.tH * (v.w - 60); p.reset({ x: [0, Math.max(120, Math.min(330, Math.max(lo, hi) * 1.2))] });
      if (hi > lo) p.poly([[lo, 0], [lo, 140], [hi, 140], [hi, 0]], "fg"); p.fn((e) => Math.max(0, v.w - e / v.tH), "d"); p.fn((e) => Math.max(0, v.w - e / v.tL), "s"); p.hline(60, 0, p.o.x[1]); const e = Math.min(v.e, p.o.x[1]); p.dot(e, v.w - e / v.tH); p.dot(e, v.w - e / v.tL);
      readout(out, [["Separating levels", hi > lo ? `${f2(lo, 0)} to ${f2(hi, 0)}` : "none"], ["High nets", f2(v.w - e / v.tH, 1)], ["Low would net", f2(v.w - e / v.tL, 1)], ["", hi > lo && e >= lo && e <= hi ? "separates" : e < lo ? "low types imitate" : "too expensive for high types"]]);
    },
  },
  "contract": {
    title: "How strong should incentives be?", caption: "Total surplus for each commission rate β. More noise, more risk aversion or costlier effort move the best rate to the left.",
    controls: [["r", "Risk aversion r", 0, 5, 0.1, 2], ["k", "Effort cost k", 0.5, 3, 0.1, 1], ["s", "Noise variance σ²", 0, 2, 0.05, 0.5]],
    plots: [{ x: [0, 1], y: [-0.2, 1], xl: "Commission rate β", yl: "Surplus" }],
    draw(v, [p], out) {
      const f = (b) => b / v.k - (b * b) / (2 * v.k) - (v.r * v.s * b * b) / 2, b = 1 / (1 + v.r * v.k * v.s); p.reset({ y: [Math.max(-1, Math.min(0, f(1))), f(b) * 1.3] }); p.hline(0, 0, 1); p.fn(f, "g"); p.dot(b, f(b), `β* = ${f2(b, 2)}`);
      readout(out, [["Effort", f2(b / v.k, 3)], ["Surplus", f2(f(b), 3)], ["Risk premium", f2((v.r * v.s * b * b) / 2, 3)], ["Surplus at β = 1", f2(f(1), 3)]]);
    },
  },
  "bargaining": {
    title: "Patience is power", caption: "Alternating offers over 100. Bars: what the first proposer (teal) and the other side (orange) get. With equal patience and fast offers it tends to 50–50.",
    controls: [["a", "Your discount factor", 0.5, 0.99, 0.01, 0.95], ["b", "Their discount factor", 0.5, 0.99, 0.01, 0.85]],
    plots: [{ x: [0, 2], y: [0, 100], xl: "First proposer · other side", yl: "Share of 100" }],
    draw(v, [p], out) {
      const x = (100 * (1 - v.b)) / (1 - v.a * v.b), y = (100 * (v.b * (1 - v.a))) / (1 - v.a * v.b); p.reset(); [[x, "bard"], [y, "bars"]].forEach(([s, c], k) => { p.bar(k + 0.2, k + 0.8, s, c); p.text(k + 0.5, s, f2(s, 1), { anchor: "middle", dy: s > 92 ? 16 : -6, cls: "lab" }); }); p.hline(50, 0, 2);
      readout(out, [["If you propose first", f2(x, 1)], ["If they propose first", f2(100 - (100 * (1 - v.a)) / (1 - v.a * v.b), 1)]]);
    },
  },
  "reserve-price": {
    title: "Revenue and the reserve price", caption: "Second-price auction, values uniform on [0, 1], seller's own value v₀. The best reserve stays put when bidders join; what it adds shrinks fast.",
    controls: [["n", "Bidders", 1, 12, 1, 2], ["v0", "Seller's value v₀", 0, 0.8, 0.05, 0], ["r", "Reserve", 0, 1, 0.01, 0.2]],
    plots: [{ x: [0, 1], y: [0, 1], xl: "Reserve price", yl: "Seller's expected payoff" }],
    draw(v, [p], out) {
      const n = v.n, f = (r) => { let s = v.v0 * Math.pow(r, n); const N = 200, h = (1 - r) / N; for (let k = 0; k < N; k++) { const x = r + (k + 0.5) * h; s += (2 * x - 1) * n * Math.pow(x, n - 1) * h; } return s; }, rs = (1 + v.v0) / 2;
      const lo = Math.min(f(0), f(1)) * 0.9; p.reset({ y: [Math.max(0, lo), f(rs) * 1.08] }); p.fn(f, "g", 0, 1, 60); p.dot(rs, f(rs), `best ${f2(rs, 2)}`); p.dot(v.r, f(v.r));
      readout(out, [["At your reserve", f2(f(v.r), 4)], ["Without a reserve", f2(f(0), 4)], ["Best", f2(f(rs), 4)], ["One more bidder, no reserve", f2(n / (n + 2), 4)]]);
    },
  },
  "winners-curse": {
    title: "The winner is the biggest optimist", caption: "2,000 simulated auctions for something worth 100. Grey: all estimates. Orange: the highest estimate, which is the winner's if everyone bids their estimate.",
    controls: [["n", "Bidders", 2, 30, 1, 10], ["s", "Error SD", 2, 25, 1, 10]],
    plots: [{ x: [40, 180], y: [0, 0.1], xl: "Estimate", yl: "Density" }],
    draw(v, [p], out) {
      const r = rng(5), B = 35, w = 4, bins = new Array(B).fill(0); let sum = 0;
      for (let i = 0; i < 2000; i++) { let m = -1e9; for (let k = 0; k < v.n; k++) m = Math.max(m, 100 + v.s * gauss(r)); sum += m; const b = Math.floor((m - 40) / w); if (b >= 0 && b < B) bins[b]++; }
      const d = bins.map((c) => c / 2000 / w), f = (x) => phi((x - 100) / v.s) / v.s; p.reset({ y: [0, Math.max(...d, f(100)) * 1.1] }); under(p, f, 40, 180, "fk"); d.forEach((y, k) => p.bar(40 + k * w, 40 + (k + 1) * w - 0.4, y, "bars")); p.fn(f, "k"); p.vline(100, 0, 1, "d"); p.text(100, p.o.y[1] * 0.97, "true value", { dx: -6, anchor: "end", cls: "lab" });
      readout(out, [["Winner's average estimate", f2(sum / 2000, 1)], ["Average overpayment", f2(sum / 2000 - 100, 1)], ["In error SDs", f2((sum / 2000 - 100) / v.s, 2)]]);
    },
  },
  "vcg": {
    title: "Paying for the harm you cause", caption: "Two ad slots, three advertisers. Bars: value of the slot (teal), VCG payment (orange) and payment under generalised second price (grey).",
    controls: [["a", "A's value per click", 0, 15, 0.5, 10], ["b", "B's value per click", 0, 15, 0.5, 7], ["c", "C's value per click", 0, 15, 0.5, 4], ["k2", "Clicks in slot 2 (slot 1 has 100)", 0, 100, 5, 60]],
    plots: [{ x: [0, 2], y: [0, 1000], xl: "Slot 1 · slot 2", yl: "€" }],
    draw(v, [p], out) {
      const s = [["A", v.a], ["B", v.b], ["C", v.c]].sort((x, y) => y[1] - x[1]), k = [100, v.k2], val = [k[0] * s[0][1], k[1] * s[1][1]], t2 = k[1] * s[2][1], t1 = (k[0] - k[1]) * s[1][1] + t2, g = [k[0] * s[1][1], k[1] * s[2][1]];
      p.reset({ y: [0, Math.max(100, val[0], val[1]) * 1.15] }); [t1, t2].forEach((t, i) => { p.bar(i + 0.1, i + 0.36, val[i], "bard"); p.bar(i + 0.38, i + 0.62, t, "bars"); p.bar(i + 0.64, i + 0.9, g[i], "fk"); p.text(i + 0.5, Math.max(val[i], g[i]), s[i][0], { anchor: "middle", dy: -6, cls: "lab" }); });
      readout(out, [["Slot 1", `${s[0][0]} pays ${f2(t1, 0)}`], ["Slot 2", `${s[1][0]} pays ${f2(t2, 0)}`], ["Second-price version", `${f2(g[0], 0)} and ${f2(g[1], 0)}`]]);
    },
  },
  "ovb": {
    title: "Omitted variable bias", caption: "The true effect of x on y is 1. A hidden z also moves y. Teal: the true effect. Orange: the line fitted without z. Dot colour shows high or low z.",
    controls: [["b", "Effect of hidden z on y", -3, 3, 0.25, 2], ["r", "Correlation of x and z", -0.95, 0.95, 0.05, 0.6]],
    plots: [{ x: [-3, 3], y: [-7, 7], xl: "x", yl: "y" }],
    draw(v, [p], out) {
      const g = rng(31), hi = [], lo = []; for (let i = 0; i < 260; i++) { const x = gauss(g), z = v.r * x + Math.sqrt(1 - v.r * v.r) * gauss(g); (z > 0 ? hi : lo).push([x, x + v.b * z + 0.6 * gauss(g)]); }
      const f = fitLine([...hi, ...lo]); p.reset(); cloud(p, hi, "bars"); cloud(p, lo, "fk", 3.4); p.fn((x) => x, "d"); p.fn((x) => f.a + f.b * x, "s");
      readout(out, [["True effect", "1"], ["Predicted: 1 + β·δ", f2(1 + v.b * v.r, 2)], ["Fitted in this sample", f2(f.b, 2)]]);
    },
  },
  "cluster": {
    title: "How many observations do you really have?", caption: "Effective sample size as you add customers per shop. With any correlation inside a shop the curve flattens at shops ÷ ρ, however many customers you add.",
    controls: [["g", "Shops", 5, 100, 1, 20], ["m", "Customers per shop", 1, 1000, 1, 500], ["rho", "Correlation within a shop", 0, 0.2, 0.005, 0.02]],
    plots: [{ x: [0, 1000], y: [0, 2000], xl: "Customers per shop", yl: "Effective observations" }],
    draw(v, [p], out) {
      const f = (m) => (v.g * m) / (1 + (m - 1) * v.rho), de = 1 + (v.m - 1) * v.rho; p.reset({ y: [0, f(1000) * 1.2] }); p.fn(f, "d", 1, 1000); if (v.rho) p.hline(v.g / v.rho, 0, 1000); p.dot(v.m, f(v.m), f2(f(v.m), 0), { dy: 20 });
      readout(out, [["Raw observations", f2(v.g * v.m, 0)], ["Design effect", f2(de, 2)], ["Standard errors ×", f2(Math.sqrt(de), 2)], ["A naive t of 4 becomes", f2(4 / Math.sqrt(de), 2)]]);
    },
  },
  "power": {
    title: "Power", caption: "Grey: estimates if there's no effect. Teal: estimates if the effect is real. The shaded part passes the 5 % test (orange line): that share is the power.",
    controls: [["d", "True effect (in SDs)", 0, 1, 0.01, 0.2], ["n", "Observations per group", 10, 1500, 10, 400]],
    plots: [{ x: [-0.6, 1.2], y: [0, 6], xl: "Estimated effect", yl: "Density" }],
    draw(v, [p], out) {
      const se = Math.sqrt(2 / v.n), c = 1.96 * se, f0 = (x) => phi(x / se) / se, f1 = (x) => phi((x - v.d) / se) / se, pw = 1 - Phi((c - v.d) / se) + Phi((-c - v.d) / se), lo = Math.min(-0.15, -3.5 * se), hi = v.d + Math.max(0.15, 3.5 * se);
      p.reset({ x: [lo, hi], y: [0, 0.44 / se] }); under(p, f1, Math.min(c, hi), hi, "fd"); p.fn(f0, "dash", lo, hi, 240); p.fn(f1, "d", lo, hi, 240); p.vline(c, 0, 1e9, "s");
      const right = 1 - Phi((c - v.d) / se), ex = v.d + (se * phi((c - v.d) / se)) / right;
      readout(out, [["Power", f2(100 * pw, 1) + "%"], ["Needed for 80% (16σ²/Δ²)", v.d ? f2(16 / (v.d * v.d), 0) : "∞"], v.d ? ["A significant estimate exaggerates by", f2(ex / v.d, 2) + "×"] : null]);
    },
  },
  "iv": {
    title: "Finding demand with a supply shock", caption: "Each dot is one week's price and quantity. True demand: 200 − 20·price. Dashed: ordinary regression. Orange: the line through the averages of normal and frost weeks, which is the IV estimate.",
    controls: [["sd", "Size of demand shocks", 0, 40, 2, 20], ["f", "Frost raises price by", 0.2, 4, 0.2, 2]],
    plots: [{ x: [0, 12], y: [0, 200], xl: "Price", yl: "Quantity" }],
    draw(v, [p], out) {
      const g = rng(17), N = [], F = []; for (let i = 0; i < 240; i++) { const fr = i % 2, d = v.sd * gauss(g), s = 6 * gauss(g), P = (200 + d - 20 + s) / 40 + fr * v.f; (fr ? F : N).push([P, 200 + d - 20 * P]); }
      const av = (A) => [0, 1].map((k) => A.reduce((a, q) => a + q[k], 0) / A.length), n = av(N), f = av(F), iv = (f[1] - n[1]) / (f[0] - n[0]), ols = fitLine([...N, ...F]);
      p.reset(); cloud(p, N, "bard"); cloud(p, F, "bars"); p.fn((x) => ols.a + ols.b * x, "dash"); p.fn((x) => n[1] + iv * (x - n[0]), "s"); p.dot(n[0], n[1], "normal weeks", { dx: 0, dy: -v.sd * 1.4 - 22 }); p.dot(f[0], f[1], "frost weeks", { dx: 0, dy: v.sd * 1.4 + 34 });
      readout(out, [["True slope", "−20"], ["Ordinary regression", f2(ols.b, 1)], ["IV estimate", f2(iv, 1)]]);
    },
  },
  "did": {
    title: "Difference-in-differences", caption: "Treatment starts at period 5. Teal: treated group. Orange: control group. Dashed: where the treated group would have gone on the control's trend. Break the parallel trends and see the bias.",
    controls: [["e", "True effect", -15, 15, 1, 8], ["t", "Common trend per period", -3, 3, 0.25, 1], ["x", "Extra trend of the treated", -2, 2, 0.25, 0]],
    plots: [{ x: [0, 10], y: [0, 100], xl: "Period", yl: "Outcome" }],
    draw(v, [p], out) {
      const C = (t) => 35 + v.t * t, T0 = (t) => 52 + (v.t + v.x) * t, T = (t) => T0(t) + (t >= 5 ? v.e : 0), P = [0, 1, 2, 3, 4], Q = [5, 6, 7, 8, 9, 10], m = (f, A) => A.reduce((a, t) => a + f(t), 0) / A.length;
      p.reset(); p.path([...P, ...Q].map((t) => [t, C(t)]), "s"); p.path(P.map((t) => [t, T(t)]), "d"); p.path(Q.map((t) => [t, T(t)]), "d"); const gap = m(T0, P) - m(C, P); p.path(Q.map((t) => [t, C(t) + gap]), "dash"); p.vline(4.5, 0, 100, "k");
      const est = m(T, Q) - m(T, P) - (m(C, Q) - m(C, P)); readout(out, [["Before-after change", f2(m(T, Q) - m(T, P), 2)], ["Control's change", f2(m(C, Q) - m(C, P), 2)], ["Estimate", f2(est, 2)], ["Bias", f2(est - v.e, 2)]]);
    },
  },
  "rd": {
    title: "Regression discontinuity", caption: "Treatment goes to everyone at 70 or above. The lines use only the points inside the bandwidth. Widen it and curvature gets mistaken for a jump; narrow it and noise takes over.",
    controls: [["j", "True jump", 0, 12, 0.5, 5], ["w", "Bandwidth", 3, 40, 1, 12], ["c", "Curvature", 0, 3, 0.25, 1.5], ["seed", "New sample", 1, 20, 1, 1]],
    plots: [{ x: [30, 100], y: [0, 70], xl: "Score", yl: "Outcome" }],
    draw(v, [p], out) {
      const g = rng(41 * v.seed), A = [], B = []; for (let i = 0; i < 300; i++) { const x = 30 + 70 * g(), u = (x - 70) / 10, y = 30 + 3 * u + v.c * u * u * (u > 0 ? 1 : 0.4) + (x >= 70 ? v.j : 0) + 2.5 * gauss(g); (x >= 70 ? B : A).push([x, y]); }
      const near = (S) => S.filter((q) => Math.abs(q[0] - 70) <= v.w), a = near(A), b = near(B), fa = fitLine(a), fb = fitLine(b); p.reset(); cloud(p, [...A, ...B], "fk"); cloud(p, a, "bard"); cloud(p, b, "bars");
      p.vline(70, 0, 70, "dash"); p.fn((x) => fa.a + fa.b * x, "d", 70 - v.w, 70); p.fn((x) => fb.a + fb.b * x, "s", 70, Math.min(100, 70 + v.w)); const est = fb.a + fb.b * 70 - fa.a - fa.b * 70;
      readout(out, [["True jump", f2(v.j, 1)], ["Estimate", f2(est, 2)], ["Points used", a.length + b.length]]);
    },
  },
  "overfit": {
    title: "Fitting the noise", caption: "Left: 14 training points, the truth (dashed) and a polynomial of the chosen degree. Right: average error on the training points (teal) and on new data (orange).",
    controls: [["d", "Polynomial degree", 0, 10, 1, 3], ["s", "Noise", 0.1, 0.8, 0.05, 0.35], ["seed", "New sample", 1, 20, 1, 3]],
    plots: [{ x: [0, 1], y: [-2, 2], xl: "x", yl: "y" }, { x: [0, 10], y: [0, 1], xl: "Degree", yl: "Error (RMSE)" }],
    draw(v, [p, q], out) {
      const g = rng(71 * v.seed), T = (x) => 1.2 * Math.sin(5.2 * x), X = Array.from({ length: 14 }, (_, k) => (k + 0.2 + 0.6 * g()) / 14), Y = X.map((x) => T(x) + v.s * gauss(g)), nx = Array.from({ length: 200 }, (_, k) => 0.02 + (0.96 * k) / 199), ny = nx.map((x) => T(x) + v.s * gauss(g));
      const basis = (x, d) => { const u = 2 * x - 1, r = [1, u]; for (let k = 2; k <= d; k++) r.push(2 * u * r[k - 1] - r[k - 2]); return r.slice(0, d + 1); };
      const fit = (d) => { const n = d + 1, M = Array.from({ length: n }, () => new Array(n + 1).fill(0)); X.forEach((x, i) => { const b = basis(x, d); for (let r = 0; r < n; r++) { for (let c = 0; c < n; c++) M[r][c] += b[r] * b[c]; M[r][n] += b[r] * Y[i]; } });
        for (let c = 0; c < n; c++) { let m = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[m][c])) m = r; [M[c], M[m]] = [M[m], M[c]]; for (let r = 0; r < n; r++) if (r !== c) { const k = M[r][c] / M[c][c]; for (let j = c; j <= n; j++) M[r][j] -= k * M[c][j]; } }
        const w = M.map((r, i) => r[n] / r[i]); return (x) => basis(x, d).reduce((a, b, i) => a + b * w[i], 0); };
      const rmse = (f, A, B) => Math.sqrt(A.reduce((a, x, i) => a + (f(x) - B[i]) ** 2, 0) / A.length), all = Array.from({ length: 11 }, (_, d) => { const f = fit(d); return [f, rmse(f, X, Y), rmse(f, nx, ny)]; }), best = all.reduce((b, e, d) => (e[2] < all[b][2] ? d : b), 0);
      p.reset(); p.fn(T, "dash"); p.fn(all[v.d][0], "s", 0.02, 0.98, 200); cloud(p, X.map((x, i) => [x, Y[i]]), "bard", 4); const top = Math.min(3, Math.max(all[0][2], all[v.d][2]) * 1.2); q.reset({ y: [0, top] }); q.path(all.map((e, d) => [d, e[1]]), "d"); q.path(all.map((e, d) => [d, e[2]]), "s"); q.dot(v.d, all[v.d][2]);
      readout(out, [["Training error", f2(all[v.d][1], 3)], ["Error on new data", f2(all[v.d][2], 3)], ["Lowest on new data", "degree " + best]]);
    },
  },
  "risk-utility": {
    title: "The price of a risk", caption: "Even chance of wealth 100 ± the bet, with relative risk aversion γ. The dashed line joins the two outcomes; its middle is expected utility. Read across to the curve to find the sure amount worth the same.",
    controls: [["s", "Size of the bet", 0, 90, 1, 50], ["g", "Risk aversion γ", 0, 6, 0.25, 1]],
    plots: [{ x: [0, 200], y: [0, 1], xl: "Wealth", yl: "Utility (rescaled)" }],
    draw(v, [p], out) {
      const u = (w) => (Math.abs(v.g - 1) < 1e-9 ? Math.log(w) : Math.pow(w, 1 - v.g) / (1 - v.g)), inv = (y) => (Math.abs(v.g - 1) < 1e-9 ? Math.exp(y) : Math.pow(y * (1 - v.g), 1 / (1 - v.g))), a = 100 - v.s, b = 100 + v.s, eu = (u(a) + u(b)) / 2, ce = inv(eu), L = Math.max(4, a * 0.8), lo = u(L), hi = u(200), R = (y) => (y - lo) / (hi - lo);
      p.reset({ x: [Math.max(0, L - 5), 200] }); p.fn((w) => R(u(w)), "d", L, 200, 200); seg(p, a, R(u(a)), b, R(u(b)), "dash"); p.hline(R(eu), ce, 100, "s"); p.dot(100, R(eu)); p.dot(ce, R(eu), `worth ${f2(ce, 1)}`, { anchor: "end", dx: -8 });
      readout(out, [["Expected wealth", "100"], ["Certainty equivalent", f2(ce, 2)], ["Risk premium", f2(100 - ce, 2)], ["Approximation ½·γ/w·σ²", f2((v.g * v.s * v.s) / 200, 2)]]);
    },
  },
  "tangency": {
    title: "Everyone holds the same risky mix", caption: "Share A (return 7 %, SD 15 %) and share B (11 %, SD 25 %). Teal: every mix. Orange: the steepest line from the safe rate. Your risk aversion only chooses where you stand on that line.",
    controls: [["rf", "Safe rate %", 0, 5, 0.25, 2], ["rho", "Correlation", -0.8, 0.95, 0.05, 0.2], ["g", "Risk aversion γ", 1, 12, 0.5, 4]],
    plots: [{ x: [0, 40], y: [0, 18], xl: "Risk (SD) %", yl: "Expected return %" }],
    draw(v, [p], out) {
      const P = (w) => [Math.sqrt(Math.max(1e-9, w * w * 225 + (1 - w) ** 2 * 625 + 2 * w * (1 - w) * v.rho * 375)), 7 * w + 11 * (1 - w)], [w, sh] = maxOf((x) => (P(x)[1] - v.rf) / P(x)[0], 0, 1), T = P(w), y = (T[1] - v.rf) / 100 / (v.g * (T[0] / 100) ** 2);
      const pts = []; for (let k = 0; k <= 100; k++) pts.push(P(k / 100)); p.reset(); p.path(pts, "d"); p.fn((x) => v.rf + sh * x, "s", 0, Math.min(40, (18 - v.rf) / sh)); p.dot(T[0], T[1], "tangency", { dy: 22, dx: 10 }); if (y * T[0] < 40 && v.rf + sh * y * T[0] < 18) p.dot(y * T[0], v.rf + y * (T[1] - v.rf), "you", { anchor: "end", dx: -8 });
      readout(out, [["Risky mix", `${f2(100 * w, 0)}% A, ${f2(100 - 100 * w, 0)}% B`], ["Sharpe ratio", f2(sh, 3)], ["You put in it", f2(100 * y, 0) + "%" + (y > 1 ? " (borrowing)" : "")]]);
    },
  },
  "dcf": {
    title: "Where the value comes from", caption: "Cash flows of 10, 12 and 14, then growing forever. Bars: present value of each piece. Move the rate by one point and watch the terminal value.",
    controls: [["w", "WACC %", 5, 15, 0.25, 9], ["g", "Growth after year 3 %", -2, 4, 0.25, 2]],
    plots: [{ x: [0, 4], y: [0, 200], xl: "Year 1 · 2 · 3 · all later years", yl: "Present value" }],
    draw(v, [p], out) {
      const w = v.w / 100, g = v.g / 100, a = [10 / (1 + w), 12 / (1 + w) ** 2, 14 / (1 + w) ** 3], tv = (14 * (1 + g)) / (w - g) / (1 + w) ** 3, all = [...a, tv], V = all.reduce((x, y) => x + y); p.reset({ y: [0, Math.max(...all) * 1.15] }); all.forEach((x, k) => { p.bar(k + 0.15, k + 0.85, x, k < 3 ? "bard" : "bars"); p.text(k + 0.5, x, f2(x, 1), { anchor: "middle", dy: -6, cls: "lab" }); });
      const w2 = w + 0.01, V2 = 10 / (1 + w2) + 12 / (1 + w2) ** 2 + 14 / (1 + w2) ** 3 + (14 * (1 + g)) / (w2 - g) / (1 + w2) ** 3; readout(out, [["Value", f2(V, 1)], ["Terminal share", f2((100 * tv) / V, 0) + "%"], ["If WACC is 1 point higher", f2(100 * (V2 / V - 1), 1) + "%"]]);
    },
  },
  "option": {
    title: "Option value before and at expiry", caption: "Black–Scholes with zero interest. Orange: the payoff at expiry. Teal: the price today. The gap is the value of uncertainty, largest near the strike.",
    controls: [["S", "Share price", 50, 150, 1, 100], ["K", "Strike", 60, 140, 1, 100], ["v", "Volatility %", 1, 80, 1, 20], ["T", "Years to expiry", 0.05, 3, 0.05, 1], ["put", "0 = call · 1 = put", 0, 1, 1, 0]],
    plots: [{ x: [50, 150], y: [0, 60], xl: "Share price today", yl: "Option value" }],
    draw(v, [p], out) {
      const sg = (v.v / 100) * Math.sqrt(v.T), call = (S) => { const d = Math.log(S / v.K) / sg + sg / 2; return S * Phi(d) - v.K * Phi(d - sg); }, f = (S) => (v.put ? call(S) - S + v.K : call(S)), pay = (S) => Math.max(0, v.put ? v.K - S : S - v.K);
      p.reset({ y: [0, Math.max(f(50), f(150)) * 1.05] }); p.fn(pay, "s"); p.fn(f, "d"); p.dot(v.S, f(v.S), f2(f(v.S), 2), { anchor: "end", dx: -8 }); const d1 = Math.log(v.S / v.K) / sg + sg / 2;
      readout(out, [["Price", "€" + f2(f(v.S), 2)], ["If exercised now", "€" + f2(pay(v.S), 2)], ["Shares to replicate it (Δ)", f2(Phi(d1) - v.put, 3)]]);
    },
  },
  "stopping": {
    title: "The falling reservation price", caption: "One offer per month, uniform between 100 and 200 (thousand); refused offers are gone. Bars: lowest offer worth accepting with that many months left, counting the current one.",
    controls: [["n", "Months left", 1, 24, 1, 6], ["c", "Cost of each extra month (thousand)", 0, 20, 0.5, 0]],
    plots: [{ x: [0.5, 6.5], y: [90, 200], xl: "Months left", yl: "Lowest acceptable offer (k)" }],
    draw(v, [p], out) {
      const V = [0], R = [0]; for (let k = 1; k <= v.n; k++) { const r = k === 1 ? 0 : Math.max(0, Math.min(1, V[k - 1] - v.c / 100)); R.push(r); V.push((1 + r * r) / 2); }
      p.reset({ x: [0.5, v.n + 0.5] }); for (let k = 1; k <= v.n; k++) p.bar(k - 0.35 + 0, k + 0.35, 100 + 100 * R[k], k === v.n ? "bard" : "fd");
      readout(out, [["Accept now from", f2(100 + 100 * R[v.n], 1) + "k"], ["Expected result", f2(100 + 100 * V[v.n], 1) + "k"], ["In the last month", "accept anything"]]);
    },
  },
  "solow": {
    title: "The Solow diagram", caption: "Teal: investment s·A·k^(1/3). Orange: what's needed just to keep k constant. Capital grows left of the crossing and shrinks right of it. On the right, income over time starting from k₀.",
    controls: [["s", "Saving rate %", 5, 60, 1, 24], ["d", "δ + n %", 3, 15, 0.5, 6], ["A", "Productivity A", 0.5, 2, 0.05, 1], ["k0", "Starting capital k₀", 0.5, 20, 0.5, 2]],
    plots: [{ x: [0, 20], y: [0, 1], xl: "Capital per worker k", yl: "Investment, dilution" }, { x: [0, 80], y: [0, 3], xl: "Years", yl: "Income per worker" }],
    draw(v, [p, q], out) {
      const s = v.s / 100, d = v.d / 100, y = (k) => v.A * Math.cbrt(k), ks = Math.pow((s * v.A) / d, 1.5), hi = Math.max(5, Math.min(300, ks * 1.6), v.k0 * 1.1); p.reset({ x: [0, hi], y: [0, Math.max(s * y(hi), d * hi) * 1.05] }); p.fn((k) => s * y(k), "d", 0, hi, 200); p.fn((k) => d * k, "s"); if (ks <= hi) p.dot(ks, d * ks, `k* = ${f2(ks, 1)}`, { dy: 20 }); p.vline(v.k0, 0, s * y(v.k0));
      let k = v.k0; const path = []; for (let t = 0; t <= 80; t++) { path.push([t, y(k)]); k += s * y(k) - d * k; } q.reset({ y: [0, Math.max(y(ks), y(v.k0)) * 1.2] }); q.path(path, "g"); q.hline(y(ks), 0, 80);
      readout(out, [["Steady-state income", f2(y(ks), 2)], ["Consumption", f2((1 - s) * y(ks), 2)], ["Income after 20 years", f2(path[20][1], 2)], ["Golden-rule saving", "33%"]]);
    },
  },
  "euler": {
    title: "Consumption now or later", caption: "Orange: everything your lifetime income allows. Teal: the best choice given patience β and risk aversion γ. The square marks simply consuming your income.",
    controls: [["y1", "Income now", 5, 80, 1, 20], ["y2", "Income later", 5, 100, 1, 63], ["r", "Interest rate %", 0, 15, 0.5, 5], ["b", "Patience β", 0.7, 1, 0.01, 0.95], ["g", "γ", 0.5, 6, 0.25, 1], ["lim", "Can't borrow (1 = on)", 0, 1, 1, 0]],
    plots: [{ x: [0, 100], y: [0, 120], xl: "Consumption now", yl: "Consumption later" }],
    draw(v, [p], out) {
      const R = 1 + v.r / 100, W = v.y1 + v.y2 / R, G = Math.pow(v.b * R, 1 / v.g); let c1 = W / (1 + G / R); if (v.lim) c1 = Math.min(c1, v.y1); const c2 = (W - c1) * R, u = (c) => (Math.abs(v.g - 1) < 1e-9 ? Math.log(c) : Math.pow(c, 1 - v.g) / (1 - v.g)), U = u(c1) + v.b * u(c2);
      p.reset({ x: [0, W * 1.05], y: [0, W * R * 1.05] }); seg(p, v.lim ? v.y1 : W, v.lim ? v.y2 : 0, 0, W * R, "s"); if (v.lim) p.vline(v.y1, 0, v.y2, "s");
      const pts = []; for (let k = 1; k <= 300; k++) { const c = (W * k) / 300, t = (U - u(c)) / v.b, x = Math.abs(v.g - 1) < 1e-9 ? Math.exp(t) : (1 - v.g) * t > 0 ? Math.pow((1 - v.g) * t, 1 / (1 - v.g)) : NaN; if (isFinite(x) && x <= W * R * 1.05) pts.push([c, x]); } p.path(pts, "d");
      p.svg.append(sv("rect", { x: p.sx(v.y1) - 5, y: p.sy(v.y2) - 5, width: 10, height: 10, class: "bars" })); p.dot(c1, c2, `(${f2(c1, 1)}, ${f2(c2, 1)})`);
      readout(out, [["Saves now", f2(v.y1 - c1, 1)], ["Consumption growth", f2(100 * (c2 / c1 - 1), 1) + "%"], ["Lifetime wealth", f2(W, 1)]]);
    },
  },
};
