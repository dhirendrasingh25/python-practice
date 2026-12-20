from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/margin")
def margin(revenue: float, cost: float):
    margin = (revenue - cost) / revenue * 100
    return {"margin": margin}


class Review(BaseModel):
    text: str
    
class Sentiment(BaseModel):
    label: str
    score: float
    
    

@app.post("/sentiment")
def analyze_sentiment(review: Review):
    response = client.interactions.create(
        model="gemini-helium",
        input=f"""
        You are a sentiment analysis model.
        Analyze the sentiment of the following text and return a JSON object
        with:
        - sentiment: positive, negative, or neutral
        - confidence: a score between 0 and 1

        Text: {review.text}
        """,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Sentiment.model_json_schema()
        }
    )

    result = Sentiment.model_validate_json(response.output_text)

    return result

