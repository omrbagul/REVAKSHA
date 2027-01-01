# Data directory

Do not commit downloaded datasets, private annotation files or personal information to Git.

Suggested local layout:
```text
data/
  raw/
  processed/
  annotations/
    dataset_card.md
```

Keep a dataset card with source, version, access date, licence, label definitions, class counts and preprocessing. Use non-identifying review IDs. Never treat star ratings alone as fake/genuine labels.
