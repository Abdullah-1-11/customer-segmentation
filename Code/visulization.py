import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------
# 1. Load Data
# -------------------------
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(base_dir, "Data", "Clustering.csv")

df = pd.read_csv(file_path)

# -----------------------------
# 2. Create Output Folder
# -----------------------------
graph_dir = os.path.join(base_dir, "Visulization_Graphs")
os.makedirs(graph_dir, exist_ok=True)

plt.style.use("seaborn-v0_8-darkgrid")

# =====================================================
# 1. Recency vs Monetary
# =====================================================
plt.figure(figsize=(8,6))

scatter = plt.scatter(
    df["Recency"],
    df["Monetary"],
    c=df["Clusters"],
    cmap="viridis",
    alpha=0.8,
    edgecolors="black"
)

plt.title("Recency vs Monetary (Cluster-wise)")
plt.xlabel("Recency")
plt.ylabel("Monetary")
plt.colorbar(scatter)

plt.savefig(os.path.join(graph_dir, "recency_vs_monetary.png"), dpi=300, bbox_inches="tight")
plt.show()

# =====================================================
# 2. Frequency vs Monetary
# =====================================================
plt.figure(figsize=(8,6))

scatter = plt.scatter(
    df["Frequency"],
    df["Monetary"],
    c=df["Clusters"],
    cmap="plasma",
    alpha=0.8,
    edgecolors="black"
)

plt.title("Frequency vs Monetary (Cluster-wise)")
plt.xlabel("Frequency")
plt.ylabel("Monetary")
plt.colorbar(scatter)

plt.savefig(os.path.join(graph_dir, "frequency_vs_monetary.png"), dpi=300, bbox_inches="tight")
plt.show()

# =====================================================
# 3. Recency vs Frequency
# =====================================================
plt.figure(figsize=(8,6))

scatter = plt.scatter(
    df["Recency"],
    df["Frequency"],
    c=df["Clusters"],
    cmap="coolwarm",
    alpha=0.8,
    edgecolors="black"
)

plt.title("Recency vs Frequency")
plt.xlabel("Recency")
plt.ylabel("Frequency")
plt.colorbar(scatter)

plt.savefig(os.path.join(graph_dir, "recency_vs_frequency.png"), dpi=300, bbox_inches="tight")
plt.show()

# =====================================================
# 4. Cluster Distribution
# =====================================================
plt.figure(figsize=(7,5))

df["Clusters"].value_counts().sort_index().plot(
    kind="bar",
    color="royalblue",
    edgecolor="black"
)

plt.title("Cluster Distribution")
plt.xlabel("Cluster")
plt.ylabel("Customers")

plt.savefig(os.path.join(graph_dir, "cluster_distribution.png"), dpi=300, bbox_inches="tight")
plt.show()

# =====================================================
# 5. PIE CHART
# =====================================================

plt.figure(figsize=(7,7))

counts = df["Customer_Type"].value_counts()

colors = ["#66b3ff", "#99ff99", "#ffcc99", "#ff9999"]

wedges, texts, autotexts = plt.pie(
    counts.values,
    autopct="%1.1f%%",
    startangle=140,
    colors=colors,
    shadow=True,
    pctdistance=0.75
)

plt.legend(
    wedges,
    counts.index,
    title="Customer Types",
    loc="center left",
    bbox_to_anchor=(1, 0, 0.5, 1)
)

plt.title("Customer Type Distribution")

plt.savefig(os.path.join(graph_dir, "customer_type_pie.png"), dpi=300, bbox_inches="tight")
plt.show()