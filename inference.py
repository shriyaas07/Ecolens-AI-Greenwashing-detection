import torch
import torch.nn.functional as F
import json
import re

from transformer_model import MiniTransformer


# ========================
# Configuration
# ========================

MODEL_PATH = "model_weights.pth"
VOCAB_PATH = "vocab.json"
MAX_LEN = 40
EMBEDDING_DIM = 128
NUM_HEADS = 4
FFN_DIM = 256
NUM_LAYERS = 2
NUM_CLASSES = 4
DROPOUT = 0.3


label2id = {
    "measurable": 0,
    "vague": 1,
    "promotional": 2,
    "neutral": 3
}

id2label = {v: k for k, v in label2id.items()}


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# ========================
# Load Vocab
# ========================

with open(VOCAB_PATH, "r") as f:
    vocab = json.load(f)


# ========================
# Load Model
# ========================

model = MiniTransformer(
    vocab_size=len(vocab),
    embedding_dim=EMBEDDING_DIM,
    num_heads=NUM_HEADS,
    ffn_dim=FFN_DIM,
    num_layers=NUM_LAYERS,
    num_classes=NUM_CLASSES,
    max_len=MAX_LEN,
    dropout=DROPOUT
).to(device)

model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
model.eval()


# ========================
# Text Cleaning
# ========================

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9% ]', ' ', text)
    return text


def encode_sentence(sentence):
    sentence = clean_text(sentence)
    tokens = sentence.split()

    ids = [vocab.get(token, vocab["<UNK>"]) for token in tokens]

    if len(ids) < MAX_LEN:
        ids += [vocab["<PAD>"]] * (MAX_LEN - len(ids))
    else:
        ids = ids[:MAX_LEN]

    return torch.tensor([ids]).to(device)


# ========================
# Prediction Function
# ========================

def predict(sentence):
    input_tensor = encode_sentence(sentence)

    with torch.no_grad():
        outputs = model(input_tensor)
        probs = F.softmax(outputs, dim=1)
        confidence, pred = torch.max(probs, dim=1)

    return {
        "label": id2label[pred.item()],
        "confidence": float(confidence.item())
    }


# ========================
# Test Run (Optional)
# ========================

if __name__ == "__main__":
    test_sentence = "We reduced carbon emissions by 18% in FY2023."
    result = predict(test_sentence)
    print(result)