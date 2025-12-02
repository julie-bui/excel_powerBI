import pandas as pd

df = pd.read_excel("company_sales_dataset.xlsx")

sales = df.groupby("Product_Category")["Units_Sold"].sum()

sales = sales.sort_values(ascending=False)

print(f'Categories from highest to lowest:\n{sales}')


#explanation of code:
'''
The category-wise sales analysis is used to analyse the sales performance across 
different product categories to identify the top-performing categories. 
This is implemented using pandas, through importing pandas and reading the Excel 
file (Figure 49). The groupby() function groups each category in the ‘Product Category’ 
column and sum() calculates the total sales for each category. The categories are 
printed in descending order (Figure 51) with the highest performing category at 
the top and lowest at the bottom. 
'''