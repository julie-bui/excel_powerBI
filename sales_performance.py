import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('company_sales_dataset.xlsx')

product_category = df['Product_Category']
revenue = df['Revenue']

plt.bar(product_category, revenue, color='paleturquoise')

plt.xlabel('Product Category')
plt.ylabel('Revenue')
plt.title('Sales Performance by Category')
plt.show()


'''
- pandas and matplotlib are imported
- excel dataset is read and load into dataframe
- assign product category and revenue column
- bar chart is created using plt.bar()
- set labels for axis and title
- output graph
'''
