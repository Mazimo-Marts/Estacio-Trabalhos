import pandas as pd

## Transformando xlsx para csv.
# df = pd.read_('Online Retail.xlsx')
# df.to_csv('Online Retail.csv', index=False, sep=';')

df = pd.read_csv('Online Retail.csv', sep=';')

## 2
# sub_df = df.iloc[:, 0:3]

## 3
# df_max_rows = df.to_string(max_rows=9999)

## 4
# top_10 = df.head(10)
# bottom_10 = df.tail(10)

## 5
df_info = df.info()

print('Data Frame:')
print(df_info)


