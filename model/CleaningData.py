"""Preprocessing helpers for email spam classification."""


import re
import pickle
from nltk.corpus import stopwords
import nltk


_EMAIL_PATTERN = re.compile(r"/b[/w.+-]+@[/w.-]+/.[A-Za-z]{2,}/b")
_HTML_TAG_PATTERN = re.compile(r"<[^>]*>")

nltk.download("stopwords")
english_stopwords = set(stopwords.words("english"))

def lowercasing(text : str )->str :
    """
    takes string convert it to lower casing
    
    """
    return text.lower()




def remove_html_tags(text: str) -> str:
    """Remove HTML tags while retaining the surrounding text."""
    return _HTML_TAG_PATTERN.sub(" ", text)



def replace_email_addresses(text: str) -> str:
    """Replace email addresses with a marker."""
    return _EMAIL_PATTERN.sub(" EMAIL ", text)


def remove_stop_words(text : str )->str :
    """
    takes list of texts and remove stop words from it and return list
    make sure the input string is in lowercase
    
    """
    words = re.findall(r"[a-z]+|/", text.lower())
    return " ".join(word for word in words if word not in english_stopwords)


def pipeline(text: str ) -> str:
    """Clean one email body for spam classification."""
    text = lowercasing(text)
    text = replace_email_addresses(text)
    text = remove_stop_words(text) 
    text = remove_html_tags(text) 

    return text


    
