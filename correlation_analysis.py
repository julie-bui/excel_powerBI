import pandas as pd

df = pd.read_excel("company_sales_dataset.xlsx")

correlation = df["Units_Sold"].corr(df["Revenue"])

print("Correlation:", correlation)

#explanation of code:
    
'''
The program (Figure 46) calculates the correlation between ‘Units Sold’ and 
‘Revenue’ to check if higher sales volume correlates with higher revenue, using pandas. 
Pandas is imported and the excel file is read. The .corr() function calculates 
the correlation coefficient between ‘Units Sold’ and ‘Revenue’, and the result 
is printed (Figure 48).
'''
