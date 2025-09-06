# scripts/download_imdb.py
from datasets import load_dataset
import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# load imdb raw text dataset
ds = load_dataset("imdb")

# ds['train'] and ds['test'] contain dicts with 'text' and 'label' (0=neg,1=pos)
train = pd.DataFrame(ds['train'])
test = pd.DataFrame(ds['test'])

# map labels to strings
label_map = {0: "negative", 1: "positive"}
train['label'] = train['label'].map(label_map)
test['label'] = test['label'].map(label_map)

train.to_csv("data/train_raw.csv", index=False)
test.to_csv("data/test_raw.csv", index=False)

print("Saved data/train_raw.csv and data/test_raw.csv")
