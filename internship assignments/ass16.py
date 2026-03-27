import string

# Sample text for testing
text = "Hello!!! This is a SIMPLE text, with punctuation... and some STOPWORDS."

# List of stopwords (basic)
stopwords = ["is", "a", "the", "this", "and", "with", "some"]

def clean_text(text):
    # Step 1: Convert to lowercase
    text = text.lower()
    
    # Step 2: Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Step 3: Tokenize (split into words)
    words = text.split()
    
    # Step 4: Remove stopwords
    cleaned_words = [word for word in words if word not in stopwords]
    
    # Step 5: Join words back
    return " ".join(cleaned_words)

# Apply cleaning
cleaned_text = clean_text(text)

# Output
print("Original Text:\n", text)
print("\nCleaned Text:\n", cleaned_text)
