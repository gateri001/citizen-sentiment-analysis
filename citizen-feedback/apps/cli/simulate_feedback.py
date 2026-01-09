import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def simulate(n=200):
    regions = ["Nairobi","Kirinyaga","Mombasa"]
    topics = ["health","education","security","jobs"]
    sentiments = ["positive","neutral","negative"]
    start = datetime.utcnow() - timedelta(days=1)
    rows = []
    for i in range(n):
        ts = start + timedelta(minutes=int(np.random.exponential(scale=30)))
        region = np.random.choice(regions)
        topic = np.random.choice(topics)
        sentiment = np.random.choice(sentiments, p=[0.4,0.3,0.3])
        text = f"{region} citizens talk about {topic} ({sentiment})"
        rows.append((ts.isoformat()+"Z", region, text))
    return pd.DataFrame(rows, columns=["timestamp","region","text"])

if __name__ == "__main__":
    df = simulate(300)
    df.to_csv("data/synthetic_feedback.csv", index=False)
    print("Saved data/synthetic_feedback.csv")
