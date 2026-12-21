from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from LoadDataset import merge_dataset
from CleaningData import pipeline
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import f1_score, recall_score, precision_score 


_PARENT_PATH = __file__ + "/../../"  
_BASE_PATH =  _PARENT_PATH+ "SpamAssassin"
_BASE_PATH = _BASE_PATH.replace("\\","/")
_EASY_HAM_PATH = _BASE_PATH + "/easy_ham/easy_ham"
_HARD_HAM_PATH = _BASE_PATH + "/hard_ham/hard_ham"
_SPAM_PATH = _BASE_PATH + "/spam_2/spam_2"
# 1-load dat_a set
print("info : load dataset")
paths_of_datasets = [_EASY_HAM_PATH,_HARD_HAM_PATH,_SPAM_PATH]
labels = [0,0,1]
df = merge_dataset(paths_of_datasets, labels)


# 2-cleaning data
print("info : cleaning dataset")
df_clean = df.copy()
df_clean["EmailContent"] = list( map(pipeline, df_clean["EmailContent"])) 


# 3-splitting dataset
print("info : splitting dataset")

X = df_clean.EmailContent
y = df.labels
X_train,X_test,y_train,y_test = train_test_split(X,y,
                                                 test_size=0.3,stratify=y,
                                                 shuffle=True)


# 4- TfidfVectorizer
print("info : TFIDF vectorizer")


vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=12,
    max_df=0.95,
    max_features=10000,
)


tf_vectorizer_train = vectorizer.fit_transform(X_train)
tf_vectorizer_test = vectorizer.transform(X_test)


# 5- modeling
print("info : modeling")

model =  MultinomialNB()
params = {
    "alpha":[0.1,0.25,0.5,1,1.5]
}
grid_search = GridSearchCV(model,param_grid=params,cv=5)
grid_search.fit(tf_vectorizer_train,y_train)
best_model = grid_search.best_estimator_


# 6- evaluating model
train_score = best_model.score(tf_vectorizer_train,y_train)
print(f"train score is :{train_score}")

test_score = best_model.score(tf_vectorizer_test,y_test)
print(f"test score is :{test_score}")
y_pred = best_model.predict(tf_vectorizer_test)
print("recall socre is : ", recall_score(y_test,y_pred))
print("precision socre is : ", precision_score(y_test,y_pred))
print("f1 socre is : ", f1_score(y_test,y_pred))



# 7-save model
print("info : saving model")

import pickle 
with open(_PARENT_PATH+"model/best_model.pkl","wb") as f:
    pickle.dump(best_model,f)
with open(_PARENT_PATH+"model/vectorizer.pkl","wb") as f:
    pickle.dump(vectorizer,f)