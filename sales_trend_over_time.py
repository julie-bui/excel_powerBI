import pandas as pd
import matplotlib.pyplot as plt

dataset = "company_sales_dataset.xlsx" 
df = pd.read_excel(dataset)

x_title = df['Date']
y_title = df['Sales_Amount']

plt.plot(x_title, y_title, marker='x', linestyle='--', color='paleturquoise')

plt.title('Sales Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Sales Amount')
plt.grid(True)
plt.show()

'''
- pandas and matplotlib are imported
- excel dataset is read and load into dataframe
- assign x-axis and y-axis
- line plot is created using plt.plot()
- set lables to title, x-axis and y-axis
- display graph
'''
