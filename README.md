# 🧠 Premium Predictor API (FastAPI + Docker + ML Model)

A lightweight **machine learning API** built with **FastAPI**, **Pydantic**, and **Scikit-learn**, fully containerized using **Docker**.  
It predicts an insurance premium category based on user inputs such as age, BMI, income, city, and lifestyle risk factors.

---

## 🚀 Features
- 🐳 Fully containerized with **Docker** — no manual setup required  
- ✅ Input validation and data parsing using **Pydantic**  
- 📊 Automatically computes BMI, age group, lifestyle risk, and city tier  
- 🤖 Loads a pre-trained **ML model (`model.pkl`)** for prediction  
- 🔍 Includes a **model health check** endpoint  
- 🧾 Returns clean, structured **JSON responses**  

---

## 🧩 Tech Stack
- **Python 3**
- **FastAPI**
- **Pydantic**
- **Scikit-learn**
- **Docker**

---

## 🐳 Run the Project with Docker (Recommended)

You can directly pull and run the pre-built Docker image from Docker Hub:

docker pull harshh25/premium_predictor-api:latest
docker run -d -p 8000:8000 harshh25/premium_predictor-api:latest
