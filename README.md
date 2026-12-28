# SKY GRAM

Instagram OSINT — give it a username, get the comments and reel likes back.

<br>

<p align="center">
  <a href="#"><img src="https://img.shields.io/badge/SKY%20GRAM-Instagram%20OSINT-8A2BE2?style=for-the-badge&logo=instagram&logoColor=white" alt="SKY GRAM"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/license-custom--no--redistribution-orange?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/cookies-no--persistence-informational?style=for-the-badge" alt="No cookie persistence">
  <img src="https://img.shields.io/badge/built%20by-sky%20eyes-black?style=for-the-badge&logo=skycharts&logoColor=white" alt="made by sky eyes">
</p>

<br>

```
  ____ _  __   ____ ___    _    __  __    _
 / ___| |/ /  / ___/ _ \  / \  |  \/  |  / \
| |   | ' /  | |  | | | |/ _ \ | |\/| | / _ \
| |___| . \  | |__| |_| |/ ___ \| |  | |/ ___ \
 \____|_|\_\  \____\____/_/   \_\_|  |_/_/   \_\
```

<p align="center">
  <img src="assets/screenshot.png" width="900" alt="SKY GRAM run screenshot">
</p>

---

## What it does

Point it at a public Instagram handle. SKY GRAM resolves the profile, lists the
reels, pulls the like and view counts, and — with an in-memory login session —
extracts the comment text on each reel.

| Capability | Anonymous | Logged in (`--login`) |
|---|---|---|
| Profile metadata (followers, bio, id, verified) | yes | yes |
| Reel enumeration | partial | full |
| Reel likes / view counts | yes | yes |
| Reel captions | yes | yes |
| Comment text extraction | no | yes |

## Install

```bash
git clone https://github.com/0xskyveil/SKYGRAM
cd SKYGRAM
pip install -r requirements.txt
```

Requires Google Chrome (Selenium Manager provisions the matching
chromedriver automatically).

## Usage

```bash
# anonymous — profile + reel likes only
python skygram.py <username>

# logged in — unlocks full reel enumeration + comment text
python skygram.py <username> --login

# route the login browser and all traffic through a local Tor SOCKS proxy
python skygram.py <username> --login --tor            # Tor Browser (9150)
python skygram.py <username> --login --tor --tor-port 9050   # standalone tor
```

`--login` opens Chrome on the Instagram login page. Log in, press ENTER. The
session is captured and held **in memory only** — nothing is written to disk.
Close the run and the cookies are gone.

## Privacy & persistence

This build deliberately ships **no cookie persistence**. There is no session
file, no cached auth token, nothing on disk after the process exits. That is
the point of the open-source version — your account credentials never get
stored, and the repository can never leak them.

## Flags

| Flag | Description |
|---|---|
| `username` | target handle, with or without `@` |
| `--login` | open browser, log in, hold session in memory |
| `--tor` | route browser + requests through `socks5h://127.0.0.1` |
| `--tor-port` | Tor SOCKS port (default `9150`) |
| `-h, --help` | show usage |

## Tech

- **Python 3.9+**
- [**colorama**](https://pypi.org/project/colorama/) — cross-platform ANSI, drives the banner and the terminal palette
- [**selenium**](https://pypi.org/project/selenium/) — real-browser login and in-page comment DOM scraping
- [**instaloader**](https://pypi.org/project/instaloader/) — anonymous profile + reel metadata
- [**requests**](https://pypi.org/project/requests/) — web session for HTTP-based comment fetches

## Legal

Educational / research OSINT only. Use it on accounts you have a right to
investigate, within Instagram's Terms of Service and your local law. You run
this tool at your own risk and under your own responsibility — the author is
not liable for how it is used or for any consequence.

## License

This software is **not free to redistribute**. You may not re-upload, mirror,
fork into a public account, or otherwise re-share it under your own name or
account, and you may not present it as your own work. You may use it,
lawfully, as-is. See [LICENSE](LICENSE) for the full terms.
