# Assignment: AI Around Me

ai_apps = {
    "Google Search": "ML analyzes user queries and ranks the most relevant websites.",
    "YouTube Recommendations": "ML studies watch history to suggest videos you may like.",
    "Google Maps": "AI predicts traffic and suggests the fastest route using past data.",
    "Email Spam Filter": "ML identifies spam emails by learning patterns from previous spam messages.",
    "Voice Assistants": "AI uses speech recognition and NLP to understand voice commands.",
    "Online Shopping Recommendations": "ML analyzes browsing and purchase history to suggest products.",
    "Face Unlock": "AI uses image recognition to verify the user's face.",
    "Netflix Recommendations": "ML suggests movies and shows based on viewing history.",
    "Social Media Feed": "AI ranks posts using engagement data like likes and comments.",
    "Autocorrect": "ML predicts and corrects words based on typing patterns."
}

print("AI Around Me – Real Life Applications\n")

count = 1
for app, explanation in ai_apps.items():
    print(f"{count}. {app}")
    print(f"   {explanation}\n")
    count += 1
