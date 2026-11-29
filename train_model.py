
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Sample training data for our first ML prototype
data = {
    "text": [
        "You won a lottery prize click to claim money",
        "Send your bank details to receive free reward",
        "Urgent verify your account and enter your password",
        "Pay a processing fee to unlock your prize",
        "Congratulations claim your free cash now",
        "Send OTP to complete your prize payment",
        "Your account is blocked click here to verify",
        "Limited time offer send money to receive bonus",

        "Scientists publish research about climate change",
        "The government announced a new education policy",
        "Researchers released findings from a recent study",
        "The city council approved a public transport plan",
        "A new report describes economic growth this year",
        "The university announced its annual science event",
        "Officials shared details about public health services",
        "The newspaper reports on a local sports event",

        "Meeting starts at ten tomorrow morning",
        "Please bring your notebook to class",
        "The library will remain open until evening",
        "I will call you after I reach home",
        "The school announced its examination schedule",
        "Please submit your assignment by Friday",
        "The train is scheduled to arrive at six",
        "We are planning a family trip this weekend"
    ],
    "label": [
        "Scam", "Scam", "Scam", "Scam",
        "Scam", "Scam", "Scam", "Scam",

        "News-like", "News-like", "News-like", "News-like",
        "News-like", "News-like", "News-like", "News-like",

        "Normal", "Normal", "Normal", "Normal",
        "Normal", "Normal", "Normal", "Normal"
    ]
}

df = pd.DataFrame(data)

X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["label"],
    test_size=0.25,
    random_state=42,
    stratify=df["label"]
)

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

joblib.dump(model, "truthshield_model.pkl")

print("TruthShield ML model trained successfully!")
print("Test accuracy:", round(accuracy * 100, 2), "%")
print("Model saved as truthshield_model.pkl")
