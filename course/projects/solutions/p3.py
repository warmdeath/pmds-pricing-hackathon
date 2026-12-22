import pandas as pd
import statsmodels.formula.api as smf

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "AER/CASchools.csv")

df["str_ratio"] = df["students"] / df["teachers"]
df["score"] = (df["read"] + df["math"]) / 2
mean_str = df["str_ratio"].mean()
sd_score = df["score"].std()

small = df[df["str_ratio"] < 20]
large = df[df["str_ratio"] >= 20]
gap = small["score"].mean() - large["score"].mean()

short = smf.ols("score ~ str_ratio", data=df).fit(cov_type="HC1")
b_short = short.params["str_ratio"]
t_short = short.tvalues["str_ratio"]

corr_english = df["str_ratio"].corr(df["english"])

both = smf.ols("score ~ str_ratio + english", data=df).fit(cov_type="HC1")
b_long = both.params["str_ratio"]
b_english = both.params["english"]

delta = smf.ols("english ~ str_ratio", data=df).fit().params["str_ratio"]
rebuilt = b_long + b_english * delta

# About half of the first estimate (-2.28) was the share of English learners, not class size.
# -1.10 isn't necessarily causal either: districts choose class sizes and differ in many ways.
# Family income is a candidate: richer districts have smaller classes and higher scores, so
# leaving it out makes small classes look better than they are.
