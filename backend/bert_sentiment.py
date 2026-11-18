from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np

class BertSentimentAnalyzer:
    def __init__(self, model_name="nlptown/bert-base-multilingual-uncased-sentiment"):
        print(f"Loading BERT model: {model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        print("BERT model loaded successfully.")

    def predict(self, text):
        if not text:
            return "Neutral"
            
        # Tokenize and predict
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
        with torch.no_grad():
            outputs = self.model(**inputs)
            
        # Get probabilities
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        score = torch.argmax(probs).item()
        
        # Map score (0-4 stars) to sentiment
        # 0, 1 -> Negative
        # 2 -> Neutral
        # 3, 4 -> Positive
        if score <= 1:
            return "Negative"
        elif score == 2:
            return "Neutral"
        else:
            return "Positive"

    def predict_batch(self, texts):
        results = []
        for text in texts:
            results.append(self.predict(text))
        return results
