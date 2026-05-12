from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_NAME = "MilaNLProc/xlm-emo-t"
SAVE_PATH = "./emotion_model"

print("Downloading model...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME,
    use_fast=False
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME
)

print("Saving model locally...")

tokenizer.save_pretrained(SAVE_PATH)
model.save_pretrained(SAVE_PATH)

print("Done!")