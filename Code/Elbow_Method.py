# Libraries
from Scalling import scalled_data
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Initilize data
data=scalled_data()

# eror 
error=[]

for k in range(1,11):
    model=KMeans(n_clusters=k,random_state=42)
    model.fit(data)
    error.append(model.inertia_)

# Draw graph of kMeans
plt.plot(range(1,11),error,marker="o")
plt.xlabel("Value of K")
plt.ylabel("Error")
plt.title("Elbow Method to find best value of K")
plt.show()