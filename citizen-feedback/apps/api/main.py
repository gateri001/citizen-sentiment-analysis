from fastapi import FastAPI
from . import router_sentiment, router_themes

app = FastAPI(title="Citizen Feedback Sentiment API")

@app.get("/health")
def health():
    return {"status":"ok"}

app.include_router(router_sentiment.router)
app.include_router(router_themes.router)
