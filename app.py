import requests 
import streamlit as st 

_URL = "http://127.0.0.1:8000/predict"

def predict_file():
    file = st.file_uploader("upload file")
    if file:
        if st.button("predict"):
                response = requests.post("http://127.0.0.1:8000/predict",json={
                    "email_content":str(file.read())
                })
                st.write(response.json()["message"])
    
st.title("detection of email spams")
way = st.radio("enter the way",
               ["enter email in input text","upload file"])
if way =="upload file":
    predict_file()
    
        
        
if way =="enter email in input text":
    email = st.text_area("enter email in input text")
    if st.button("predict"):
        response = requests.post(_URL,json={
            "email_content":str(email)
        })
        st.write(response.json()["message"])

