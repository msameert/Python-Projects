import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report
import pickle


data_path = Path(__file__).resolve().parent.parent / "churn_dataset" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
dataset = pd.read_csv(data_path)

dataset = dataset.drop("customerID", axis=1)

dataset["TotalCharges"] = pd.to_numeric(
    dataset["TotalCharges"],
    errors="coerce"
)

dataset = dataset.dropna()

"""
#print("\nMissing Values:")
#print(dataset.isnull().sum())

"""

dataset = dataset.dropna()

"""
#print("\nChurn Distribution:")
#print(dataset["Churn"].value_counts())

"""

X = dataset.drop("Churn", axis=1)
Y = dataset["Churn"]

"""
 # Display input features
print("\nInput Features (X):")
print(X.head())

# Display target
print("\nTarget (y):")
print(Y.head()) 

"""

X = pd.get_dummies(X, drop_first=True)

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,   # 20% test, 80% train
    random_state=42,
    stratify=Y    # keeps the proportion of each target class = churn/no churn
)

"""
# Display dataset sizes
print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

print("Training target:", Y_train.shape)
print("Testing target:", Y_test.shape)

"""

model = LogisticRegression(max_iter=2000)

model.fit(X_train, Y_train)

#print("Model training completed!")

Y_pred = model.predict(X_test)

accuracy = accuracy_score(Y_test, Y_pred)    # calculates the percentage of correct predictions

precision = precision_score(             # measures how many predicted churn customers actually churned
    Y_test,
    Y_pred,
    pos_label="Yes"
)

recall = recall_score(                # measures how many actual churn customers the model successfully identified.
    Y_test,
    Y_pred,
    pos_label="Yes"
)

f1 = f1_score(Y_test, Y_pred, pos_label="Yes")

"""
print("\nModel Evaluation")

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)

"""

cm = confusion_matrix(Y_test, Y_pred, labels=["No", "Yes"])

"""
print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(Y_test, Y_pred))

"""

model_path = Path(__file__).resolve().parent / "model.pkl"
with open(model_path, "wb") as file:
    pickle.dump({
        "model": model,
        "metrics": {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1_score": f1
        }
    }, file)
