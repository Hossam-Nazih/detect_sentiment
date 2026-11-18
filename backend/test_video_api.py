import requests
import json

def test_video_analysis():
    url = 'http://localhost:5000/predictYTVideo'
    # Using the same video URL as before
    data = {'url': 'https://www.youtube.com/watch?v=jNQXAC9IVRw'}
    headers = {'Content-Type': 'application/json'}
    try:
        response = requests.post(url, data=json.dumps(data), headers=headers)
        print(f"Video Analysis Status: {response.status_code}")
        print(response.json())
    except Exception as e:
        print(f"Video Analysis Failed: {e}")

if __name__ == "__main__":
    test_video_analysis()
