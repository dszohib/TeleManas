def send_to_counselor(query):
    os.makedirs("models", exist_ok=True)
    with open("models/human_queries.log", "a", encoding="utf-8") as f:
        f.write(query + "\n")
    print("Aapki query counselor ko forward kar di gayi hai. Jaldi hi aapko response milega.")