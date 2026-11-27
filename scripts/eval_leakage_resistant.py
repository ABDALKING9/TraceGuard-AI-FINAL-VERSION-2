import json, os, sys, random
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault('TRACEGUARD_SECRET_KEY', 'eval-script-key')

from backend.app.data.ml_training_data import TRAINING_DATA, TRAINING_VERSION

def get_group_key(text):
    words = text.lower().split()
    return tuple(sorted(set(words)))

groups = defaultdict(list)
for i, (text, label) in enumerate(TRAINING_DATA):
    key = get_group_key(text)
    groups[key].append((i, text, label))

random.seed(42)
group_keys = list(groups.keys())
random.shuffle(group_keys)

group_labels = {}
for key in group_keys:
    labels = [l for _,_,l in groups[key]]
    group_labels[key] = 1 if sum(labels) > len(labels)/2 else 0

train_groups = []
test_groups = []
for key in group_keys:
    if random.random() < 0.40:
        test_groups.append(key)
    else:
        train_groups.append(key)

train_texts = []
train_labels = []
test_texts = []
test_labels = []
for key in train_groups:
    for _, text, label in groups[key]:
        train_texts.append(text)
        train_labels.append(label)
for key in test_groups:
    for _, text, label in groups[key]:
        test_texts.append(text)
        test_labels.append(label)

print('train:', len(train_texts), 'test:', len(test_texts))
print('train labels:', Counter(train_labels))
print('test labels:', Counter(test_labels))

pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(lowercase=True, stop_words='english', ngram_range=(1,2), min_df=2, max_df=0.9, max_features=5000)),
    ('clf', LogisticRegression(max_iter=2000, class_weight='balanced')),
])
pipeline.fit(train_texts, train_labels)

test_proba = pipeline.predict_proba(test_texts)[:, 1]
test_pred = (test_proba >= 0.5).astype(int)
print('accuracy:', round(accuracy_score(test_labels, test_pred), 4))
print('precision:', round(precision_score(test_labels, test_pred, zero_division=0), 4))
print('recall:', round(recall_score(test_labels, test_pred, zero_division=0), 4))
print('f1:', round(f1_score(test_labels, test_pred, zero_division=0), 4))
print('cm:', confusion_matrix(test_labels, test_pred).tolist())
try:
    print('roc_auc:', round(roc_auc_score(test_labels, test_proba), 4))
except:
    print('roc_auc: N/A')

result = {
    'methodology': 'group-aware split by sorted keyword set',
    'random_seed': 42,
    'train_samples': len(train_texts),
    'test_samples': len(test_texts),
    'train_labels': dict(Counter(train_labels)),
    'test_labels': dict(Counter(test_labels)),
    'accuracy': round(float(accuracy_score(test_labels, test_pred)), 4),
    'precision_macro': round(float(precision_score(test_labels, test_pred, average='macro', zero_division=0)), 4),
    'recall_macro': round(float(recall_score(test_labels, test_pred, average='macro', zero_division=0)), 4),
    'f1_macro': round(float(f1_score(test_labels, test_pred, average='macro', zero_division=0)), 4),
    'f1_weighted': round(float(f1_score(test_labels, test_pred, average='weighted', zero_division=0)), 4),
    'confusion_matrix': confusion_matrix(test_labels, test_pred).tolist(),
    'false_positives': int(((test_pred==1)&(test_labels==0)).sum()),
    'false_negatives': int(((test_pred==0)&(test_labels==1)).sum()),
}
out_path = Path(__file__).resolve().parents[1] / 'data' / 'group_aware_eval.json'
out_path.write_text(json.dumps(result, indent=2), encoding='utf-8')
print('saved to', out_path)
