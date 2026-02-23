import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

def load_data(path="data/intents.csv"):
    df = pd.read_csv(path)
    vectorizer = TfidfVectorizer(max_features=50)
    X = vectorizer.fit_transform(df["query"])
    
    le = LabelEncoder()
    y = le.fit_transform(df["intent"])
    
    return X, y, vectorizer, le