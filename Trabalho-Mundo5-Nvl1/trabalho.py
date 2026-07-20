import pandas as pd

## 3 e 4
df = pd.read_csv('data.csv', sep=';', engine='python', encoding='utf-8')
print(df, end='\n\n')

## 5
print(df.info())
print(df.to_string(max_rows=4), end='\n\n')

## 6
df_copy = df.copy()

## 7
df_copy['Calories'] = df_copy['Calories'].fillna(0)
print(df_copy, end='\n\n')

## 8
df_copy['Date'] = df_copy['Date'].fillna("'1900/01/01'")
print(df_copy)
# df_copy['Date'] = pd.to_datetime(df_copy['Date'], errors='coerce')
print(df_copy, end='\n\n')

## 9
df_copy.loc[df_copy['Date'] == "'1900/01/01'", 'Date'] = pd.NA
print(df_copy, end='\n\n')

## 10 e 11
df_copy['Date'] = df_copy['Date'].replace('20201226', "'2020/12/26'")
df_copy['Date'] = pd.to_datetime(df_copy['Date'], errors='coerce')
print(df_copy, end='\n\n')

## 12
df_copy = df_copy.dropna(subset=['Date']).reset_index(drop=True)
print(df_copy)
