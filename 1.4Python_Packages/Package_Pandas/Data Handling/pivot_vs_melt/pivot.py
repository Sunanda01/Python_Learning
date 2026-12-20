# Long format
import pandas as pd
df = pd.DataFrame({
    'month': ['Jan', 'Jan', 'Feb', 'Feb'],
    'city': ['Delhi', 'Mumbai', 'Delhi', 'Mumbai'],
    'temp': [20, 30, 22, 32]
})
print(df)
# Pivot
df1=df.pivot(index='month', columns='city', values='temp')
print("\n")
print(df1)

# Output:
# city   Delhi  Mumbai
# month
# Jan      20      30
# Feb      22      32