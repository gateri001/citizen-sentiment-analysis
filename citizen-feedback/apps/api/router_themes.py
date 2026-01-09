from fastapi import APIRouter
import pandas as pd

router = APIRouter()

@router.get("/themes")
def get_themes():
    df = pd.read_csv("apps/rl/artifacts/sentiment.csv")
    themes = {}
    for _, row in df.iterrows():
        for word in ["health","education","security","jobs"]:
            if word in row["text"].lower():
                themes[word] = themes.get(word,0)+1
    return {"themes": themes}
