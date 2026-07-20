#!/usr/bin/env python3
"""grab.py — download videos from YouTube, Facebook, Instagram and TikTok.

Thin wrapper around yt-dlp with sensible defaults:
  - best available quality, merged to .mp4
  - single video only (never drags in a whole playlist/channel)
  - files land in ~/Downloads/video-grabber/<platform>/

Usage:
  python3 grab.py <url> [<url> ...]
  python3 grab.py -a <url>          # audio only (mp3)
  python3 grab.py -o /some/dir <url>

Requires: yt-dlp and ffmpeg on PATH (brew install yt-dlp ffmpeg).
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_OUT = Path.home() / "Downloads" / "video-grabber"

PLATFORMS = {
    "youtube.com": "youtube",
    "youtu.be": "youtube",
    "facebook.com": "facebook",
    "fb.watch": "facebook",
    "instagram.com": "instagram",
    "tiktok.com": "tiktok",
}


def platform_for(url: str) -> str:
    for domain, name in PLATFORMS.items():
        if domain in url:
            return name
    return "other"


def download(url: str, out_root: Path, audio_only: bool) -> bool:
    out_dir = out_root / platform_for(url)
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--restrict-filenames",
        "-o", str(out_dir / "%(title).120B [%(id)s].%(ext)s"),
    ]
    if audio_only:
        cmd += ["-x", "--audio-format", "mp3"]
    else:
        # best video+audio, remuxed into an mp4 container for compatibility
        cmd += ["-f", "bv*+ba/b", "--remux-video", "mp4"]
    cmd.append(url)

    print(f"\n==> {url}  ({platform_for(url)})")
    result = subprocess.run(cmd)
    return result.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download videos/reels from YouTube, Facebook, Instagram, TikTok."
    )
    parser.add_argument("urls", nargs="+", help="one or more video/reel URLs")
    parser.add_argument("-a", "--audio", action="store_true",
                        help="extract audio only (mp3)")
    parser.add_argument("-o", "--out", type=Path, default=DEFAULT_OUT,
                        help=f"output directory (default: {DEFAULT_OUT})")
    args = parser.parse_args()

    for tool in ("yt-dlp", "ffmpeg"):
        if shutil.which(tool) is None:
            print(f"error: {tool} not found — install with: brew install {tool}",
                  file=sys.stderr)
            return 1

    failed = [u for u in args.urls if not download(u, args.out, args.audio)]

    print()
    if failed:
        print("Failed:")
        for u in failed:
            print(f"  {u}")
        print("\nIf a site recently changed, update the extractor first:"
              "\n  brew upgrade yt-dlp")
        return 1
    print(f"Done — saved under {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
