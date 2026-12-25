

import pickle
from model.CleaningData import pipeline
with open("./model/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)
with open("./model/best_model.pkl", "rb") as file:
    model = pickle.load(file)





def predict(email_content:str):
    cleaned_email = pipeline(email_content)
    vectorized_email = vectorizer.transform([cleaned_email])
    y_predict = model.predict(vectorized_email)

    if y_predict ==1 :
        is_spam = "spam"
    else:
        is_spam = "not spam"
        
    return is_spam
