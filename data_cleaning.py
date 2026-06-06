import pandas as pd
import numpy as np
from datetime import datetime
import pandas as pd

data = {
    'CustomerName': ['priyvrat', 'Rahul Sharma', 'priya patel', 'AMIT KUMAR', 'neha gupta', 
                    'Vikas Jain', 'priya patel', 'sneha reddy', 'rahul sharma', 'Pooja Mehta', 
                    None, 'Priyvrat'],
    'OrderDate': ['2023-08-25', '2023-01-15', '2023/02/20', '2023-03-10', '20-04-2025', 
                  '2023-05-25', '2023-06-30', '2023-07-15', '2023-08-20', '20-09-2010', 
                  None, '2023-08-25'],
    'ProductName': ['Mouse', 'Laptop', 'Mobile', 'Keyboard', 'Headphones', 
                    'Mouse', 'Mouse', 'Printer', 'Monitor', 'Keyboard', 
                    'Mouse', 'Mouse'],
    'Quantity': [2, 1, 2, 1, 1, -3, 2, 1, 1, 2, 200, 2],
    'Price': [20000, 50000, 20000, 1500, 3000, 800, 800, 5000, 10000, 1500, 800, 20000],
    'City': ['Lucknow', 'Mumbai', 'Delhi', 'Chicago', 'Kolkata', 
             'Hongkong', 'Delhi', 'Mumbai', 'Kolkata', 'Delhi', 
             'Pune', 'Lucknow'],
    'DeliveryDate': ['2023-08-25', '2023-01-20', '2023/02/25', '2023-03-15', '25-04-2025', 
                    '2023-05-30', '2023-07-05', '2023-07-20', '2023-08-25', '2023-09-2010', 
                    '2023-08-25', '2023-08-25']
}

df = pd.DataFrame(data)
print(df)
df.duplicated().sum()
df["CustomerName"]=df["CustomerName"].str.strip()
df["CustomerName"]=df["CustomerName"].str.title()
df["CustomerName"]=df["CustomerName"].str.capitalize()

df
df["City"]=df["City"].replace({"Chicago":"goa","Hongkong":"Hyd"})
df
df["City"]
def parseDate(datestr):
    if pd.isna(datestr):
        return pd.NaT
    datestr=str(datestr).strip()
    formats=['%Y-%m-%d','%y/%m/%d','%d-%m-%Y','%y-%d-%m','%d/%m/%Y']
    for fmt in formats:
        try:
            return pd.to_datetime(datestr,format=fmt)
        except:
            continue
    return pd.NaT
df["OrderDate"]=df["OrderDate"].apply(parseDate)
df["DeliveryDate"]=df["DeliveryDate"].apply(parseDate)
df
df["Quantity"]=df["Quatity"].astype('int64')
df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce")

df[df["Quantity"]<0]
df[df[Quantity]<0]
df["Quantity"]=df["Quantity"].abs()