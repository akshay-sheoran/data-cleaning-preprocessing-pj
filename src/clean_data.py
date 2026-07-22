import pandas as pd

df=pd.read_csv('data/raw/customers.csv')

print('Rows before:',len(df))
df=df.drop_duplicates()

df=df.drop(columns=['Notes'])
df['Revenue']=df['Revenue'].fillna(df['Revenue'].median())
df['Customer_ID']=df['Customer_ID'].fillna(-1)

df['Sale_Date']=pd.to_datetime(df['Sale_Date'],errors='coerce')
df['Name']=df['Name'].str.strip().str.lower()
df['Region']=df['Region'].replace({'west':'Western','SOUTH':'Southern'})

df.to_csv('data/cleaned/cleaned_customers.csv',index=False)

with open('reports/data_quality_report.txt','w') as f:
    f.write(f'Rows after: {len(df)}\n')
    f.write(str(df.isna().sum()))
print('Cleaning complete.')
