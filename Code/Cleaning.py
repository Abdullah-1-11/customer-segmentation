import os
import pandas as pd

def data_cleaning():
    # Make Path for read csv file
    path=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path=os.path.join(path,"Data","online_retail_II.csv")
    
    # Read csv through os path
    data=pd.read_csv(file_path)

    # Drop na rows based on Customer ID
    data.dropna(subset=["Customer ID"],inplace=True)

    # Drop duplicate entries
    data.drop_duplicates(inplace=True)

    # Filter invalid quantity
    data=data[data["Quantity"]>0]

    # Make Total Price Column
    data["Total Price"]=data["Quantity"]*data["Price"]

    # Convert InvoiceDate to DataTime
    data["InvoiceDate"]=pd.to_datetime(data["InvoiceDate"])
    
    return data
