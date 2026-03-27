# Spam Classifier Thinking

# Features used for spam detection
features = [
    "Presence of spam keywords (free, win, offer)",
    "Number of links in the message",
    "Sender email address",
    "Message length",
    "Use of capital letters or special characters"
]

# Data needed
data_needed = [
    "Collection of spam emails",
    "Collection of normal (non-spam) emails",
    "Labels indicating spam or not spam"
]

# Possible mistakes
mistakes = [
    "Important email may be marked as spam",
    "Spam message may be classified as normal",
    "New spam patterns may not be detected"
]

print("----- Spam Detection System Design -----\n")

print("Features Used:")
for f in features:
    print("-", f)

print("\nData Needed:")
for d in data_needed:
    print("-", d)

print("\nPossible Mistakes:")
for m in mistakes:
    print("-", m)
