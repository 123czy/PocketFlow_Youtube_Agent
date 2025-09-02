import re
import requests
from bs4 import BeautifulSoup
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    """Extract YouTube video ID from URL"""
    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11})"
    match = re.search(pattern, url)
    return match.group(1) if match else None


def get_video_info(url):
    """Get video title, transcript and thumbnail"""
    video_id = extract_video_id(url)
    if not video_id:
        return {"error": "Invalid YouTube URL"}

    try:
        # Get title using BeautifulSoup
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        title_tag = soup.find("title")
        title = title_tag.text.replace(" - YouTube", "")

        # Get thumbnail
        thumbnail_url = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"

        # Get transcript - 使用正确的API调用方式
        try:
            # 使用新的API方式
            ytt_api = YouTubeTranscriptApi()
            transcript_snippet = ytt_api.fetch(
                video_id, languages=["de", "en"], preserve_formatting=True
            )

            # 从 FetchedTranscript 对象中提取文本
            # 根据新的API结构，我们需要访问正确的属性
            if hasattr(transcript_snippet, "text"):
                transcript = transcript_snippet.text
            elif hasattr(transcript_snippet, "transcript"):
                transcript = transcript_snippet.transcript
            elif hasattr(transcript_snippet, "content"):
                transcript = transcript_snippet.content
            else:
                # 如果都不行，尝试转换为字符串
                transcript = str(transcript_snippet)

        except Exception as transcript_error:
            return {"error": f"Failed to get transcript: {str(transcript_error)}"}

        return {
            "title": title,
            "transcript": transcript,
            "thumbnail_url": thumbnail_url,
            "video_id": video_id,
        }
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    test_url = "https://www.youtube.com/watch?v=wc9O-9mcObc"
    result = get_video_info(test_url)
    print(f"Title: {result.get('title')}")
    print(f"Transcript: {result.get('transcript', '')[:150]}...")
    print(f"Thumbnail URL: {result.get('thumbnail_url')}")
    print(f"Video ID: {result.get('video_id')}")
