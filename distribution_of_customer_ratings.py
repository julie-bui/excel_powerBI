import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('company_sales_dataset.xlsx')

column = df['Customer_Rating']

plt.hist(column, bins=10, color='paleturquoise', edgecolor='black')

plt.xlabel('Customer Rating')
plt.ylabel('Frequency')
plt.title('Distribution of Customer Ratings')
plt.show()

'''
- pandas and matplotlib are imported
- excel dataset is read and load into dataframe
- assign customer rating column
- histogram is created using plt.hist()
- set labels for axis and title
- output graph
'''

