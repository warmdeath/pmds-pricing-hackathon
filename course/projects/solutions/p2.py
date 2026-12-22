import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "AER/Journals.csv")
df["cite_price"] = df["price"] / df["citations"]

df["log_q"] = np.log(df["subs"])
df["log_p"] = np.log(df["cite_price"])
mean_log_q = df["log_q"].mean()
mean_log_p = df["log_p"].mean()

plt.scatter(df["log_p"], df["log_q"])
plt.xlabel("log price per citation")
plt.ylabel("log subscriptions")
plt.savefig("demand.png")
plt.close()

slope = df["log_p"].cov(df["log_q"]) / df["log_p"].var()
intercept = mean_log_q - slope * mean_log_p

fit = smf.ols("log_q ~ log_p", data=df).fit(cov_type="HC1")
se_slope = fit.bse["log_p"]
ci_low = fit.params["log_p"] - 1.96 * se_slope
r2 = fit.rsquared

df["log_age"] = np.log(2000 - df["foundingyear"])
slope_age = smf.ols("log_q ~ log_p + log_age", data=df).fit().params["log_p"]

revenue_change = 100 * (1.2 * 1.2 ** slope - 1)

# The elasticity is about -0.53 (95 % interval -0.60 to -0.47), so demand is inelastic.
# A higher price therefore raises revenue: the price gain outweighs the lost subscriptions.
# Journals differ in quality and field as well as price, so comparing journals isn't the
# same as watching one journal change its price.
