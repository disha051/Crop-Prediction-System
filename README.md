# 🌾 Smart Crop Prediction System

## 📌 Project Overview

The **Smart Crop Prediction System** is a Machine Learning-based web application that helps farmers identify suitable crops based on soil nutrients and environmental conditions.

The application uses a **K-Means Clustering algorithm** to analyze input parameters and recommend crops belonging to the predicted cluster. It is developed using Python and Streamlit.

## 🎯 Objectives

- Recommend suitable crops based on soil and weather conditions.
- Analyze important soil nutrients such as Nitrogen, Phosphorus and Potassium.
- Provide crop-related information, including soil type, water requirements and growing season.
- Display crop images and visualizations for better understanding.
- Build an easy-to-use web application for crop recommendations.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Machine Learning:** K-Means Clustering
- **Libraries:** Pandas, NumPy, Scikit-learn, Joblib
- **Web Framework:** Streamlit
- **Data Visualization:** Streamlit Charts
- **Deployment:** Streamlit Community Cloud
- **Version Control:** Git and GitHub

## 📊 Input Parameters

The application accepts seven input parameters:

| Parameter | Description |
|---|---|
| Nitrogen (N) | Nitrogen content in soil |
| Phosphorus (P) | Phosphorus content in soil |
| Potassium (K) | Potassium content in soil |
| Temperature | Environmental temperature |
| Humidity | Atmospheric humidity |
| pH | Soil acidity or alkalinity |
| Rainfall | Rainfall in millimeters |

## ⚙️ Working Process

1. User enters soil and environmental parameters.
2. Input data is processed using the trained StandardScaler.
3. The K-Means model predicts the cluster.
4. The application identifies crops associated with that cluster.
5. Recommended crops are displayed with images and basic farming information.
6. A crop distribution chart visualizes the recommendations.

## 📁 Project Structure

```text
Crop-Prediction-System/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── kmeans_model
│   ├── standard_scaler
│   └── _app_data.csv
│
└── static/
    ├── rice.jpg
    ├── maize.jpg
    ├── banana.jpg
    └── other crop images
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Crop-Prediction-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Crop-Prediction-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📦 Requirements

```text
streamlit
pandas
numpy
scikit-learn
joblib
```

## 🌱 Key Features

- Machine Learning-based crop recommendations.
- Soil and weather parameter analysis.
- Crop images and detailed information.
- Interactive and user-friendly interface.
- Crop distribution visualization.
- Online deployment using Streamlit Community Cloud.

## 🔮 Future Enhancements

- Integration of real-time weather data.
- Soil health analysis.
- Fertilizer recommendations.
- Crop yield prediction.
- Multilingual support for farmers.
- Location-based crop recommendations.

## 👩‍💻 Author

**Disha Nandwana**

MCA – Data Science and Analytics

JECRC University, Jaipur

## 📄 License

This project is developed for educational and academic purposes.

---

**Note:** Crop recommendations are based on the predicted K-Means cluster and should be validated against local agricultural conditions before actual cultivation.
