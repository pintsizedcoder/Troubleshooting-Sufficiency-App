# Troubleshooting Sufficiency App
## GitHub Repository Links

Public: https://github.com/pintsizedcoder/Troubleshooting-Sufficiency-App/edit/main/README.md

Private (Contains Dataset): https://github.com/pintsizedcoder/Troubleshooting-Sufficiency-App-PRIVATE/new/main?filename=README.md
## Introduction

Does this tech support question give us enough information to start troubleshooting? The app predicts whether a support person has enough detail to begin helping or would need to ask a follow-up question first.

## Usage

[Open the live app on Google Cloud Run](https://troubleshooting-sufficiency-app-552742878997.us-central1.run.app/).

Enter a tech support question and an optional title, then select **Check question**. You can also select a built-in example. Wait for the title and question fields to fill in before clicking **Check question**.

The app returns **Sufficient information** or **Insufficient information**, along with a model score for the insufficient class. A score of **45% or higher** produces the **Insufficient information** label.

### Run locally

Download or clone this repository. From the folder containing `app.py`, run:

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:7860](http://127.0.0.1:7860) in your browser.

### Example

| Title | Question | App output |
|---|---|---|
| Outlook keeps asking for a password | Outlook keeps asking for my password. Can someone help? | **Insufficient information** (45.5% model score) |

The Outlook example is a borderline result because its score is just above the 45% cutoff.

### Use the API

The following example calls the hosted app through its `/check_question` endpoint. To call a local instance, use `http://127.0.0.1:7860`.

```python
from gradio_client import Client

client = Client("https://troubleshooting-sufficiency-app-552742878997.us-central1.run.app/")
label, score = client.predict(
    "Outlook keeps asking for a password",
    "Outlook keeps asking for my password. Can someone help?",
    api_name="/check_question",
)
print(label, score)
```

## Documentation

### How a question becomes a prediction

1. **Format the input.** Gradio collects the title and question body. The app combines them in the same format used during training.
2. **Extract features.** The scikit-learn pipeline uses word and character TF-IDF to represent patterns in the text. It also extracts troubleshooting clues, including mentions of error codes, software, and steps the user already tried.
3. **Score and classify.** A balanced logistic regression model produces a score for **Insufficient information**. The app applies Run 5’s **0.45 threshold** and displays the label and score.

We trained the model on **64 labeled questions** and verified that it reproduced Turrell Taylor’s submitted predictions on **all 50 held-out test questions**. The app loads the fitted model from `run5.joblib` at startup.

### Deployed prediction time

One warm Cloud Run prediction for the built-in Outlook example took approximately **0.45 seconds** from submitting the question to observing the result in the browser. This single measurement includes the browser and network round trip and excludes initial page load.

### Model comparison

| Candidate | Full-test F1 for insufficient information | What it needs to run |
|---|---:|---|
| **Turrell Taylor, Run 5** · TF-IDF, troubleshooting features, and logistic regression | **0.6000** | CPU and a fitted scikit-learn pipeline |
| Turrell Taylor, Run 2 · TF-IDF and balanced logistic regression | 0.5946 | CPU and a simpler pipeline without the extra troubleshooting features |
| Suleman Saddet, Run 2 · MiniLM embeddings and MLP | 0.5769 | CPU, a pretrained MiniLM encoder, and the classifier |

We chose **Turrell Taylor’s Run 5** because it had the highest full-test F1 and ran on a CPU without a paid API. Its lead over Run 2 was small. The added features fit the task because details like error codes and attempted fixes can help someone decide whether they have enough information to begin troubleshooting.

## Contributions

Our team collected and annotated the troubleshooting questions, prepared the training and test splits, hosted the Kaggle competition, and scored the submissions on the full test set. We adapted **Turrell Taylor’s Run 5 notebook** into a Gradio app and verified that it reproduced his submitted predictions. We used **Gradio** for the browser interface, **scikit-learn** for the classification pipeline, and **Google Cloud Run** to host the app.

## Limitations

- **The model can flag a question that already has enough detail to start troubleshooting.** For the test question *Narrated PowerPoint exporting to MP4 — No sound*, Run 5 predicted **Insufficient information** at **55.5%**, while the dataset label was **Sufficient information**. The post describes a specific symptom and when it occurs. It leaves out the PowerPoint version and which checks Microsoft ran, which may have contributed to the prediction.
- **Some labels reflect one person’s judgment.** The PowerPoint question was missed by **25 of 27 Kaggle-scored runs**. One annotator labeled it, so we can’t tell whether other annotators would have agreed with the label.
- **The test set is small.** We evaluated the model on 50 questions. Performance may differ on new support topics.
