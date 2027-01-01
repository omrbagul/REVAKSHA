# Yathrix — Implementation Status
### Intelligence Beyond Appearances.

## Current status
Yathrix is a proposal and starter scaffold for detecting potentially deceptive online reviews. The first phase is English text analysis using NLP and classical ML. Multilingual (Hindi, Marathi and Telugu) and image-based analysis are future extensions, not currently implemented.

## Available
- Project overview, problem statement and phased scope.
- Dataset feasibility warning and source-audit guidance.
- Proposed NLP/ML workflow and evaluation plan.
- Streamlit interface scaffold that does not claim a model exists.
- Initial Yathrix wordmark and icon in `assets/yathrix-logo.svg`.

## Pending
- Mentor confirmation of Amazon-specific versus general deceptive-review scope.
- Dataset selection, licence/provenance audit and label verification.
- Data cleaning and exploratory analysis.
- TF-IDF and baseline model training.
- Evaluation, error analysis and reproducible result recording.
- Saving validated model artefacts and connecting the interface.

## First milestone
Do not begin model training until the team confirms a credible labelled dataset. Amazon star ratings alone are not fake/genuine labels. Record source, label definitions, licence, class counts, duplicates and known limitations.

## Suggested baseline
1. TF-IDF with word unigrams/bigrams.
2. Multinomial Naive Bayes.
3. Logistic Regression.
4. Linear SVM.
5. Compare macro-F1, per-class precision/recall/F1, confusion matrix and PR-AUC/ROC-AUC where appropriate.

Do not claim accuracy until a held-out test evaluation has actually been run.
