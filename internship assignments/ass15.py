import re
import string

# Sample 20 messy sentences
sentences = [
    "Heyyyy brooo!!! 😂😂",
    "I luv this sooo much ❤️",
    "Wat r u doing??",
    "This is gr8!!!",
    "OMG!!! That’s amazng 😍",
    "LOL that was funny 😂",
    "Gud mrng everyone",
    "I cant beleive this!!",
    "Thx for ur help 🙏",
    "Btw, I’ll b late",
    "This movie is lit 🔥",
    "Plz send me d file",
    "Hiiiii!!! How r u??",
    "I hv no idea 😅",
    "Thats sooo coool 😎",
    "Ur work is awsm",
    "I didnt undrstand",
    "C u soon!!",
    "Y r they l8?",
    "Okiee 👍"
]

# Slang dictionary
slang_dict = {
    "luv": "love", "gr8": "great", "omg": "oh my god", "lol": "laughing",
    "gud": "good", "mrng": "morning", "thx": "thanks", "ur": "your",
    "btw": "by the way", "plz": "please", "d": "the", "hv": "have",
    "awsm": "awesome", "c": "see", "u": "you", "r": "are", "l8": "late"
}

# Stopwords list (basic)
stopwords = ["is", "a", "the", "this", "that", "was", "for", "me"]

def clean_text(text):
    # Lowercase
    text = text.lower()
    
    # Remove emojis (simple regex)
    text = re.sub(r'[^\x00-\x7F]+', '', text)
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Replace slang
    words = text.split()
    words = [slang_dict.get(word, word) for word in words]
    
    # Remove repeated letters (soooo → soo)
    words = [re.sub(r'(.)\1+', r'\1\1', word) for word in words]
    
    # Remove stopwords
    words = [word for word in words if word not in stopwords]
    
    return " ".join(words)

# Apply cleaning
print("Original vs Cleaned Text:\n")

for s in sentences:
    cleaned = clean_text(s)
    print(f"Original: {s}")
    print(f"Cleaned: {cleaned}\n")
