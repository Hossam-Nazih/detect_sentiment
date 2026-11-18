import requests
import json

def test_tweet():
    url = 'http://localhost:5000/predictTweet'
    data = {'text': 'I love this product! It is amazing.'}
    headers = {'Content-Type': 'application/json'}
    try:
        response = requests.post(url, data=json.dumps(data), headers=headers)
        print(f"Tweet Prediction: {response.status_code}")
        print(response.json())
    except Exception as e:
        print(f"Tweet Prediction Failed: {e}")

if __name__ == "__main__":
    test_tweet()
