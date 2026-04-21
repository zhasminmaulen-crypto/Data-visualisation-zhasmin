from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    df = pd.read_csv(file.file)

    numeric = df.select_dtypes(include=np.number)

    insights = []

    insights.append(f"Dataset contains {df.shape[0]} rows and {df.shape[1]} columns")

    if "depression_label" in df.columns:
        rate = df["depression_label"].mean()
        insights.append(f"Depression rate: {rate:.2%}")

    if "daily_social_media_hours" in df.columns:
        insights.append(f"Avg social media usage: {df['daily_social_media_hours'].mean():.2f} hours")

    correlation = {}
    if len(numeric.columns) > 1:
        corr = numeric.corr().fillna(0)
        correlation = corr.to_dict()

    histograms = {}
    for col in numeric.columns:
        histograms[col] = df[col].tolist()

    return {
        "shape": df.shape,
        "columns": df.columns.tolist(),
        "preview": df.head(10).to_dict(orient="records"),
        "insights": insights,
        "correlation": correlation,
        "histograms": histograms
    }