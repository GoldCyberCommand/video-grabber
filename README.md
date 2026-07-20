# video-grabber

Simple downloader for YouTube, Facebook, Instagram and TikTok videos — full videos, reels, shorts. A thin zero-dependency Python wrapper around [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Requirements

```sh
brew install yt-dlp ffmpeg
```

## Usage

```sh
python3 grab.py <url> [<url> ...]
```

Examples:

```sh
# a Facebook reel
python3 grab.py "https://www.facebook.com/reel/1858145281980282"

# several at once, mixed platforms
python3 grab.py "https://youtu.be/..." "https://www.tiktok.com/@user/video/..."

# audio only (mp3)
python3 grab.py -a "https://youtu.be/..."

# custom output directory
python3 grab.py -o ~/Desktop "https://www.instagram.com/reel/..."
```

Files are saved to `~/Downloads/video-grabber/<platform>/` by default, named `Title [id].mp4`.

## Notes

- Best available quality is picked automatically and remuxed to `.mp4`.
- `--no-playlist` is always on — pasting a video that belongs to a playlist downloads just that video.
- Private/age-gated content isn't handled (would need browser cookies via yt-dlp's `--cookies-from-browser`).
- If a platform stops working, it's almost always a site change fixed upstream: `brew upgrade yt-dlp`.
- Only download content you have the right to save. Personal use of public content; respect creators and platform terms.
