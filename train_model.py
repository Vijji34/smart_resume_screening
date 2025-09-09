import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
from joblib import dump

DATA_PATH = os.path.join("data", "resume_samples.csv")
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "model.joblib")

os.makedirs(MODEL_DIR, exist_ok=True)

# 1) Load data
df = pd.read_csv(DATA_PATH)
X = df["text"].astype(str)
y = df["category"].astype(str)

# 2) Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3) Build pipeline (Vectorizer + Classifier)
pipe = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1,2))),
    ("clf", LogisticRegression(max_iter=1000, solver="liblinear", multi_class="ovr"))
])

# 4) Train
pipe.fit(X_train, y_train)

# 5) Evaluate
y_pred = pipe.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Test Accuracy: {acc:.4f}")
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# 6) Save
dump(pipe, MODEL_PATH)
print(f"Saved model to {MODEL_PATH}")
