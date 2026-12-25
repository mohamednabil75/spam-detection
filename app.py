
import streamlit as st 
from model import predict


def predict_file():
    file = st.file_uploader("upload file")
    if file:
        if st.button("predict"):
            ans = predict(str(file.read()))
            st.write(ans)

                
    
st.title("detection of email spams")
way = st.radio("enter the way",
               ["enter email in input text","upload file"])
if way =="upload file":
    predict_file()
    
        
        
if way =="enter email in input text":
    email = st.text_area("enter email in input text")
    if st.button("predict"):
        ans = predict(email)
        st.write(ans)

