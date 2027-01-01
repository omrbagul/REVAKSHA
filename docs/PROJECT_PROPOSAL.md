# Yathrix — Project Proposal
### Intelligence Beyond Appearances.

## Title
**Yathrix: Intelligent Detection of Potentially Deceptive Online Reviews Using NLP and Machine Learning**

## Problem statement
Online reviews influence customer decisions, but deceptive, promotional or coordinated reviews can distort product perception. Manually assessing large volumes of reviews is difficult. This project proposes a machine-learning system that analyses review content and flags patterns associated with potentially deceptive reviews for human assessment.

## Aim
Develop and evaluate a local-first prototype that uses Natural Language Processing and Machine Learning to analyse online review text and estimate review credibility risk.

## Objectives
- Audit and select a labelled review dataset with documented provenance and permitted use.
- Clean review text and conduct exploratory data analysis.
- Extract linguistic features using TF-IDF.
- Train and compare Naive Bayes, Logistic Regression and Linear SVM baselines.
- Evaluate models using class-wise precision, recall, F1, macro-F1 and confusion matrices.
- Build a Streamlit interface to demonstrate the validated text model.
- Document limitations, dataset bias and responsible-use safeguards.

## Initial scope
The first phase focuses on **English-language review text** and classical NLP/ML methods. The initial project will not claim image or multilingual detection until those components have been implemented and evaluated.

## Future scope
- **Multilingual analysis:** Hindi, Marathi and Telugu, using appropriate labelled data and separate language-level evaluation.
- **Image-based analysis:** identify useful visual signals in review-related images using a suitable labelled dataset.
- **Multimodal analysis:** explore combining text and image evidence after validating each modality independently.

These future extensions are conditional on dataset availability, project time and mentor approval.

## Proposed workflow
`Dataset audit → preprocessing → EDA → split → TF-IDF → baseline classifiers → evaluation → error analysis → Streamlit demo`

## Dataset and research integrity
Review ratings alone are not reliable fake/genuine labels. Dataset source, licence, label definition, collection method and limitations must be recorded. If an Amazon-specific labelled dataset cannot be validated, the team must ask the mentor whether to broaden the project to deceptive reviews from other domains or create a small manually annotated dataset with documented rules.

## Technology
Python, pandas, NumPy, NLTK/spaCy, scikit-learn, TF-IDF, Streamlit, joblib, matplotlib, seaborn, Git and GitHub. The prototype is local-first and does not require paid APIs.

## Expected deliverables
- Dataset audit and documented data preparation.
- Reproducible NLP/ML baseline experiments.
- Evaluation report and error analysis.
- Local Streamlit demonstration.
- Technical documentation and presentation.

## Team
Pavan, Om, Soumya and Sahil. Final task allocation is to be agreed by the team and mentor.
