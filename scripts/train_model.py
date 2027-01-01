"""Train and compare baseline text classifiers for Yathrix.

Expected CSV columns: review_text,label
Example:
    python scripts/train_model.py --data data/processed/reviews.csv

Only use a dataset whose fake/deceptive labels have documented provenance.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--text-column", default="review_text")
    parser.add_argument("--label-column", default="label")
    parser.add_argument("--test-size", type=float, default=0.2)
    parser.add_argument("--random-state", type=int, default=42)
    args = parser.parse_args()

    frame = pd.read_csv(args.data)
    required = {args.text_column, args.label_column}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required CSV columns: {sorted(missing)}")

    frame = frame[[args.text_column, args.label_column]].dropna()
    frame[args.text_column] = frame[args.text_column].astype(str).str.strip()
    frame = frame[frame[args.text_column] != ""]
    frame = frame.drop_duplicates(subset=[args.text_column])
    if frame[args.label_column].nunique() < 2:
        raise ValueError("At least two label classes are required.")

    x_train, x_test, y_train, y_test = train_test_split(
        frame[args.text_column],
        frame[args.label_column],
        test_size=args.test_size,
        random_state=args.random_state,
        stratify=frame[args.label_column],
    )

    candidates = {
        "Naive Bayes": MultinomialNB(),
        "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "Linear SVM": LinearSVC(class_weight="balanced"),
    }
    best_name, best_pipeline, best_score = None, None, -1.0

    for name, classifier in candidates.items():
        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=100000)),
            ("classifier", classifier),
        ])
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_test)
        score = f1_score(y_test, predictions, average="macro")
        print(f"\n## {name} — macro-F1: {score:.4f}")
        print(classification_report(y_test, predictions, zero_division=0))
        print("Confusion matrix:")
        print(confusion_matrix(y_test, predictions))
        if score > best_score:
            best_name, best_pipeline, best_score = name, pipeline, score

    output = Path("models")
    output.mkdir(exist_ok=True)
    joblib.dump(best_pipeline.named_steps["classifier"], output / "fake_review_model.joblib")
    joblib.dump(best_pipeline.named_steps["tfidf"], output / "tfidf_vectorizer.joblib")
    print(f"\nSelected baseline: {best_name}; held-out macro-F1: {best_score:.4f}")
    print("Saved classifier and vectorizer under models/.")
    print("Reminder: this score is valid only for the supplied dataset and split.")


if __name__ == "__main__":
    main()
