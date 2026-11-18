from bert_sentiment import BertSentimentAnalyzer
import time

def verify():
    print("Initializing BERT Analyzer (this may take a moment to download the model)...")
    start_time = time.time()
    analyzer = BertSentimentAnalyzer()
    print(f"Initialization took {time.time() - start_time:.2f} seconds.")

    test_cases = [
        "I absolutely love this product! It's amazing.",
        "This is the worst experience I've ever had.",
        "It's okay, nothing special.",
        "I am very happy with the service.",
        "Terrible, would not recommend."
    ]

    print("\nRunning test cases:")
    for text in test_cases:
        sentiment = analyzer.predict(text)
        print(f"Text: '{text}' -> Sentiment: {sentiment}")

if __name__ == "__main__":
    verify()
