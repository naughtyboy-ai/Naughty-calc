def chatbot_response(user_input):
    user_input = user_input.lower()
    
    responses = {
        "hello": "Hello! Kaise ho?",
        "hi": "Hi! Kya haal hai?",
        "kaise ho": "Main theek hoon, aap batao?",
        "bye": "Alvida! Phir milenge.",
        "thank you": "Aapka swagat hai!",
        "thanks": "Koi baat nahi!",
        "kya kar rahe ho": "Main aapke sawaalon ke jawab de raha hoon.",
        "kya haal hai": "Sab theek hai, aap sunao.",
        "mera naam": "Aapka naam kya hai?",
        "tumhara naam kya hai": "Mera naam RAM hai.",
        "help": "Main aapki madad ke liye hoon, kya chahiye?",
        "weather": "Main aaj ka mausam to nahi bata sakta, lekin aap app se check kar sakte hain.",
        "time": "Aaj ki date aur time dekhne ke liye apne phone ka clock dekhiye.",
        "what is your name": "Mera naam RAM hai.",
        "who are you": "Main ek chatbot hoon jo aapki madad karta hoon.",
        "good morning": "Good morning! Aapka din shubh ho.",
        "good night": "Good night! Achhi neend lein.",
        "love": "Pyaar sabse khoobsurat ehsaas hai.",
        "thank you very much": "Aapka bahut bahut shukriya!",
        "sorry": "Koi baat nahi, sab theek ho jayega.",
        "congratulations": "Shabaash! Aapne acha kiya.",
        "what can you do": "Main aapke sawaalon ke jawab de sakta hoon aur aapki madad kar sakta hoon.",
        "who made you": "Mujhe ek programmer ne banaya hai.",
        "joke": "Kya aap joke sunna chahte hain? Kyun nahi! Suno: Ek aadmi doctor ke paas gaya, bola – 'Doctor saab, main bhoolne ki bimaari se pareshaan hoon.' Doctor bola – 'Kab se?' Aadmi bola – 'Kab se kya?'",
        # Ab aap aur entries yahin add kar sakte hain, yeh ek example hai
    }
    
    for key in responses:
        if key in user_input:
            return responses[key]
    return "Mujhe samajh nahi aaya, kripya kuch aur poochiye."

while True:
    user_input = input("Aap: ")
    if user_input.lower() == "exit":
        print("Chatbot: Bye! Chat close kar raha hoon.")
        break
    response = chatbot_response(user_input)
    print("Chatbot:", response)