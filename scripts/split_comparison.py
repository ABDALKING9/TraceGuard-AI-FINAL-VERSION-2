import json, random, os, sys
from pathlib import Path
from collections import Counter
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.app.data.ml_training_data import TRAINING_DATA

texts = [t for t,_ in TRAINING_DATA]
labels = [l for _,l in TRAINING_DATA]

def eval_split(test_size, seed):
    Xtr, Xte, ytr, yte = train_test_split(texts, labels, test_size=test_size, random_state=seed, stratify=labels)
    pipe = Pipeline([('tfidf', TfidfVectorizer(lowercase=True, stop_words='english', ngram_range=(1,2), min_df=2, max_df=0.9, max_features=5000)),
                     ('clf', LogisticRegression(max_iter=2000, class_weight='balanced'))])
    pipe.fit(Xtr, ytr)
    pred = pipe.predict(Xte)
    return {
        'test_size': test_size, 'seed': seed,
        'train': len(Xtr), 'test': len(Xte),
        'train_labels': dict(Counter(ytr)), 'test_labels': dict(Counter(yte)),
        'accuracy': round(float(accuracy_score(yte, pred)),4),
        'precision_macro': round(float(precision_score(yte, pred, average='macro', zero_division=0)),4),
        'recall_macro': round(float(recall_score(yte, pred, average='macro', zero_division=0)),4),
        'f1_macro': round(float(f1_score(yte, pred, average='macro', zero_division=0)),4),
        'confusion_matrix': confusion_matrix(yte, pred).tolist(),
        'fp': int(((pred==1)&(np.array(yte)==0)).sum()),
        'fn': int(((pred==0)&(np.array(yte)==1)).sum()),
    }

r80 = eval_split(0.2, 42)
r60 = eval_split(0.4, 42)
report = {'80_20': r80, '60_40': r60}
Path('data/split_comparison.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
