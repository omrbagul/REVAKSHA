# Yathrix — Experiment Plan

## Phase 1: Dataset feasibility
- Confirm project scope with mentor: Amazon-specific or general deceptive-review detection.
- Audit candidate dataset provenance, labels, licence and class balance.
- Inspect missing values, duplicates, languages and review lengths.
- Document limitations before modelling.

## Phase 2: Preparation and EDA
- Clean text using documented transformations.
- Analyse class balance, review length and common terms.
- Detect exact and near duplicates.
- Create train/validation/test partitions without leakage.

## Phase 3: Baseline models
- Build TF-IDF word unigram/bigram features.
- Train Multinomial Naive Bayes.
- Train Logistic Regression.
- Train Linear SVM.
- Tune using training/validation data only.

## Phase 4: Evaluation
- Report precision, recall and F1 per class.
- Report macro-F1 and confusion matrix.
- Report PR-AUC/ROC-AUC when appropriate.
- Inspect false positives and false negatives.
- Record model parameters, random seed and package versions.

## Phase 5: Application
- Save the fitted TF-IDF vectorizer and selected model using joblib.
- Load artefacts locally in Streamlit.
- Show output with a clear warning that predictions are not proof of fraud.
- Test empty input, malformed artefacts and normal review text.

## Future phases
- Multilingual text: Hindi, Marathi and Telugu, with language-specific labelled data and evaluation.
- Image analysis: only after selecting a suitable labelled dataset and defining a separate visual evaluation plan.
- Multimodal fusion: combine text and image evidence only after both individual pipelines are validated.

## Results template
| Model | Dataset/split | Precision | Recall | Macro-F1 | Notes |
|---|---|---:|---:|---:|---|
| Naive Bayes | Pending | Pending | Pending | Pending | Not trained |
| Logistic Regression | Pending | Pending | Pending | Pending | Not trained |
| Linear SVM | Pending | Pending | Pending | Pending | Not trained |

Do not fill this table with invented or estimated results.
