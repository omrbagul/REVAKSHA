from pathlib import Path

import streamlit as st

MODEL_PATH = Path("models/fake_review_model.joblib")
VECTORIZER_PATH = Path("models/tfidf_vectorizer.joblib")
LOGO_PATH = Path("assets/yathrix-logo.svg")

st.set_page_config(page_title="Yathrix", page_icon="🔎", layout="centered")

if LOGO_PATH.exists():
    st.image(str(LOGO_PATH), use_container_width=True)
else:
    st.title("YATHRIX")
    st.subheader("Intelligence Beyond Appearances.")

st.caption("NLP + Machine Learning | Fake Review Detection | CDAC PGCP-BDA")

st.warning(
    "Academic prototype. A model output is a review-risk signal for human "
    "assessment, not proof that a review or reviewer is fraudulent."
)

review = st.text_area(
    "Enter a product review",
    placeholder="Paste the review text here...",
    height=160,
)

if st.button("Analyse review", type="primary"):
    if not review.strip():
        st.info("Enter review text before analysing.")
    elif not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        st.info(
            "The Yathrix model has not been trained yet. Verify the dataset, "
            "train and evaluate a baseline first, then save the classifier "
            "and TF-IDF vectorizer in the models/ folder."
        )
    else:
        try:
            import joblib

            model = joblib.load(MODEL_PATH)
            vectorizer = joblib.load(VECTORIZER_PATH)
            features = vectorizer.transform([review.strip()])
            prediction = model.predict(features)[0]
            st.success(f"Model output: {prediction}")
            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(features)[0]
                st.write("Class probability estimates:")
                st.json(
                    {
                        str(label): float(probability)
                        for label, probability in zip(model.classes_, probabilities)
                    }
                )
            st.caption("Interpret this output as a model estimate, not a factual verdict.")
        except Exception as exc:
            st.error(f"Could not load or run the saved model: {exc}")

st.divider()
st.caption("No external API is called. Model artefacts are loaded locally.")
