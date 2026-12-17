
# Spam SMS / Email Classifier

## 1. Project Overview

The Spam SMS / Email Classifier is a machine learning project that identifies whether a text message is Spam or Ham (Not Spam).

The system uses Natural Language Processing (NLP), TF-IDF Vectorization, and the Multinomial Naive Bayes algorithm to classify messages.

It also displays a spam probability score and highlights suspicious keywords.

## 2. Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Matplotlib
- Seaborn
- Joblib

## 3. Dataset

The project uses the SMS Spam Collection dataset.

The dataset contains two categories:
- Ham: Legitimate messages
- Spam: Unwanted or promotional messages

### Data Preprocessing

1. Removed unnecessary columns.
2. Renamed columns to `label` and `message`.
3. Checked for missing values.
4. Removed duplicate messages.
5. Separated messages and labels.
6. Split the data into training and testing sets.

Final dataset size: 5,169 messages.

## 4. Machine Learning Model

- Feature Extraction: TF-IDF Vectorization
- Classification Algorithm: Multinomial Naive Bayes
- Train-Test Split: 80:20
- Random State: 42
- Classification Threshold: 0.3

The threshold was selected using validation data to improve spam detection.

## 5. Model Performance

Final test results:

| Metric | Score |
|---|---:|
| Accuracy | 96.32% |
| Spam Precision | 99% |
| Spam Recall | 72% |
| Spam F1-Score | 83% |

### Confusion Matrix

| | Predicted Ham | Predicted Spam |
|---|---:|---:|
| Actual Ham | 902 | 1 |
| Actual Spam | 37 | 94 |

## 6. Project Features

- Accepts user-entered text messages.
- Predicts Spam or Ham.
- Displays estimated spam probability.
- Highlights suspicious keywords.
- Supports checking multiple messages in one session.

## 7. Project Structure

```text
spam-sms-email-classifier/
│
├── dataset/
├── models/
│   ├── spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
├── results/
│   ├── confusion_matrix.png
│   ├── performance_metrics.png
│   └── example_predictions.csv
│
├── predict.py
├── requirements.txt
└── README.md
```

## 8. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd spam-sms-email-classifier
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the classifier

```bash
python predict.py
```

Enter a message when prompted to receive its classification.

## 9. Limitations

- The model was trained on SMS messages, not a separate email dataset.
- Some spam messages may be classified as ham.
- The probability score is an estimate, not a guarantee.
- Suspicious keyword highlighting is rule-based and independent of the ML model.

## 10. Future Improvements

- Train using a larger email and SMS dataset.
- Experiment with additional classification algorithms.
- Improve spam recall.
- Develop a web-based user interface.
- Add more advanced text preprocessing.
