---
language:
  - en
library_name: scikit-learn
pipeline_tag: text-classification
---

# Model Card for Troubleshooting Sufficiency Classifier

The classifier predicts whether an English-language tech support question includes enough information to begin troubleshooting.

## Model Details

### Model Description

The app adapts Turrell Taylor’s Run 5, Kaggle submission `58594777`. It combines word and character TF-IDF with numeric features that capture troubleshooting cues, then classifies the result using balanced logistic regression.

- **Developed by** Turrell Taylor. The ARI 510 project team adapted the model for deployment.
- **Model type** Binary logistic regression on TF-IDF and troubleshooting features
- **Language** English
- **License** Redistribution terms for the fitted model and adapted code are unconfirmed.

### Model Sources

- [GitHub repository](https://github.com/pintsizedcoder/Troubleshooting-Sufficiency-App)
- [Cloud Run demo](https://troubleshooting-sufficiency-app-552742878997.us-central1.run.app/)

## Uses

### Direct Use

Enter a support question and an optional title to receive a sufficiency label and a model score for insufficient information. The app returns **Insufficient information** at a score of 0.45 or higher.

### Out-of-Scope Use

The course demo is unsuitable for automatically rejecting requests or routing real support tickets. It predicts whether a question contains enough detail to begin troubleshooting.

## Bias, Risks, and Limitations

The model was trained on 64 questions and evaluated on 50. The source forums cover a limited range of support topics, and many labels reflect a single annotator’s judgment. The model can flag a question even when it describes a clear symptom that a support person could start investigating. Its scores have not been calibrated.

### Recommendations

Treat the output as a prompt for human review. Review borderline predictions and consider what details are relevant to the specific problem.

## How to Get Started with the Model

From the app repository, install the dependencies and start Gradio.

```bash
python -m pip install -r requirements.txt
python app.py
```

The app loads `run5.joblib` at startup.

## Training Details

### Training Data

The final pipeline was fitted on the 64 labeled training questions described in the [dataset card](DATASET_CARD.md).

### Training Procedure

#### Preprocessing

The app combines the question title and body to match the training text format. The model uses word unigrams and bigrams, character 3–5-grams, and scaled troubleshooting features such as mentions of errors, software, and troubleshooting attempts.

#### Training Hyperparameters

- **Classifier** Balanced logistic regression with `C=1` and a maximum of 1,500 iterations
- **Model selection** Five folds with five repeats of stratified cross-validation on the training set
- **Troubleshooting feature weight** 0.10
- **Decision threshold** 0.45, fixed during model selection

#### Speeds, Sizes, Times

One warm Cloud Run prediction for the Outlook example took about **0.45 seconds** from browser submission to visible result. The measurement includes the browser and network round trip and excludes initial page load.

## Evaluation

### Testing Data, Factors & Metrics

#### Testing Data

The held-out set comprises 50 questions, including 17 insufficient and 33 sufficient examples. See the [dataset card](DATASET_CARD.md) for details.

#### Factors

Scores are reported across the full test set. The evaluation did not estimate performance separately by forum or software topic.

#### Metrics

The primary metric is binary F1 for class 1, **Insufficient information**. Precision, recall, and accuracy provide additional context.

### Results

| Metric on 50 held-out questions | Result |
|---|---:|
| F1 for insufficient information | 0.6000 |
| Precision for insufficient information | 0.5217 |
| Recall for insufficient information | 0.7059 |
| Accuracy | 0.6800 |

The fitted app pipeline reproduced all 50 labels in Turrell’s submission. It correctly flagged 12 insufficient questions, missed five, and flagged 11 sufficient questions.

## Environmental Impact

The app performs CPU inference on Google Cloud Run in `us-central1`. Training and serving emissions were not measured.

## Technical Specifications

### Model Architecture and Objective

A scikit-learn pipeline merges word and character TF-IDF vectors with scaled troubleshooting features and feeds them into a balanced logistic regression classifier.

### Compute Infrastructure

The app loads a fitted model and serves predictions through Gradio on a CPU. Dependency versions are pinned in the repository’s `requirements.txt`.

## Model Card Contact

For questions about this model, contact codebug@umich.edu or Group 8 in ARI 510/410
