import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

from transformer_model import MiniTransformer
from dataset_loader import prepare_dataloaders


# ========================
# Configuration
# ========================

CSV_PATH = "labeled_dataset.csv"
BATCH_SIZE = 16
MAX_LEN = 40
EPOCHS = 15
LEARNING_RATE = 0.0005
EMBEDDING_DIM = 128
NUM_HEADS = 4
FFN_DIM = 256
NUM_LAYERS = 2
NUM_CLASSES = 4
DROPOUT = 0.3


# ========================
# Device
# ========================

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# ========================
# Load Data
# ========================

train_loader, test_loader, vocab, vocab_size, y_train = prepare_dataloaders(
    CSV_PATH,
    batch_size=BATCH_SIZE,
    max_len=MAX_LEN
)

# Save vocabulary
with open("vocab.json", "w") as f:
    json.dump(vocab, f)


# ========================
# Model Initialization
# ========================

model = MiniTransformer(
    vocab_size=vocab_size,
    embedding_dim=EMBEDDING_DIM,
    num_heads=NUM_HEADS,
    ffn_dim=FFN_DIM,
    num_layers=NUM_LAYERS,
    num_classes=NUM_CLASSES,
    max_len=MAX_LEN,
    dropout=DROPOUT
).to(device)


# ========================
# Loss & Optimizer
# ========================

class_counts = np.bincount(y_train.numpy())
class_weights = torch.tensor(
    1.0 / class_counts,
    dtype=torch.float
).to(device)

criterion = nn.CrossEntropyLoss(weight=class_weights)
optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)


# ========================
# Training Loop
# ========================

for epoch in range(EPOCHS):
    model.train()
    total_loss = 0

    for X_batch, y_batch in train_loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)

        optimizer.zero_grad()
        outputs = model(X_batch)
        loss = criterion(outputs, y_batch)
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1}/{EPOCHS}, Loss: {total_loss:.4f}")


# ========================
# Save Model
# ========================

torch.save(model.state_dict(), "model_weights.pth")


# ========================
# Evaluation
# ========================

model.eval()
all_preds = []
all_labels = []

with torch.no_grad():
    for X_batch, y_batch in test_loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)

        outputs = model(X_batch)
        preds = torch.argmax(outputs, dim=1)

        all_preds.extend(preds.cpu().tolist())
        all_labels.extend(y_batch.cpu().tolist())


accuracy = accuracy_score(all_labels, all_preds)
print("Test Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(all_labels, all_preds))


# ========================
# Confusion Matrix
# ========================

cm = confusion_matrix(all_labels, all_preds)

plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("confusion_matrix.png")
plt.show()