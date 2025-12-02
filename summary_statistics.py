import pandas as pd

df = pd.read_excel("company_sales_dataset.xlsx")

sales_amount = "Sales_Amount" 

sales_amount_data = df[sales_amount]

summary_statistics = sales_amount_data.describe()

print(summary_statistics)

#explanation of code:
    
'''
The program (Figure 43) outputs the summary statistics (mean, median, standard deviation) 
for the ‘Sales Amount’ column. The pandas library is used and imported on the first line 
and the excel dataset is read into a pandas dataframe ‘df’. 
The title ‘Sales Amount’ is assigned to the variable ‘sales amount’, and the column 
of ‘Sales Amount’ from the dataframe, is assigned to the variable ‘sales amount data’. 
The .describe() function is used which produces summary statistics such as count, mean, 
standard deviation, minimum value, quartiles, and maximum value. The result is then printed, 
displayed in Figure 45. 
'''
