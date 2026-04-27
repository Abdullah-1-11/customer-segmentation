# 🧠 Customer Segmentation System using RFM Analysis & KMeans (End-to-End ML Project)

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-KMeans-orange)
![Status](https://img.shields.io/badge/Project-Production%20Ready-success)
![Dataset](https://img.shields.io/badge/Data-Real%20World-green)

---

## 🚀 Project Overview

This project is a **complete end-to-end Customer Segmentation System** built using **real-world transactional data**.

The system uses **RFM (Recency, Frequency, Monetary) Analysis** combined with **KMeans Clustering** to group customers based on their purchasing behavior.

The final output categorizes customers into meaningful business segments such as:

* 🟣 VIP Customers
* 🔵 Regular Customers
* 🟡 Occasional Customers
* 🔴 One-Time Customers

---

## 🌍 Real-World Dataset

This project uses the **Online Retail Dataset**, which contains actual transactional data including:

* Customer IDs
* Invoice details
* Purchase quantities
* Pricing information
* Timestamps

📌 This makes the project highly practical and applicable to **real business scenarios** like:

* E-commerce platforms
* Retail analytics
* Marketing optimization

---

## 🎯 Business Problem

Businesses often struggle to:

* Identify high-value customers
* Retain existing users
* Optimize marketing campaigns

This project solves these problems by:

* Segmenting customers intelligently
* Providing actionable insights
* Enabling targeted decision-making

---

## 🧠 Machine Learning Approach

### 🔹 RFM Analysis (Core Concept)

| Metric    | Description                             |
| --------- | --------------------------------------- |
| Recency   | How recently a customer made a purchase |
| Frequency | How often they purchase                 |
| Monetary  | How much money they spend               |

👉 This is an **industry-standard technique** used in customer analytics.

---

### 🔹 KMeans Clustering

* Unsupervised Machine Learning Algorithm
* Groups similar customers together
* Number of clusters determined using **Elbow Method**

---

## 📂 Complete Project Structure

```bash id="fullstruct"
customer-segmentation/
│
├── Code/
│   ├── Cleaning.py              # Data cleaning & preprocessing
│   ├── Features.py              # RFM feature engineering
│   ├── Scalling.py              # Feature scaling (StandardScaler)
│   ├── Elbow_Method.py          # Optimal cluster selection
│   ├── Clusters.py              # Model training & segmentation
│   └── Visualization.py         # Graph generation
│
├── Data/
│   ├── online_retail_II.csv     # Raw dataset (real-world data)
│   └── Clustering.csv           # Final dataset with clusters
│
├── Models/
│   ├── kmean_model.pkl          # Trained KMeans model
│   └── standard_scaler.pkl      # Saved scaler
│
├── Visualization_Graphs/
│   ├── recency_vs_monetary.png
│   ├── frequency_vs_monetary.png
│   ├── recency_vs_frequency.png
│   ├── cluster_distribution.png
│   └── customer_type_pie.png
│
└── README.md
```

---

## ⚙️ End-to-End Workflow

### 1️⃣ Data Cleaning

* Removed missing Customer IDs
* Removed duplicate records
* Filtered invalid transactions (`Quantity > 0`)
* Created **Total Price** feature
* Converted date column to datetime

---

### 2️⃣ Feature Engineering (RFM)

* **Recency** → Days since last purchase
* **Frequency** → Number of invoices
* **Monetary** → Total spending

📌 These features capture complete customer behavior.

---

### 3️⃣ Feature Scaling

* Applied **StandardScaler**
* Ensures equal importance of all features
* Saved scaler for reuse

---

### 4️⃣ Optimal Cluster Selection

* Used **Elbow Method**
* Evaluated WCSS (Within Cluster Sum of Squares)
* Selected **K = 4**

---

### 5️⃣ Model Training

* Applied **KMeans Clustering**
* Generated cluster labels
* Saved trained model

---

### 6️⃣ Customer Segmentation

| Cluster | Segment              |
| ------- | -------------------- |
| 3       | VIP Customers        |
| 2       | Regular Customers    |
| 1       | One-Time Customers   |
| 0       | Occasional Customers |

---

## 📊 Visualizations & Insights

### 📈 Scatter Analysis

* Recency vs Monetary → High-value recent buyers
* Frequency vs Monetary → Loyal customers
* Recency vs Frequency → Active vs inactive users

### 📊 Distribution Analysis

* Cluster distribution across customers
* Customer type percentage (pie chart)

📌 These insights help businesses:

* Improve retention
* Target the right customers
* Increase revenue

---

## 🚀 How to Run the Project

### 1️⃣ Clone Repository

```bash id="clone"
git clone https://github.com/Abdullah-1-11/customer-segmentation.git
cd customer-segmentation
```

### 2️⃣ Install Dependencies

```bash id="install"
pip install pandas numpy matplotlib scikit-learn joblib
```

### 3️⃣ Run Full Pipeline

```bash id="run"
python Code/Clusters.py
```

### 4️⃣ Generate Visualizations

```bash id="viz"
python Code/Visualization.py
```

---

## 📁 Outputs

* 📄 Final segmented dataset → `Clustering.csv`
* 🤖 Trained model → `kmean_model.pkl`
* ⚙️ Scaler → `standard_scaler.pkl`
* 📊 Visual graphs → `Visualization_Graphs/`

---

## 💡 Key Business Insights

* 🟣 VIP customers generate maximum revenue
* 🔵 Regular customers are consistent buyers
* 🟡 Occasional customers need engagement
* 🔴 One-time customers require retention strategies

---

## 🌐 Future Improvements (IMPORTANT 🚀)

### 🔥 Web Application Development (Planned)

This project will be extended into a **full-stack web application** using:

* ⚡ FastAPI (Backend API)
* 🎨 HTML, CSS, JavaScript (Frontend)

### 💻 Planned Features:

* Upload customer dataset
* Real-time segmentation
* Interactive dashboards
* Customer insights visualization
* API-based predictions

---


## 👨‍💻 Author

**Abdullah Ishfaq**
AI / Machine Learning Engineer

📧 [00111abdullah00111@gmail.com](mailto:00111abdullah00111@gmail.com)
🔗 https://github.com/Abdullah-1-11

---

## ⭐ Support

If you like this project, please give it a ⭐ on GitHub — it helps a lot!
