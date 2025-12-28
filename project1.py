import pandas as pd

df = pd.read_csv("ecommerce_dataset_updated.csv")
df.head()
df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'], dayfirst=True, errors='coerce')
df.groupby('Category')['Final_Price(Rs.)'].sum()
df.head
df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'], dayfirst=True, errors='coerce')

df['Purchase_Date'].isna().sum() 
df.head
import matplotlib.pyplot as plt

df['Category'].value_counts().plot(kind='bar', figsize=(8,4))
plt.title("Number of Sales per Category")
plt.show()