# -*- coding: utf-8 -*-
"""
Created on Sun Feb  2 02:18:17 2025

@author: Elif
"""

import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from xgboost import XGBClassifier  # XGBoost

df = pd.read_csv("diabetes.csv")


X = df.drop("Outcome", axis=1)  # (Bağımsız Değişkenler)
y = df["Outcome"]  #(1 = Diyabet, 0 = Sağlıklı)

# (%80 eğitim, %20 test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Sınıflandırma Modülleri 
models = {
    "Lojistik Regresyon": LogisticRegression(),
    "Destek Vektör Makineleri (SVM)": SVC(),
    "Karar Ağaçları": DecisionTreeClassifier(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "KNN (K-En Yakın Komşu)": KNeighborsClassifier(n_neighbors=5),
    "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric='logloss')
}

#Modelleri Eğit ve Test Et
results = {}
for name, model in models.items():
    model.fit(X_train_scaled, y_train)  # Modeli eğit
    y_pred = model.predict(X_test_scaled)  # Tahmin yap
    accuracy = accuracy_score(y_test, y_pred)  # Doğruluk oranını hesapla
    results[name] = accuracy  # Sonuçları sakla
    print(f"📌 {name} Doğruluk Oranı: {accuracy * 100:.2f}%")

#En doğru modülü seçmek
best_model = max(results, key=results.get)
print(f"\n 💯 En yüksek doğruluk oranına sahip model: {best_model} ({results[best_model] * 100:.2f}%)")

best_model_instance = models[best_model]
joblib.dump(best_model_instance, "diabetes_model.pkl")
joblib.dump(scaler, "scaler.pkl")

