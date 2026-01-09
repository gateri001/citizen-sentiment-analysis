from fastapi import APIRouter
import pandas as pd

router = APIRouter()

@router.get("/sentiment")
def get_sentiment(region: str = None):
    df = pd.read_csv("apps/rl/artifacts/sentiment.csv")
    if region:
        df = df[df["region"]==region]
    summary = df["sentiment"].value_counts().to_dict()
    return {"region": region or "all", "summary": summary}
