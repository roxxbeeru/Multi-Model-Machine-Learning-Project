# Multi-Model Machine Learning Project

This project is a unified machine learning system that demonstrates multiple core ML techniques including classification, regression, computer vision, and recommendation systems. It combines five different machine learning tasks into a single structured project for learning and portfolio purposes.

## Project Overview

The system allows users to select and run different machine learning models from a single entry point. Each module focuses on a specific type of machine learning problem and uses real or built-in datasets.

The project includes:

- Iris flower classification
- House price prediction
- Titanic survival prediction
- Handwritten digit recognition
- Movie recommendation system

This project showcases the practical implementation of various ML algorithms and their real-world applications.

---

## Folder Structure

```text
ML_MULTI_PROJECT/
│
├── data/
│
├── src/
│   ├── iris.py
│   ├── house_price.py
│   ├── titanic.py
│   ├── digit.py
│   ├── recommender.py
│
└── main.py
```

---

## Modules Description

### 1. Iris Flower Classification

- Type: Classification
- Model: Logistic Regression
- Dataset: Built-in sklearn dataset
- Output: Predicts flower species based on features

---

### 2. House Price Prediction

- Type: Regression
- Model: Linear Regression
- Dataset: California Housing dataset
- Output: Predicts house prices

---

### 3. Titanic Survival Prediction

- Type: Classification
- Model: Logistic Regression
- Dataset: Titanic dataset
- Output: Predicts whether a passenger survived

---

### 4. Handwritten Digit Recognition

- Type: Image Classification
- Model: Random Forest Classifier
- Dataset: sklearn digits dataset
- Output: Predicts handwritten digits (0–9)

---

### 5. Movie Recommendation System

- Type: Recommendation System
- Technique: TF-IDF + Cosine Similarity
- Dataset: Sample movie descriptions
- Output: Recommends similar movies

---

## Installation

Install required libraries:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

---

## How to Run

Run the main file:

```bash
python main.py
```

Select a project:

```text
1 → Iris Classification
2 → House Price Prediction
3 → Titanic Survival
4 → Digit Recognition
5 → Movie Recommendation
```

---

## Key Concepts Covered

- Supervised Learning (Classification & Regression)
- Feature Engineering
- Model Training and Evaluation
- Accuracy and R² Metrics
- Natural Language Processing (TF-IDF)
- Similarity Measures (Cosine Similarity)
- Computer Vision Basics

---

## Applications

This project demonstrates use cases in:

- healthcare classification (Iris)
- real estate pricing (House Price)
- survival prediction (Titanic)
- image recognition (Digits)
- recommendation engines (Movies)

---

## Future Improvements

- Add GUI using Streamlit
- Use advanced models like XGBoost or Neural Networks
- Integrate real datasets for recommendation system
- Add model comparison and performance dashboard

---

## Author

beeranna
