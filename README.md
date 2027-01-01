<p align="center">
  <img src="assets/brand/horizontal-lockup.png" alt="REVAKSHA — See Beyond Reviews. Reveal the Truth." width="850">
</p>

<p align="center">
  <img src="assets/brand/primary-logo.png" alt="REVAKSHA primary logo" width="220">
</p>

<p align="center">
  <strong>See Beyond Reviews. Reveal the Truth.</strong>
</p>
# REVAKSHA
### See Beyond Reviews. Reveal the Truth.

**AI-powered fake review detection and review-trust intelligence.**

REVAKSHA is a CDAC PGCP-BDA team project exploring how natural language processing (NLP) and machine learning can identify **potentially deceptive or suspicious online product reviews**. The initial prototype focuses on English review text and classical machine-learning baselines.

> **Important:** A model prediction is a risk signal for human review—not proof that a review or reviewer is fraudulent.

---

## The problem

Online reviews strongly influence purchasing decisions. Deceptive, promotional or coordinated reviews can distort customer trust, while manually checking large volumes of feedback is difficult. REVAKSHA aims to help analyse review text consistently and surface patterns that may deserve closer inspection.

## Project goal

Build and evaluate a reproducible, explainable prototype that classifies review text using a responsibly sourced and documented labelled dataset.

## Core objectives

1. Identify and audit a suitable labelled dataset, including provenance, label definitions and licence.
2. Clean and explore review text; inspect class balance, duplicates and missing values.
3. Convert text into numerical features using TF-IDF.
4. Train and compare baseline classifiers:
   - Multinomial Naive Bayes
   - Logistic Regression
   - Linear Support Vector Machine (SVM)
5. Evaluate models using precision, recall, F1-score, confusion matrix and suitable ROC-AUC/PR-AUC metrics.
6. Provide a simple local demonstration interface after a valid model has been trained.
7. Document limitations, bias, false positives and responsible-use safeguards.

## Proposed workflow

`Dataset audit → text preprocessing → EDA → train/test split → TF-IDF → baseline models → evaluation → model selection → local demo`

**Methodology safeguards**
- Fit the vectorizer on training data only.
- Use an appropriate stratified split; consider group-aware splitting where product or duplicate groups may cause leakage.
- Check duplicates and near-duplicates before splitting.
- Never treat star ratings alone as verified fake/genuine labels.
- Report class-wise metrics; do not rely on accuracy alone for imbalanced data.

## Scope and roadmap

| Stage | Scope | Status |
|---|---|---|
| Phase 1 | English review text, NLP, TF-IDF and classical ML baselines | Initial project scope |
| Phase 2 | Hindi, Marathi and Telugu review analysis | Future extension; requires suitable labelled data and separate evaluation |
| Phase 3 | Image signals and possible multimodal review analysis | Exploratory future scope; subject to data, time and mentor approval |

Multilingual and image-based capabilities are **not claimed as implemented** in the current starter version.

## Dataset feasibility

A collection of product reviews and star ratings is **not automatically a fake/genuine labelled dataset**. Supervised training requires labels with a documented definition and credible provenance.

Candidate sources to investigate:
- [Amazon Reviews 2023 — McAuley Lab](https://amazon-reviews-2023.github.io/): useful review text and metadata; not, by itself, a verified fake/genuine label source.
- [Kaggle datasets](https://www.kaggle.com/datasets): audit each candidate's original source, labelling method, licence and platform.
- [Ott et al. Deceptive Opinion Spam Corpus](https://myleott.com/op-spam.html): a research benchmark containing deceptive and truthful hotel reviews, not Amazon product reviews.

If an appropriate product-review dataset cannot be obtained, the team should confirm an alternative benchmark or mentor-approved annotation process before training. Do not silently relabel ordinary reviews as fake or genuine.

## Technology

Python · pandas · NumPy · NLTK or spaCy · scikit-learn · TF-IDF · Streamlit · joblib · matplotlib · seaborn · Git · GitHub

The prototype is intended to run locally and does not require paid services, external inference APIs or live Amazon integration.

## Repository status

This repository currently contains project documentation and starter scaffolding. Dataset feasibility, implementation, training, experiments and measured results still need to be completed and verified by the team. **No trained REVAKSHA model, verified Amazon-labelled dataset or model-performance result is claimed yet.**

## Quick start

Clone the repository:

```bash
git clone https://github.com/omrbagul/REVAKSHA.git
cd REVAKSHA
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and launch the local demo:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The application should clearly indicate that a trained model is unavailable until the team trains one and saves the required artefacts under `models/`.

## Train a baseline model

Once a mentor-approved labelled CSV is available at `data/processed/reviews.csv` with columns `review_text,label`, run:

```bash
python scripts/train_model.py --data data/processed/reviews.csv
```

The starter training script is intended to compare Naive Bayes, Logistic Regression and Linear SVM on a held-out split and save the selected classifier and TF-IDF vectorizer under `models/`. Review leakage risks and actual printed metrics before using any saved artefacts.

## Evaluation checklist

- Class-wise precision, recall and F1-score
- Macro-F1 and confusion matrix
- PR-AUC/ROC-AUC where meaningful for the label distribution
- False-positive and false-negative review
- Dataset provenance, label quality and potential bias
- Reproducibility of preprocessing, splitting and training

Do not invent, estimate or publish performance figures before experiments have been run.

## Responsible use and limitations

- Predictions are indicators for further review, not proof of fraud.
- Never automatically accuse, penalise or identify a reviewer based only on a model score.
- Dataset labels may be noisy, subjective or platform-specific.
- Writing style, language proficiency, short reviews and topic differences can introduce bias.
- Avoid collecting or retaining personal identifiers unnecessarily.
- Do not scrape Amazon or access user accounts as part of this prototype.
- Clearly distinguish implemented features from proposed future work.

## Team

Pavan · Om · Soumya · Sahil

**REVAKSHA — See Beyond Reviews. Reveal the Truth.**
