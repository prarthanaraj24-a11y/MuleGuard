
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


def compare_models(df):

    features = [
        "Incoming_Transactions",
        "Outgoing_Transactions",
        "Unique_Senders",
        "Withdrawal_Time_Minutes",
        "Total_Incoming",
        "Total_Outgoing"
    ]

    X = df[features]
    y = df["Label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Rule-Based Detection
    rule_predictions = (
        (X_test["Incoming_Transactions"] >= 12) &
        (X_test["Unique_Senders"] >= 10) &
        (X_test["Withdrawal_Time_Minutes"] <= 15)
    ).map({
        True: "Suspicious",
        False: "Normal"
    })

    # AI/ML Decision Tree
    model = DecisionTreeClassifier(
        max_depth=4,
        random_state=42
    )

    model.fit(X_train, y_train)

    ml_predictions = model.predict(X_test)

    # Calculate performance
    results = {}

    for name, predictions in [
        ("Rule-Based", rule_predictions),
        ("Decision Tree", ml_predictions)
    ]:

        results[name] = {
            "Accuracy": accuracy_score(y_test, predictions),
            "Precision": precision_score(
                y_test, predictions,
                pos_label="Suspicious",
                zero_division=0
            ),
            "Recall": recall_score(
                y_test, predictions,
                pos_label="Suspicious",
                zero_division=0
            ),
            "F1 Score": f1_score(
                y_test, predictions,
                pos_label="Suspicious",
                zero_division=0
            )
        }

    return pd.DataFrame(results).T
