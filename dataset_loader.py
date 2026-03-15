import pandas as pd
import torch
import re
from sklearn.model_selection import train_test_split
from torch.utils.data import Dataset


# Label mapping
label2id = {
    "measurable": 0,
    "vague": 1,
    "promotional": 2,
    "neutral": 3
}


# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9% ]', ' ', text)
    return text


# Load dataset
def load_data(csv_path):
    df = pd.read_csv(csv_path)

    sentences = df["sentence"].tolist()
    labels = df["label"].map(label2id).tolist()

    return sentences, labels


# Build vocabulary
def build_vocab(sentences):
    vocab = {"<PAD>": 0, "<UNK>": 1}

    for sentence in sentences:
        sentence = clean_text(sentence)
        for word in sentence.split():
            if word not in vocab:
                vocab[word] = len(vocab)

    return vocab


# Encode sentence
def encode(sentence, vocab, max_len=40):
    sentence = clean_text(sentence)
    tokens = sentence.split()

    ids = [vocab.get(token, vocab["<UNK>"]) for token in tokens]

    if len(ids) < max_len:
        ids += [vocab["<PAD>"]] * (max_len - len(ids))
    else:
        ids = ids[:max_len]

    return ids


# Custom Dataset
class ESGDataset(Dataset):
    def __init__(self, X, y):
        self.X = X
        self.y = y

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]


# Full preprocessing pipeline
def prepare_dataloaders(csv_path, batch_size=16, max_len=40):
    sentences, labels = load_data(csv_path)

    vocab = build_vocab(sentences)

    encoded = [encode(s, vocab, max_len) for s in sentences]

    X = torch.tensor(encoded)
    y = torch.tensor(labels)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    train_dataset = ESGDataset(X_train, y_train)
    test_dataset = ESGDataset(X_test, y_test)

    train_loader = torch.utils.data.DataLoader(
        train_dataset, batch_size=batch_size, shuffle=True
    )

    test_loader = torch.utils.data.DataLoader(
        test_dataset, batch_size=batch_size, shuffle=False
    )

    return train_loader, test_loader, vocab, len(vocab), y_train