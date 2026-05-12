import pandas as pd
import re
import string

df = pd.read_csv("./data/combined_emotion.csv")
df = df.dropna()
df["sentence"] = df["sentence"].astype(str)

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"\d+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["clean_sentence"] = df["sentence"].apply(clean_text)