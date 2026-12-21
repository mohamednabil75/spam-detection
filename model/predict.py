
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
from model.CleaningData import pipeline
app = FastAPI()
with open("./model/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)
with open("./model/best_model.pkl", "rb") as file:
    model = pickle.load(file)


class EmailContent(BaseModel):
    email_content: str

@app.get("/health")
def health():
    return "working fine"

@app.post("/predict")
def home(email_content:EmailContent):
    cleaned_email = pipeline(email_content.email_content)
    vectorized_email = vectorizer.transform([cleaned_email])
    y_predict = model.predict(vectorized_email)

    if y_predict ==1 :
        is_spam = "spam"
    else:
        is_spam = "not spam"
        
    return {"message": str(is_spam)}
