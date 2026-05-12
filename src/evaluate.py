import joblib
from sklearn.metrics import accuracy_score, classification_report
from data_handling import df
from sklearn.model_selection import train_test_split

model = joblib.load("./model/emotion_pipeline.joblib")

X = df["clean_sentence"]
y = df["emotion"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

