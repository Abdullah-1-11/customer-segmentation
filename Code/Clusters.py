# Libraries
from Scalling import scalled_data
from Features import data_features
from sklearn.cluster import KMeans
import os
import joblib

def cluster():
    # Initilize feature data & scalled data through module
    data=scalled_data()
    feature_data=data_features()
    
    # Use KMeans Algoritham
    model=KMeans(n_clusters=4,random_state=42)
    clusters=model.fit_predict(data)

    # Save model
    dir_name=os.path.dirname(os.path.dirname(__file__))
    model_save_path=os.path.join(dir_name,"Models","kmean_model.pkl")
    joblib.dump(model,model_save_path)

    # Make Clusters column
    feature_data["Clusters"]=clusters

    # Make final decisions
    clusters_behavior_dictionary={
        3:"VIP",
        2:"Regular",
        1:"One Time",
        0:"Occasional"
    }

    # Make column of final decisions (Customer_Type)
    feature_data["Customer_Type"]=feature_data["Clusters"].map(clusters_behavior_dictionary)
    
    # Make path to save final data
    path=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folder_path=os.path.join(path,"Data")
    file_path=os.path.join(folder_path,"Clustering.csv")

    # Save final csv with clusters
    feature_data.to_csv(file_path)

    return feature_data

if __name__==("__main__"):
    cluster()
