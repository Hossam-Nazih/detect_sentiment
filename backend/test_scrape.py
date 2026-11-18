from youtube_comment_downloader import YoutubeCommentDownloader
import itertools

def get_comments(url):
    downloader = YoutubeCommentDownloader()
    comments = downloader.get_comments_from_url(url, sort_by=0) # 0 for top comments
    
    # Get first 10 comments for testing
    for comment in itertools.islice(comments, 10):
        print(comment['text'])

if __name__ == "__main__":
    # Example video URL (using a popular one that likely has comments)
    url = "https://www.youtube.com/watch?v=jNQXAC9IVRw" 
    try:
        get_comments(url)
        print("Successfully fetched comments")
    except Exception as e:
        print(f"Error fetching comments: {e}")
