import os
import pandas as pd

# Sample dataset of Hinglish queries and intents
data = [
    ["Mujhe anxiety ho rahi hai", "anxiety"],
    ["Mujhe depression lag raha hai", "depression"],
    ["Mujhe neend nahi aati", "sleep_problem"],
    ["Mujhe stress ho raha hai", "stress"],
    ["Mujhe kaam ka pressure hai", "stress"],
    ["Main udaas hoon", "depression"],
    ["Mujhe kaise relax karu?", "stress"],
    ["Mera mood kharab hai", "depression"],
    ["Mujhe help chahiye", "general_help"],
    ["Mujhe zyada tension hai", "stress"]
]

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(data, columns=["query","intent"])
    df.to_csv("data/intents.csv", index=False)
    print("Hinglish intents dataset generated successfully.")