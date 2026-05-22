import pandas as pd
from sqlalchemy import create_engine

# Data Extraction
df = pd.read_csv("E:/Personal_Workspace/etl_pipeline/data/sales.csv")

print("Raw Data:")
print(df)



# Transform
df = df.dropna(subset=["Amount"]) # remove row with missing amount

df["City"] = df["City"].str.title() # capital city names

# Rename columns
df.rename(columns={
    "Customer_Id": "customer_id",
    "Name": "customer_name",
    "Amount": "amount",
    "City": "city"
}, inplace=True)

# Create new column
df["sales_category"] = df["amount"].apply( # apply : to create new column based on amount
    lambda x: "High" if x >= 700 else "Low" # lambda : function to categorize sales
)

print("\n Transformed Data : ")
print(df)



# Load
engine = create_engine("postgresql+psycopg2://postgres:root@localhost:5433/etl_pipeline")

df.to_sql("clean_sales", engine, if_exists="append", index=False)
print("\n ETL Pipeline Completed")