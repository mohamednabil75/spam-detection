from email import policy
from email.parser import BytesParser
from functools import lru_cache
import os 
import pandas as pd
import numpy as np


_PARENT_PATH = __file__ + "/../../"  
_BASE_PATH =  _PARENT_PATH+ "SpamAssassin"
_BASE_PATH = _BASE_PATH.replace("\\","/")
_EASY_HAM_PATH = _BASE_PATH + "/easy_ham/easy_ham"
_HARD_HAM_PATH = _BASE_PATH + "/hard_ham/hard_ham"
_SPAM_PATH = _BASE_PATH + "/spam_2/spam_2"

def load_email_bodies(directory :str) ->list:
    """
    Load the contents of text files in a directory.

    Args:
        directory: path if the directory containing the text files.

    Returns:
        A list of strings, with each string containing one file's contents.
    """
    text_list = []
    for name_folder in  os.listdir(directory):
        rel_directory = directory+"/"+name_folder
        with open(rel_directory, "rb") as f:
            message = BytesParser(policy=policy.default).parse(f)
        body = message.get_body(preferencelist=("plain", "html"))
        try:
            text = body.get_content() if body else ""
        except LookupError:
            text = body.get_payload(decode=True).decode("utf-8", errors="replace")
        text_list.append(text)
    return text_list


def merge_dataset(EmailPaths:list,labels:list)->pd.DataFrame:
    """
    takes list of paths of directories that contains emails text 
    and label of each directory and return pd.Dataframe contains
    two columns one for email content and other for labels
    
    """
    
    if len(EmailPaths) != len(labels):
        raise ("email paths and labels should be same size ")
    merging_df = pd.DataFrame() 
    for i in range(len(EmailPaths)):
        contents = load_email_bodies(EmailPaths[i])
        curr_df = pd.DataFrame(contents, columns=["EmailContent"])
        curr_df["labels"] = np.full(len(curr_df), labels[i])
        merging_df = pd.concat([merging_df,curr_df])
    return merging_df


if __name__ =="__main__":
    paths_of_datasets = [_EASY_HAM_PATH,_HARD_HAM_PATH,_SPAM_PATH]
    labels = [0,0,1]
    df = merge_dataset(paths_of_datasets, labels)
    print(f"df size is {df.shape}")
    print( df["labels"].unique() )
        
        
    