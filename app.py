import pickle

model = pickle.load(open("phishing_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

print("EMAIL PHISHING DETECTION SYSTEM")

while True:
    email = input("\nEnter Email (or exit): ")

    if email.lower() == "exit":
        break

    email_vec = vectorizer.transform([email])
    result = model.predict(email_vec)[0]

    if result == "phishing":
        print("⚠ PHISHING EMAIL! QUARANTINED")
    else:
        print("✅ SAFE EMAIL")
