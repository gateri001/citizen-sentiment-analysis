import pandas as pd
from textblob import TextBlob

def analyze(text):
    score = TextBlob(text).sentiment.polarity
    if score > 0.1: return "positive"
    elif score < -0.1: return "negative"
    else: return "neutral"

if __name__ == "__main__":
    df = pd.read_csv("data/synthetic_feedback.csv")
    df["sentiment"] = df["text"].apply(analyze)
    df.to_csv("apps/rl/artifacts/sentiment.csv", index=False)
    print(df.head())
