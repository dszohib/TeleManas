import os
import joblib
from sklearn.ensemble import RandomForestClassifier
from preprocess import load_data

if __name__ == "__main__":
    os.makedirs("models", exist_ok=True)
    
    X, y, vectorizer, le = load_data()
    
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X, y)
    
    joblib.dump(model, "models/chatbot_model.pkl")
    joblib.dump(vectorizer, "models/vectorizer.pkl")
    joblib.dump(le, "models/label_encoder.pkl")
    
    print("TeleManas Hinglish Chatbot model trained successfully.")