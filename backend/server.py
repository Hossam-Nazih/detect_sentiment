from flask import Flask, request, jsonify
from flask_cors import CORS
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk.corpus import stopwords
from googletrans import Translator
from youtube_comment_downloader import YoutubeCommentDownloader
import itertools
import joblib
from bert_sentiment import BertSentimentAnalyzer

app = Flask(__name__)
# Allow all origins for all routes to prevent CORS issues
CORS(app, resources={r"/*": {"origins": "*"}})

# Initialize BERT Analyzer
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

# Configure Gemini API
GENAI_API_KEY = os.getenv("GEMINI_API_KEY")
if GENAI_API_KEY:
    genai.configure(api_key=GENAI_API_KEY)
    model = genai.GenerativeModel('gemini-pro-latest')
else:
    print("WARNING: GEMINI_API_KEY not found in environment variables.")
    model = None

print("Initializing BERT Analyzer...")
print("Initializing BERT Analyzer...")
bert_analyzer = BertSentimentAnalyzer()
print("BERT Analyzer Initialized.")

# Keep VADER for compatibility/extra scoring
sentiments = SentimentIntensityAnalyzer()

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()
translator = Translator()

stop_words = stopwords.words('english')

def clean_review(review):
    review = " ".join(word for word in review.split() if word not in stop_words)
    return review

def preprocess_text(text):
    text = ' '.join([stemmer.stem(word) for word in text.split()])
    text = ' '.join([lemmatizer.lemmatize(word) for word in text.split()])
    return text

@app.route('/predictTweet', methods=['POST'])
def predict_sentiment():
    try:
        data=request.get_json()
        user_input = data['text']
        user_input = translator.translate(user_input, src='auto', dest='en').text
        # Removed length filter to keep words like "bad", "sad", etc.
        cleaned_tweet = user_input.lower()
        
        # Use BERT for prediction
        sentiment_label = bert_analyzer.predict(cleaned_tweet)
        
        vader_scores = sentiments.polarity_scores(cleaned_tweet)
        return jsonify({'sentiment': sentiment_label, 'vader_score': vader_scores})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/predictYT', methods=["POST"])
def predict_sentimentYT():
        try:
         data = request.get_json()
         comment = data['comment']

         comment = translator.translate(comment, src='auto', dest='en').text
         # Removed length filter
         cleaned_comment = comment.lower()

         # Use BERT for prediction
         label = bert_analyzer.predict(cleaned_comment)

         vader_scores = sentiments.polarity_scores(cleaned_comment)

         return jsonify({'sentiment': label, 'vader_score': vader_scores})
        except Exception as e:
         return jsonify({'error': str(e)})

@app.route('/predictYTVideo', methods=["POST"])
def predict_sentimentYTVideo():
    try:
        data = request.get_json()
        video_url = data['url']
        
        downloader = YoutubeCommentDownloader()
        comments = downloader.get_comments_from_url(video_url, sort_by=0)
        
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        # Analyze first 50 comments
        for comment in itertools.islice(comments, 50):
            text = comment['text']
            # Basic preprocessing
            cleaned_text = text.lower()
            
            if not cleaned_text:
                continue
                
            # Use BERT for prediction
            sentiment = bert_analyzer.predict(cleaned_text)
            
            if sentiment == "Positive":
                positive_count += 1
            elif sentiment == "Negative":
                negative_count += 1
            else:
                neutral_count += 1
                
        total = positive_count + negative_count + neutral_count
        if total == 0:
             return jsonify({'error': 'No comments found or analyzed'})

        return jsonify({
            'positive_percent': (positive_count / total) * 100,
            'negative_percent': (negative_count / total) * 100,
            'neutral_percent': (neutral_count / total) * 100,
            'total_analyzed': total
        })
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/predictFacebook', methods=["POST"])
def predict_sentimentFacebook():
    try:
        data=request.get_json()
        text = data['text']
        # Basic preprocessing similar to training
        text = str(text).lower()
        
        # Use BERT for prediction
        label = bert_analyzer.predict(text)
        
        # Vader scores for extra detail
        vader_scores = sentiments.polarity_scores(text)
        
        return jsonify({'sentiment': label, 'vader_score': vader_scores})
    except Exception as e:
        return jsonify({'error': str(e)})
    
@app.route('/generateReply', methods=["POST"])
def generate_reply():
    try:
        data = request.get_json()
        text = data.get('text', '').lower()
        sentiment = data.get('sentiment', '')

        print(f"Generating reply for: '{text}' with sentiment: '{sentiment}'")
        if not model:
            print("Model is not initialized.")
            return jsonify({'reply': "I'm unavailable right now, but thank you for your feedback!"})

        prompt = f"""You are a helpful and professional social media manager. 
        Generate a short, engaging, and relevant reply to the following user comment.
        The sentiment of the comment is: {sentiment}.
        
        User Comment: "{text}"
        
        Reply:"""
        
        response = model.generate_content(prompt)
        reply = response.text.strip()
        print(f"Generated reply: {reply}")

        return jsonify({'reply': reply})
    except Exception as e:
        print(f"Error generating reply: {e}")
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
