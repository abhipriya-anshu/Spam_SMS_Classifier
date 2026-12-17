
import joblib
import re

# Load trained model and TF-IDF vectorizer
model = joblib.load("models/spam_classifier.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

THRESHOLD = 0.3

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

suspicious_keywords = [
    "free", "win", "won", "winner", "claim",
    "prize", "urgent", "offer", "congratulations",
    "cash", "click", "limited", "reward",
    "selected", "guaranteed", "call now"
]

def highlight_keywords(message):
    for keyword in suspicious_keywords:
        pattern = r'\b' + re.escape(keyword) + r'\b'
        message = re.sub(
            pattern,
            lambda match: RED + match.group(0) + RESET,
            message,
            flags=re.IGNORECASE
        )
    return message

def predict_message(message):
    message_tfidf = tfidf.transform([message])
    spam_index = list(model.classes_).index("spam")

    probability = model.predict_proba(message_tfidf)[0][spam_index]
    prediction = "SPAM" if probability >= THRESHOLD else "HAM"

    return prediction, probability

def main():
    print("=" * 55)
    print("          SPAM SMS / EMAIL CLASSIFIER")
    print("=" * 55)

    while True:
        message = input("\nEnter your message: ")

        if not message.strip():
            print("Please enter a valid message.")
            continue

        prediction, probability = predict_message(message)
        highlighted_message = highlight_keywords(message)

        print("\n--------- ANALYSIS RESULT ---------")
        print("Message:", highlighted_message)

        if prediction == "SPAM":
            print("Prediction:", RED + prediction + RESET)
        else:
            print("Prediction:", GREEN + prediction + RESET)

        print("Spam Probability:", round(probability * 100, 2), "%")

        found = [
            keyword for keyword in suspicious_keywords
            if re.search(
                r'\b' + re.escape(keyword) + r'\b',
                message,
                re.IGNORECASE
            )
        ]

        print("Suspicious Keywords:")
        print(", ".join(found) if found else "None found")

        print("-" * 55)

        choice = input("Check another message? (yes/no): ")

        if choice.lower().strip() not in ["yes", "y"]:
            print("\nThank you for using the Spam Classifier!")
            break

if __name__ == "__main__":
    main()
