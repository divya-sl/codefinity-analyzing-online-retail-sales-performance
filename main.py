import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here
df.dropna(inplace = True)

df['revenue'] = df['Quantity'] * df['UnitPrice']
revenue = df.groupby('Country')['revenue'].sum()
#print(revenue)

frequent = df.groupby('Description')['Quantity'].sum()
most_frequent = frequent.sort_values(ascending=False).head(10)
#print(most_frequent)

df['InvoiceMonth'] = df['InvoiceDate'].str[3:5]
#print(df.head())
#revenue_by_month = df.groupby('InvoiceMonth')['revenue'].sum()
#df.plot(x = 'InvoiceMonth', y ='revenue')
#plt.show()

avgOrder = df.groupby('CustomerID')['revenue'].mean()
#print(avgOrder)

df['large_order'] = df['Quantity'] > 10
proportion_large_orders = df.groupby('Country')['large_order'].mean()
#print(proportion_large_orders)

customer_rev = df.groupby('CustomerID')['revenue'].sum()
print(customer_rev.sort_values(ascending=False).head(5))

