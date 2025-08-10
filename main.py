import instaloader
import requests
import os
import re

def extract_shortcode(url):
    """
    Extract the Instagram shortcode from the Reel URL.
    
    Args:
        url (str): The URL of the Instagram Reel.
    
    Returns:
        str: The extracted shortcode.
    """
    match = re.search(r'/reel/([^/]+)/', url)
    if match:
        return match.group(1)
    else:
        raise ValueError("Invalid Instagram Reel URL. Ensure it follows the format: https://www.instagram.com/reel/<shortcode>/")

def download_instagram_reel(url, output_path="/Users/pranjalsingh/Downloads"):
    """
    Download an Instagram Reel using instaloader to get the video URL and requests to download it.
    
    Args:
        url (str): The URL of the Instagram Reel.
        output_path (str): Directory to save the downloaded video.
    """
    # Create output directory if it doesn't exist
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    try:
        print("📥 Fetching reel information...")
        shortcode = extract_shortcode(url)
        
        # Initialize Instaloader
        L = instaloader.Instaloader()
        
        # Load the post
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        
        if not post.is_video:
            raise ValueError("The provided URL is not a video Reel.")
        
        video_url = post.video_url
        filename = f"{shortcode}.mp4"
        file_path = os.path.join(output_path, filename)
        
        print(f"📥 Downloading the reel to {file_path}...")
        response = requests.get(video_url, stream=True)
        response.raise_for_status()  # Raise error for bad status codes
        
        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        
        print("✅ Reel downloaded successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("⚠️ Ensure the URL is valid, the Reel is public, and you have the necessary permissions.")

def main():
    # Get Reel URL from user
    reel_url = input("🔗 Enter the public Instagram Reel URL: ")
    
    # Validate URL (basic check)
    if not re.match(r'^https://www\.instagram\.com/reel/[^/]+/', reel_url):
        print("⚠️ Please enter a valid Instagram Reel URL (e.g., https://www.instagram.com/reel/xyz/).")
        return
    
    # Download the Reel
    download_instagram_reel(reel_url)

if __name__ == "__main__":
    main()