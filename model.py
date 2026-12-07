"""Adapted from Turrell Taylor's TSC_Run5_Colab notebook."""

import re

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import StandardScaler

SEED = 20261119
THRESHOLD = 0.45
PATTERNS = (
    r'\b(?:tried|attempted|rebooted|restarted|reinstalled|checked|verified|tested|updated|replaced|disabled|enabled)\b',
    r'\b(?:error|failed|failure|crash|broken|issue|problem|doesn.t work|not working|help)\b',
    r'\b(?:windows|macos|linux|outlook|exchange|office|android|ios|server|browser|client)\b',
    r'\b(?:version|build|update|installed|device|model|network|vpn)\b',
    r'(?:0x[0-9a-f]+|\b[45]\d\d\b|\berr[_ -]\w+|exception|traceback)',
    r'(?:[a-z]:\\|/usr/|/var/|https?://|\b\d{1,3}(?:\.\d{1,3}){3}\b)',
    r'\b(?:how|what|why|where|when|anyone|please)\b',
)


class MetaFeatures(TransformerMixin, BaseEstimator):
    def fit(self, texts, labels=None):
        return self

    def transform(self, texts):
        features = []
        for text in texts:
            lower = text.lower()
            words = re.findall(r'\b\w+\b', lower)
            counts = [len(re.findall(pattern, lower)) for pattern in PATTERNS]
            summary = [
                len(text), len(words), text.count('\n'), text.count('?'),
                sum(char.isdigit() for char in text),
                sum(count > 0 for count in counts),
            ]
            features.append([
                *np.log1p(summary), *np.log1p(counts),
                float('title:' in lower), float('question:' in lower),
                np.log1p(len(set(words))),
            ])
        return np.asarray(features, dtype=float)


class ToSparse(TransformerMixin, BaseEstimator):
    def fit(self, values, labels=None):
        self.fitted_ = True
        return self

    def transform(self, values):
        return csr_matrix(values)


def make_model(weight):
    features = [
        ('char', TfidfVectorizer(
            analyzer='char', ngram_range=(3, 5), min_df=2,
            max_features=15000, sublinear_tf=True,
        )),
        ('word', TfidfVectorizer(
            analyzer='word', ngram_range=(1, 2), min_df=1,
            max_features=12000, sublinear_tf=True, strip_accents='unicode',
        )),
    ]
    if weight:
        features.append(('meta', Pipeline([
            ('features', MetaFeatures()),
            ('scale', StandardScaler()),
            ('sparse', ToSparse()),
        ])))
    return Pipeline([
        ('features', FeatureUnion(
            features, transformer_weights={'meta': weight} if weight else None,
        )),
        ('clf', LogisticRegression(
            C=1, class_weight='balanced', max_iter=1500, random_state=SEED,
        )),
    ])


def train_model(path):
    train = pd.read_csv(path)
    if not {'text', 'sufficiency'}.issubset(train.columns):
        raise ValueError('Use the original Kaggle train.csv with text and sufficiency columns.')
    if len(train) != 64 or train.sufficiency.value_counts().to_dict() != {0: 42, 1: 22}:
        raise ValueError('Expected the original 64 training rows with 42 sufficient and 22 insufficient labels.')
    texts = train.text.fillna('').astype(str).to_numpy()
    labels = train.sufficiency.to_numpy(int)
    cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=SEED)
    scores = {}
    for weight in (0, 0.10, 0.20, 0.35):
        probabilities = np.zeros((5, len(labels)))
        for fold, (fit, validate) in enumerate(cv.split(texts, labels)):
            model = make_model(weight).fit(texts[fit], labels[fit])
            probabilities[fold // 5, validate] = model.predict_proba(texts[validate])[:, 1]
        scores[weight] = round(float(np.mean([
            f1_score(labels, repeat >= THRESHOLD) for repeat in probabilities
        ])), 5)

    best_weight = max((0.10, 0.20, 0.35), key=scores.__getitem__)
    weight = best_weight if scores[best_weight] >= scores[0] + 0.01 else 0
    return make_model(weight).fit(texts, labels), weight


def predict_question(model, title, body):
    if not isinstance(title, str) or not isinstance(body, str):
        raise ValueError('Enter a title and question as text.')
    if not body.strip():
        raise ValueError('Enter the question body.')
    if len(title) + len(body) > 20000:
        raise ValueError('Use 20,000 characters or fewer across the title and question.')
    text = f'Title: {title.strip()}\n\nQuestion:\n{body.strip()}'
    probability = float(model.predict_proba([text])[0, 1])
    label = 'Insufficient information' if probability >= THRESHOLD else 'Sufficient information'
    return label, f'{probability:.1%}'
