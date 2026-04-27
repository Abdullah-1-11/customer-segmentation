# Libraries
from Cleaning import data_cleaning
import pandas as pd

def data_features():
    # Initilize data thorugh module
    data=data_cleaning()
    
    # Make Recency Future
    last_date=data["InvoiceDate"].max()
    snapshot_date=last_date + pd.Timedelta(days=1)
    recency=data.groupby("Customer ID")["InvoiceDate"].max()
    recency=(snapshot_date - recency).dt.days
    
    # Make Frequency Future
    frequency=data.groupby("Customer ID")["Invoice"].nunique()
    
    # Make Monetary Future
    monetary=data.groupby("Customer ID")["Total Price"].sum()
    
    # Futures Dictionary for makeing DataFrame
    features_dictionary={
        "Recency":recency,
        "Frequency":frequency,
        "Monetary":monetary
    }
    
    # Feature DataFrame and 
    feature_data=pd.DataFrame(features_dictionary)
    
    return feature_data
