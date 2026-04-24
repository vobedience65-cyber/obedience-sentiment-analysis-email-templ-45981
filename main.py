import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()
def analyze_sentiment(text):
    scores = sia.polarity_scores(text)
    if scores['compound'] > 0.05:
        return 'Positif'
    elif scores['compound'] < -0.05:
        return 'Négatif'
    else:
        return 'Neutre'
email_text = "J'adore cet article!"
print(analyze_sentiment(email_text))