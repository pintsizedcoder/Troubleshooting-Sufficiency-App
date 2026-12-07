---
language:
  - en
task_categories:
  - text-classification
---

# Dataset Card for Troubleshooting Sufficiency Questions

This dataset contains 114 labeled English-language support questions for predicting whether a question gives someone enough information to start troubleshooting.

## Dataset Details

### Dataset Description

The dataset pairs technical support questions with a binary sufficiency label. The ARI 510 project team curated it from Microsoft and Apple support forums for coursework.

- **Curated by** the ARI 510 Troubleshooting Sufficiency Classification team
- **Language** English
- **License** Redistribution terms for the original forum posts are unconfirmed. This card contains aggregate statistics and submission-level evaluation results.

### Dataset Sources

[Course Kaggle competition](https://www.kaggle.com/competitions/troubleshooting-sufficiency-classification-ml)

## Uses

### Direct Use

Train and evaluate classifiers that identify when an English-language support question may need more information before someone can start troubleshooting.

### Out-of-Scope Use

The dataset is unsuitable for diagnosing technical problems, grading support staff, or automatically rejecting support requests.

## Dataset Structure

Each record has an `id`, a `text` field containing the title and question body, and a final `sufficiency` label. Label 0 means sufficient information. Label 1 means insufficient information. The training set contains 64 questions and the held-out test set contains 50.

| Split | Sufficient | Insufficient | Total |
|---|---:|---:|---:|
| Training | 42 | 22 | 64 |
| Held-out test | 33 | 17 | 50 |
| Total | 75 | 39 | 114 |

## Dataset Creation

### Curation Rationale

A support person often needs to decide whether to start troubleshooting or ask a follow-up question. The team created this dataset to study that distinction.

### Source Data

#### Data Collection and Processing

The source collection included 607 questions. The team annotated 120 unique questions and excluded six with missing or unresolved labels. The retained text combines the title and question body.

#### Who are the source data producers?

The original authors were people posting technical support questions on Microsoft and Apple forums.

### Annotations

#### Annotation process

Annotators marked questions sufficient when the text provided enough relevant information to understand the issue and begin troubleshooting. They marked questions insufficient when a key detail was missing. Depending on the issue, relevant details could include the affected device or software, the exact symptom or error, and steps already attempted.

Of the 114 resolved items, 96 received a label from a single annotator and 18 received a majority label with at least three of five votes. Fleiss’ kappa was **0.157**, calculated on the **15 questions with complete shared ratings**.

#### Who are the annotators?

Members of the ARI 510 project team annotated the questions.

#### Personal and Sensitive Information

Forum posts may contain user-provided details about accounts, devices, or personal circumstances. The raw posts and row-level labels are withheld from this card.

## Bias, Risks, and Limitations

The dataset covers two support ecosystems and has a small test set. The measured agreement on the shared subset was low. Many labels reflect one annotator’s judgment, so the results may depend on what that reviewer considered enough information for a particular issue.

### Recommendations

Use this dataset for course evaluation and treat close leaderboard scores cautiously. Human review is appropriate for disagreements and cases where the necessary details depend on the situation.

## More Information

### Full-test leaderboard

The metric is binary F1 for **insufficient information**. Predictions were matched to final labels by question ID and scored across all 50 test items. The table includes 27 Kaggle-scored submissions, one additional compatible prediction file scored offline, and four host baselines. Where the approach description could not be verified, the table uses the exported filename. Each submitted run has its own row, including runs with identical predictions.

| Participant or team | Kaggle submission ID | Approach or exported filename | Full-test F1 |
|---|---|---|---:|
| Turrell Taylor | 58594777 | TF-IDF + troubleshooting features + logistic regression | 0.6000 |
| Turrell Taylor | 58593785 | Word + character TF-IDF + logistic regression | 0.5946 |
| Suleman Saddet Group 6 | 58757050 | MiniLM embeddings + MLP | 0.5769 |
| Raafat Saeed | 58802959 | Word TF-IDF + MLP | 0.5532 |
| Suleman Saddet Group 6 | 58756135 | Word TF-IDF + logistic regression | 0.5333 |
| Luke Stemmerich Premature | 58865372 | submission best | 0.5294 |
| Venkat Repaka | 58784634 | Word TF-IDF + logistic regression | 0.5217 |
| Turrell Taylor | 58594373 | Optimized TF-IDF + logistic regression | 0.5217 |
| Turrell Taylor | 58593612 | Character TF-IDF + logistic regression | 0.5217 |
| Khurram Shafique Blue Cart | 58843928 | Ensemble | 0.5185 |
| Adithi Sunke | 58975424 | run 2 | 0.5128 |
| Suleman Saddet Group 6 | 58758196 | Word + character TF-IDF + calibrated LinearSVC | 0.5075 |
| Elliot Pak | 58648582 | submission run3 | 0.5075 |
| ShaunWS | 58738238 | submission (unscored on Kaggle) | 0.4828 |
| Elliot Pak | 58647381 | submission | 0.4667 |
| William Elder | 58842164 | Word count + logistic regression | 0.4615 |
| Venkat Repaka | 58786388 | submission baseline | 0.4516 |
| Venkat Repaka | 58689043 | submission baseline | 0.4516 |
| Host baseline | — | Random | 0.4500 |
| Host baseline | — | LLM | 0.4444 |
| Turrell Taylor | 58593904 | LSA + logistic regression | 0.4375 |
| Khurram Shafique Blue Cart | 58843891 | MPNet embeddings + MLP | 0.4375 |
| ShaunWS | 58738448 | submission | 0.4286 |
| Adithi Sunke | 58975875 | run 2 revised | 0.4118 |
| Elliot Pak | 58648279 | submission run2 | 0.4000 |
| Luke Stemmerich Premature | 58865116 | submission3 (1) | 0.3200 |
| ShaunWS | 58735546 | submission | 0.2000 |
| Host baseline | — | TF-IDF + logistic regression | 0.1905 |
| Khurram Shafique Blue Cart | 58843909 | Word TF-IDF + logistic regression | 0.1905 |
| Adithi Sunke | 58974889 | run 1 | 0.1905 |
| Luke Stemmerich Premature | 58865009 | submission3 | 0.0000 |
| Host baseline | — | Majority class | 0.0000 |

## Dataset Card Contact

For questions about this dataset, contact codebug@umich.edu or group 8 in ARI 510/410
