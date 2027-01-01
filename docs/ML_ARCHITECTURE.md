# Yathrix — NLP and ML Architecture

## Phase 1: English review-text pipeline
```text
Review text + verified label
          |
   Dataset and licence audit
          |
   Data cleaning / EDA
          |
 Duplicate and leakage checks
          |
 Stratified train / validation / test split
          |
     TF-IDF features
          |
  +-------+-----------+
  |       |           |
Naive   Logistic    Linear
Bayes   Regression   SVM
  |       |           |
  +-------+-----------+
          |
 Model comparison and error analysis
          |
 Save selected model + vectorizer
          |
 Local Streamlit interface
          |
 Human interpretation / review
```

## 1. Text preprocessing
Inspect missing values, duplicates, language, review length and label balance. Use conservative normalisation. Preserve useful negation and sentiment-bearing terms. Avoid preprocessing that removes meaningful signals. Keep a documented raw-to-clean transformation.

## 2. Feature extraction
Use scikit-learn TF-IDF with word unigrams and bigrams as the first baseline. Fit the vectorizer on training text only, then transform validation/test text with the fitted vectorizer. Character n-grams may be tested separately.

## 3. Baseline classifiers
- Multinomial Naive Bayes: simple probabilistic baseline for sparse text features.
- Logistic Regression: linear classifier with inspectable feature weights.
- Linear SVM: strong classical baseline for high-dimensional sparse text.

Tune hyperparameters on validation data only. Use class weights or resampling only when justified and apply them to training data only.

## 4. Evaluation
Report confusion matrix, class-wise precision/recall/F1 and macro-F1. Add PR-AUC or ROC-AUC when score outputs and class definitions make them meaningful. Examine false positives and false negatives manually. If classes are imbalanced, accuracy alone is inadequate.

## 5. Leakage prevention
Keep exact and near-duplicate reviews together in one partition. If dataset metadata indicates product, author or source groups, consider group-aware splits. Do not use test data for preprocessing decisions, threshold selection or tuning.

## 6. Future multimodal direction
After the text baseline is validated, the project may investigate:
- Multilingual text models for Hindi, Marathi and Telugu, each evaluated separately.
- Image-based analysis using a suitable labelled image dataset.
- Multimodal fusion of text and image signals, with a separate evaluation against each single-modality baseline.

These are future research directions, not current implemented features.

## 7. Explainability and limitations
For linear models, inspect influential TF-IDF features as an exploratory explanation, not a causal account. A text-only classifier cannot reliably prove intent, coordination or fraud. Treat its output as a risk estimate for human review.
