#importing libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#creating numpy data
products = ['Laptop', 'Mobile', 'Headphones', 'Watch', 'Tablet']
prices = np.array([60000, 25000, 3000, 5000, 40000])
units_sold = np.random.randint(10, 100, size=5)
revenue = prices * units_sold
print("Units Sold:", units_sold)
print("Revenue:", revenue)

#converting into dataframes
df = pd.DataFrame({
    'Product': products,
    'Price': prices,
    'Units Sold': units_sold,
    'Revenue': revenue
})
print(df)
total_revenue = df['Revenue'].sum()
print("Total Revenue:", total_revenue)

#highest selling product
top_product = df.loc[df['Units Sold'].idxmax()]
print(top_product)

#average revenue
average_revenue = df['Revenue'].mean()
print("Average Revenue:", average_revenue)

#bar graph product vs revenue
plt.bar(df['Product'], df['Revenue'])

plt.title("Product Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue")

plt.show()

#pie chart revenue vs product
plt.pie(df['Revenue'],
        labels=df['Product'],
        autopct='%1.1f%%')

plt.title("Sales Contribution")

plt.show()

#line graph product vs units_sold trend
plt.plot(df['Product'],
         df['Units Sold'],
         marker='o')

plt.title("Units Sold Trend")
plt.xlabel("Products")
plt.ylabel("Units Sold")

plt.show()

#histogram revenue distribution
plt.hist(df['Revenue'], bins=5)

plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")

plt.show()

#converting and saving into csv file
df.to_csv("sales_data.csv", index=False)

#saving the report
import os

os.makedirs("reports", exist_ok=True)

with open("reports/sales_report.txt", "w") as file:
    file.write("SALES REPORT\n\n")
    file.write(df.to_string())
