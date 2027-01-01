# Yathrix — Dataset Feasibility and Audit

## Critical distinction
Review text plus star rating does not establish whether a review is fake or genuine. Supervised fake-review detection requires labels with a documented definition and credible provenance. Do not infer fake labels from low/high ratings.

## First-phase dataset requirements
The first implementation phase focuses on English review text. Candidate datasets must have review text and defensible fake/deceptive versus genuine/truthful labels. Verify platform/domain before describing a dataset as Amazon-specific.

## Candidate sources to investigate
These are leads for feasibility review, not confirmed project datasets. Check current licence, citation terms, provenance, label construction and permitted academic use before downloading or redistributing.

1. **Amazon Reviews 2023 (McAuley Lab):** https://amazon-reviews-2023.github.io/ — review text and metadata resource. It is not, by itself, a verified fake/genuine labelled dataset.
2. **Kaggle deceptive/fake review datasets:** https://www.kaggle.com/datasets — inspect the original source and label-generation method for each candidate; do not assume every dataset is Amazon-specific.
3. **Ott et al. Deceptive Opinion Spam Corpus:** https://myleott.com/op-spam.html — research benchmark of deceptive and truthful hotel reviews, not Amazon product reviews.

## Dataset audit checklist
- Dataset name, version, source URL and access date.
- Licence and academic-use / redistribution restrictions.
- Platform and domain: Amazon product reviews or another domain.
- Exact meaning of each class label and who/what assigned it.
- Number of samples per class and overall class balance.
- Language coverage, missing text and malformed records.
- Exact/near duplicates and possible train-test leakage.
- Whether author/product metadata is present and whether it can be used ethically.
- Known sampling bias and limitations.

## Recommended CSV schema
```text
review_id, review_text, label, source, language, product_group, is_synthetic
```
Use non-identifying IDs. Keep only fields needed for the project. Document whether synthetic examples are included; never present them as real reviews.

## Split strategy
Use a stratified train/validation/test split where sample sizes permit. Keep duplicate or near-duplicate reviews in the same split. If grouping metadata is available and reliable, consider group-aware splits by product or source. Fit TF-IDF only on training data.

## Future extensions
- Hindi, Marathi and Telugu: require suitable labelled examples and per-language evaluation; translation alone does not establish reliable multilingual performance.
- Images: require a suitable labelled image dataset and a separately evaluated image model before claiming visual fake-review detection.

## Decision gate for mentor
If no credible Amazon-specific fake/genuine labels are available, ask whether the project may use a general deceptive-review benchmark and update the project scope/title accordingly, or create a small mentor-approved manually annotated dataset with written annotation rules and agreement checks.
