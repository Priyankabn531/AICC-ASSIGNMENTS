import string
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
import nltk

# Download required resources (run once)
nltk.download('punkt')
nltk.download('stopwords')

# Input text
text = "I am learning NLP and it is very exciting!!!"

# 1. Convert to lowercase
text = text.lower()

# 2. Remove punctuation
text = text.translate(str.maketrans('', '', string.punctuation))

# 3. Tokenize text
tokens = word_tokenize(text)

# 4. Remove stopwords
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word not in stop_words]

# 5. Apply stemming
ps = PorterStemmer()
stemmed_words = [ps.stem(word) for word in filtered_tokens]

# Output
print("Final Output:", stemmed_words)
