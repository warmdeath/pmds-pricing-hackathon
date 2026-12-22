import pandas as pd
import statsmodels.formula.api as smf

DATA = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/1dcc2bf5f955cc1224a3e1307256e1fe86b68dae/csv/"
df = pd.read_csv(DATA + "wooldridge/kielmc.csv")


def mean_price(near, y81):
    rows = df[(df["nearinc"] == near) & (df["y81"] == y81)]
    return rows["rprice"].mean()


gap_81 = mean_price(1, 1) - mean_price(0, 1)
gap_78 = mean_price(1, 0) - mean_price(0, 0)
did = gap_81 - gap_78

fit = smf.ols("rprice ~ y81 * nearinc", data=df).fit(cov_type="HC1")
did_reg = fit.params["y81:nearinc"]
t_did = fit.tvalues["y81:nearinc"]

fit_age = smf.ols("rprice ~ y81 * nearinc + age + agesq", data=df).fit(cov_type="HC1")
did_age = fit_age.params["y81:nearinc"]
r2_age = fit_age.rsquared

# My best estimate is a fall of about 22,000 dollars (1978 prices) for houses near the site.
# It assumes that without the incinerator, prices near and far would have risen by the same amount.
# With 1975-77 data I'd check that the two groups moved together before anyone knew.
# The estimate depends on controlling for age: the houses sold changed, so other
# differences I can't see may have changed too.
