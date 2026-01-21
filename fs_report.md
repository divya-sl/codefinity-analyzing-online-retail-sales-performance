This file is a merged representation of the entire codebase, combined into a single document

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block or first three lines for files with .csv extensions

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- This file includes only .ipynb and .csv file contents in full or partial form
- All other file types are represented only through the directory structure
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files

# Directory Structure

````
./
fs_report.md
main.py
online_retail.csv
````

# Files

## File: online_retail.csv
````
,InvoiceNo,StockCode,Description,Quantity,InvoiceDate,UnitPrice,CustomerID,Country
0,536370,22728,ALARM CLOCK BAKELIKE PINK,24,01.12.2010 08:45,3.75,12583.0,France
1,536370,22727,ALARM CLOCK BAKELIKE RED ,24,01.12.2010 08:45,3.75,12583.0,France
````

## File: main.py
````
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

````
