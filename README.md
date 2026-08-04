# video-grabber

[![Download](https://img.shields.io/github/v/release/GoldCyberCommand/video-grabber?label=Download&style=for-the-badge)](https://github.com/GoldCyberCommand/video-grabber/releases/latest)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-☕-FFDD00?style=for-the-badge)](https://buymeacoffee.com/goldcybercommandlimited)

Download videos from **YouTube, Facebook, Instagram and TikTok** with one command — full videos, Reels and Shorts included.

It's a small Python script that wraps [yt-dlp](https://github.com/yt-dlp/yt-dlp) (the tool that does the heavy lifting) with sensible defaults, so you don't need to learn any of yt-dlp's options.

```sh
python3 grab.py "https://www.facebook.com/reel/1858145281980282"
```

That's it. The video lands in `Downloads/video-grabber/facebook/` as a normal `.mp4` you can play anywhere.

---

## Setup (one time, ~5 minutes)

You need three things installed: **Python 3**, **yt-dlp** and **ffmpeg**. Here's how, per operating system. If you're not sure whether you already have them, just run the commands — they're safe to re-run.

### macOS

1. Install [Homebrew](https://brew.sh) if you don't have it (paste this in the Terminal app):

   ```sh
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. Install the tools:

   ```sh
   brew install yt-dlp ffmpeg
   ```

   (Python 3 already comes with macOS.)

### Windows

1. Install Python from [python.org/downloads](https://www.python.org/downloads/) — during install, **tick "Add Python to PATH"**.
2. Open **PowerShell** and install the tools with winget (built into Windows 10/11):

   ```powershell
   winget install yt-dlp.yt-dlp Gyan.FFmpeg
   ```

3. Close and reopen PowerShell so it picks up the new tools.

> On Windows, use `python` instead of `python3` in the commands below.

### Linux (Debian/Ubuntu)

```sh
sudo apt update && sudo apt install -y python3 ffmpeg && sudo curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o /usr/local/bin/yt-dlp && sudo chmod a+rx /usr/local/bin/yt-dlp
```

(The apt version of yt-dlp is often too old to keep up with site changes, hence installing it straight from GitHub.)

### Get the script

**Easiest:** grab the ZIP from the [latest release](https://github.com/GoldCyberCommand/video-grabber/releases/latest), unzip it, and open a terminal in that folder:

- **macOS:** right-click the unzipped folder in Finder → **Services → New Terminal at Folder** (or drag the folder onto the Terminal icon).
- **Windows:** open the unzipped folder in Explorer, click the address bar, type `powershell`, press Enter.

**Or with git:**

```sh
git clone https://github.com/GoldCyberCommand/video-grabber.git
cd video-grabber
```

---

## Usage

Download a video (works for any supported site — just paste the link in quotes):

```sh
python3 grab.py "https://www.youtube.com/watch?v=XXXXXXXX"
python3 grab.py "https://www.facebook.com/reel/1234567890"
python3 grab.py "https://www.instagram.com/reel/XXXXXXXX/"
python3 grab.py "https://www.tiktok.com/@someone/video/1234567890"
```

Several at once:

```sh
python3 grab.py "https://youtu.be/aaa" "https://www.tiktok.com/@b/video/123"
```

Audio only (saves an .mp3 — handy for podcasts/nasheeds):

```sh
python3 grab.py -a "https://youtu.be/XXXXXXXX"
```

Choose where files go (default is `~/Downloads/video-grabber/`):

```sh
python3 grab.py -o ~/Desktop "https://youtu.be/XXXXXXXX"
```

Files are sorted into a folder per platform and named `Title [id].mp4`.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `error: yt-dlp not found` | Redo the setup step for your OS; then close and reopen the terminal. |
| A site that used to work now fails | The site changed something. Update yt-dlp: `brew upgrade yt-dlp` (macOS), `winget upgrade yt-dlp.yt-dlp` (Windows), or `sudo yt-dlp -U` (Linux). This fixes it 95% of the time. |
| "This video is private / login required" | The script only handles public content. Private or age-gated posts need yt-dlp's `--cookies-from-browser` feature — see [yt-dlp's docs](https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp). |
| Pasted a link without quotes and got weird errors | URLs contain characters (`?`, `&`) that terminals treat specially — always wrap the URL in `"quotes"`. |

---

## Notes

- Best available quality is picked automatically and merged into a standard `.mp4`.
- Playlist links only download the single video you pasted, never the whole playlist.
- Only download content you have the right to save — personal use of public content; respect creators and each platform's terms of service.

## Support

If this saved you some time, you can [buy me a coffee ☕](https://buymeacoffee.com/goldcybercommandlimited) — much appreciated!

## License

MIT — see [LICENSE](LICENSE).
