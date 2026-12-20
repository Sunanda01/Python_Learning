# Wide format
import pandas as pd
df = pd.DataFrame({
    'product': ['Apple'],
    'Q1': [100],
    'Q2': [200]
})
print(df)
print("\n")
# Melt
df1=df.melt(id_vars=['product'], value_vars=['Q1','Q2'],
        var_name='quarter', value_name='sales')
print(df1)
# Output:
#   product quarter  sales
# 0   Apple      Q1    100
# 1   Apple      Q2    200