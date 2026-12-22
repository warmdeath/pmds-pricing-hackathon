import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "Ecdat/Capm.csv")

mkt_mean = df["rmrf"].mean()
mkt_sd = df["rmrf"].std()

sharpe_mkt = mkt_mean / mkt_sd * np.sqrt(12)
sharpe_food = df["rfood"].mean() / df["rfood"].std() * np.sqrt(12)

for name in ["rfood", "rdur", "rcon"]:
    fit = smf.ols(name + " ~ rmrf", data=df).fit(cov_type="HC1")
    print(name, fit.params["rmrf"], fit.params["Intercept"], fit.rsquared)

food = smf.ols("rfood ~ rmrf", data=df).fit(cov_type="HC1")
con = smf.ols("rcon ~ rmrf", data=df).fit(cov_type="HC1")
beta_food = food.params["rmrf"]
beta_con = con.params["rmrf"]

alpha_food = food.params["Intercept"]
t_alpha_food = food.tvalues["Intercept"]

specific_food = 100 * (1 - food.rsquared)

df["mix"] = (df["rfood"] + df["rdur"] + df["rcon"]) / 3
beta_mix = smf.ols("mix ~ rmrf", data=df).fit().params["rmrf"]
sd_mix = df["mix"].std()

# Construction is the riskiest for a diversified investor: it has the highest beta, 1.16.
# Alpha is the average return left over after paying for market risk; food's was 0.34 % a month.
# It may be luck, or the prices may since have risen until the extra return disappeared.
