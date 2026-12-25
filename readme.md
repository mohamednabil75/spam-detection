# Spam Email Classification

## Overview
A machine learning project that classifies emails as **Spam** or **Not Spam** using Natural Language Processing (NLP) techniques.

The project uses TF-IDF for text feature extraction and Multinomial Naive Bayes for classification. It also provides an API using FastAPI and a user interface using Streamlit.

## Features
- Email text preprocessing.
- TF-IDF feature extraction.
- Spam and ham email classification.
- REST API using FastAPI.
- Interactive interface using Streamlit.
- Support for email text input and file upload.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- NLTK 
- FastAPI
- Uvicorn
- Streamlit

## Dataset
The project uses the SpamAssassin public email dataset, containing spam and legitimate email messages.

## Installation

Clone the repository:

```bash
git clone https://github.com/mohamednabil75/spam-detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### 1. Run the FastAPI server

```bash
uvicorn model.predict:app --reload --port 8000
```

The API will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 2. Run the Streamlit application

```bash
streamlit run app.py
```

## Machine Learning
- **Feature Extraction:** TF-IDF.
- **Classification Algorithm:** Multinomial Naive Bayes.
- **Text Features:** Unigrams and bigrams.

## Project Structure

```text
project/
├── model/
│   ├── CleaningData.py
│   ├── LoadDataset.py
│   ├── __init__.py
│   ├── best_model.pkl
│   ├── modeling.py
│   ├── predict.py
│   └── vectorizer.pkl
├── .gitignore
├── analysis.ipynb
├── app.py
├── readme.md
└── requirements.txt
```
## Live Demo
  ```link https://spam-detection-application-nabil-e.streamlit.app/ ```
## Author
mohamed nabil
