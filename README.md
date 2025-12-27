# 🚗 Second-Hand Car Price Predictor

A machine learning–based web application that predicts the resale price of used cars using historical data and key vehicle features.

---

## 📌 Project Overview

Buying or selling a used car can be confusing due to fluctuating market prices.  
This project uses **machine learning regression models** to estimate the **fair resale price** of a second-hand car based on parameters like brand, year, mileage, fuel type, transmission, and ownership history.

The model is trained on real-world used car data and deployed with a simple, user-friendly interface.

---

## 🧠 Features

- Predicts second-hand car prices accurately
- Handles both **numerical and categorical features**
- Clean data preprocessing & feature engineering
- Scalable and production-ready ML pipeline
- Easy-to-use web interface (Flask / Streamlit)

---

## 🛠️ Tech Stack

- **Python**
- **Pandas, NumPy**
- **Scikit-learn**
- **Matplotlib / Seaborn** (EDA & visualization)
- **Flask / Streamlit** (deployment)
- **HTML, CSS, Bootstrap** (UI)
- **Git & GitHub**

---

## 📊 Input Features

- Brand & Model  
- Year of Manufacture  
- Kilometers Driven  
- Fuel Type (Petrol / Diesel / CNG / Electric)  
- Transmission (Manual / Automatic)  
- Owner Type (1st / 2nd / 3rd)  

---

## 🔮 Sample Predictions

| Car | Year | KM Driven | Fuel | Transmission | Predicted Price |
|----|----|----|----|----|----|
| Maruti Swift | 2018 | 35,000 | Petrol | Manual | ₹5.2 Lakhs |
| Hyundai Creta | 2020 | 22,000 | Diesel | Automatic | ₹13.8 Lakhs |
| Honda City | 2016 | 60,000 | Petrol | Manual | ₹6.1 Lakhs |
| Tata Nexon | 2021 | 18,000 | Petrol | Manual | ₹10.4 Lakhs |

> ⚠️ Prices are estimates and may vary based on condition, location, and market demand.

---

## 📈 Model Performance

- **Algorithm Used:** Linear Regression / Random Forest Regressor  
- **Evaluation Metrics:**  
  - R² Score  
  - Mean Absolute Error (MAE)  
  - Root Mean Squared Error (RMSE)

The model performs best for commonly sold car brands with sufficient historical data.

---

## 🚀 How to Run Locally

1. **Clone the repository**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
