import joblib
from human_handoff import send_to_counselor

model = joblib.load("models/chatbot_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")
le = joblib.load("models/label_encoder.pkl")

responses = {
    "anxiety": "Aapko anxiety lag rahi hai. Deep breathing try karein aur relax hone ki koshish karein.",
    "depression": "Aap depressed feel kar rahe hain. Apne friends ya family se baat karein, aur agar zarurat ho to counselor se contact karein.",
    "sleep_problem": "Neend ki problem ke liye raat ko screen time kam karein aur consistent schedule maintain karein.",
    "stress": "Stress reduce karne ke liye short breaks lein aur exercise karein.",
    "general_help": "Aap apni problem share karein, main aapki madad karne ki koshish karunga."
}

def predict_intent(query):
    X = vectorizer.transform([query])
    pred = model.predict(X)[0]
    intent = le.inverse_transform([pred])[0]
    return intent

def chat():
    print("Welcome to TeleManas Hinglish Mental Health Chatbot!")
    print("Type 'exit' to quit.")
    
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break
        
        intent = predict_intent(query)
        if intent in responses:
            print("Bot:", responses[intent])
        else:
            print("Bot: Sorry, main is problem ko solve nahi kar pa raha. Counselor se baat karte hain.")
            send_to_counselor(query)

if __name__ == "__main__":
    chat()