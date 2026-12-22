import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "AER/CigarettesSW.csv")
df = df[df["year"] == 1995].copy()
df["log_q"] = np.log(df["packs"])
df["log_p"] = np.log(df["price"] / df["cpi"])

df["sales_tax"] = (df["taxs"] - df["tax"]) / df["cpi"]
mean_sales_tax = df["sales_tax"].mean()

b_ols = smf.ols("log_q ~ log_p", data=df).fit().params["log_p"]

fit1 = smf.ols("log_p ~ sales_tax", data=df).fit(cov_type="HC1")
first_stage = fit1.params["sales_tax"]
first_f = fit1.tvalues["sales_tax"] ** 2

reduced = smf.ols("log_q ~ sales_tax", data=df).fit().params["sales_tax"]
b_iv = reduced / first_stage

df["log_inc"] = np.log(df["income"] / df["population"] / df["cpi"])
stage1 = smf.ols("log_p ~ sales_tax + log_inc", data=df).fit()
df["p_hat"] = stage1.fittedvalues
b_2sls = smf.ols("log_q ~ p_hat + log_inc", data=df).fit().params["p_hat"]

price_rise = 100 * (0.8 ** (1 / b_2sls) - 1)

# The price elasticity is about -1.14: a 1 % higher price lowers smoking by about 1.1 %.
# To cut smoking by 20 %, the price must rise by a little over 20 %.
# General sales taxes were set for other reasons, so they shift the price without reflecting
# how much people in the state want to smoke.
# It fails if people in high-tax states buy across the border: recorded sales fall, smoking doesn't.
