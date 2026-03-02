# Install nltk vader_lexicon if not already installed
nltk.download('vader_lexicon')
import requests

from nltk.sentiment import SentimentIntensityAnalyzer
# Download th dataset from Dropbox
url = "https://www.dropbox.com/scl/fi/w937d5gtkztw5ntztphb6/5000tweets.csv?rlkey=e5conogzw61vu2jht733pllai&st=7tdpcegm&dl=1"
response = requests.get(url)
with open('5000tweets.csv', 'wb') as file:
    file.write(response.content)
# Load the dataset
tweets = pd.read_csv('5000tweets.csv')
# Preprocess the data
tweets['text'] =
tweets['text'].str.replace(r'http\S+|www.\S+', '', regex=True)  # Removing URLs
tweets['text'] = tweets['text'].str.replace(r'@\S+', '', regex=True)  # Removing mentions
tweets['text'] = tweets['text'].str.replace(r'#', '', regex=True)  # Removing hashtag symbol
tweets['text'] = tweets['text'].str.lower()  # Convert text to lowercase