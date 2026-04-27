# Libraries
from Features import data_features
from sklearn.preprocessing import StandardScaler
import pandas as pd
import joblib
import os

def scalled_data():
    # Initilize data through module
    data=data_features()
    
    # Make path to save StandardScaler
    base_dir=os.path.dirname(os.path.dirname(__file__))
    model_save_path=os.path.join(base_dir,"Models","standard_scaler.pkl")

    # make object of StandardScaler
    standard=StandardScaler()

    # Target Columns
    x=data[["Recency","Frequency","Monetary"]]

    # fit_transform Target Columns
    scalled_data=standard.fit_transform(x)

    # Save StandardScaler
    joblib.dump(standard,model_save_path)

    # Make scalled DataFrame
    scalled_data_DataFrame=pd.DataFrame(scalled_data,columns=x.columns,index=data.index)
    
    # Return scalled_data_DataFrame for use in other files
    return scalled_data_DataFrame
