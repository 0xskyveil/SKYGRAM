import os
import sys
import json
import time
import urllib.parse
import argparse
from colorama import init, Fore, Style

init(autoreset=True)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

GRADIENT = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.MAGENTA]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"
APP_ID = "936619743392459"
COMMENT_QUERY_HASH = "e5e7156f327d835b7319e7526b0b9e6d"

PROXIES = {}
TOR_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0"

RAW = r"""[0;37m               [0;34m▄▄▄[0;34;47m▀▀▀[0;34m█[0;37m                                                                                          [0m
[0;37m                [0;34m█[0;34;47m   [0;34m█[0;37m                                                                                           [0m
[0;37m  [0;34m▄[0;34;47m▀▀[0;37;44m█▀▀█[0;34;47m▀[0;37;44m▄[0;34m▄[0;37m    [0;34m█[0;34;47m ░ [0;34m█[0;37m    [0;34m▄▄[0;37;44m▄▄[0;34m▄[0;37m   [0;30;44m▀[0;37;44m▄[0;34m█[0;37m   [0;34m▄[0;37;44m▄[0;30;44m▀[0;37m          [0;30;44m▀[0;37;44m▄▄▄▄▄▄▄[0;30;44m▀[0;37m     [0;30;44m▀[0;37;44m▄▄▄▄▄▄▄[0;30;44m▀[0;37m   [0;34m▄[0;34;47m▀▀[0;37m▒▀▀▄[0;34m█[0;37;44m▄▄[0;34m▄▄▄[0;37m   [0;30;44m▀[0;37;44m▄▄▄▄▄▄▄[0;30;44m▀[0;34m▄[0;37;44m▄▄▄▄▄[0;30;44m▀[0;37m  [0m
[0;37m [0;34m█[0;34;47m ░[0;37;44m▒[0;34m█[0;37m  [0;37;44m▒█▓█[0;35;44m░[0;37m   [0;34m█[0;34;47m░▒░[0;34m█[0;37m  [0;34m▄[0;37;44m▄▓▀[0;34m▀▀[0;37m   [0;34m█[0;37;44m█▓[0;34m█[0;37m   [0;34m█[0;37m█[0;37;44m█▄[0;34m▄[0;37m       [0;34m█[0;37;44m█▓█[0;34m█▀█[0;37;44m█▓█[0;34m█[0;37m   [0;34m█[0;37;44m█▓█[0;34m█▀█[0;37;44m█▓█[0;37m  [0;34m█[0;34;47m ░ [0;34m█[0;37m   ░[0;37;44m█▓█[0;34m█[0;37m   [0;34m█[0;37;44m█▓█[0;34m█▀█[0;37;44m█▓██▒[0;34m██[0;37;44m█▓█[0;34m█[0;37m [0m
[0;34m█[0;34;47m▒░▒[0;37;44m░░[0;37m  [0;34m▀[0;37;44m░▀▀[0;34m▀[0;37m   [0;34m█[0;34;47m▒▓▒[0;37m▄▀▀▓██[0;37;44m▄[0;34m■▄[0;37m  [0;34m█[0;37;44m▓▒▓ [0;37m   [0;37;44m ▓▒▓[0;34m█[0;37m      [0;34m█[0;37;44m▓▒▓ [0;37m   [0;37;44m ▓▒▓[0;34m█[0;37m [0;34m█[0;37;44m▓▒▓ [0;34m▌[0;37m [0;34m▐[0;37;44m ▓▒[0;37m [0;34m█[0;34;47m░▒░[0;34m█[0;37m    [0;34m█[0;37;44m▓▒▓[0;34m█[0;37m  [0;34m█[0;37;44m▓▒▓ [0;34m▌[0;37m [0;34m▐[0;37;44m ▓▒▓[0;34m█▌▐[0;37;44m ▓▒▓[0;34m█[0m
[0;37m  [0;34m▀[0;90m▀▀▀▀▄▄▄▄[0;34m▄[0;37m    [0;34m█[0;34;47m▓█▓[0;35;44m░[0;37m  [0;34m▐[0;37;44m▐[0;34;47m░[0;37;44m▓█▌[0;34m▌[0;37m [0;34m█[0;37;44m▒░▒[0;34m▓[0;37m   [0;34m▓[0;37;44m▒░▒[0;34m█[0;37m      [0;34m█[0;37;44m▒░▒[0;34m▓[0;37m   [0;34m▓[0;37;44m▒░▒[0;34m█[0;37m [0;34m█[0;37;44m▒░▒[0;34m▓[0;37m       [0;34m█[0;34;47m▒▓▒[0;34m█[0;37m    [0;34m█[0;37;44m▒░▒[0;35;44m░[0;37m  [0;34m█[0;37;44m▒░▒[0;34m▓[0;37m   [0;34m▓[0;37;44m▒░▒[0;34m█[0;37m  [0;34m▓[0;37;44m▒░▒[0;34m█[0m
[0;37m [0;36m▄▄[0;90m▄[0;34m▄▄[0;37m  [0;34m▐[0;35;44m░[0;34;47m▓█▓[0;34m█[0;37m  [0;34m█[0;34;44m [0;94;44m░ [0;35;44m▒[0;37m   [0;34m█[0;37;44m▓▒▓█[0;35;44m░[0;37m [0;34m█[0;37;44m░ ░[0;34m▓[0;37m   [0;34m▓[0;37;44m░ ░[0;34m█[0;37m      [0;34m█[0;37;44m░ ░[0;34m▓[0;37m   [0;34m▓[0;37;44m░ ░[0;34m█[0;37m [0;34m█[0;37;44m░ ░[0;34m▓[0;37m       [0;34m█[0;34;47m▓█▓[0;34m█[0;37m    [0;34m█[0;37;44m░ ░[0;35;44m▒[0;37m  [0;34m█[0;37;44m░ ░[0;34m▓[0;37m   [0;34m▓[0;37;44m░ ░[0;34m█[0;37m  [0;34m▓[0;37;44m░ ░[0;34m█[0m
[0;35m▐[0;35;44m▓[0;94;44m▒░░▒[0;34m▄[0;37m [0;34m▄[0;35;44m▒[0;94;44m░[0;34;44m [0;34m█▀[0;37m  [0;34m█[0;94;44m░▒░[0;35;44m▓[0;37m   [0;34m█[0;37;44m▒░░▒[0;35;44m▒[0;37m  [0;34m█[0;34;44m [0;94;44m░▒ [0;34m▄[0;94;44m ▒░[0;34;44m [0;34m██[0;37m       [0;34m█[0;34;44m [0;94;44m░▒ [0;34m▄[0;94;44m ▒░[0;34;44m [0;34m██[0;37m [0;34m██[0;34;44m [0;94;44m░░[0;37m        [0;34m█[0;94;44m░▒░ [0;34m▄[0;37m [0;35m▄[0;34m█[0;34;44m [0;94;44m░ [0;35;44m▓[0;37m  [0;34m██[0;34;44m [0;94;44m░░[0;37m   [0;94;44m░░[0;34;44m [0;34m██[0;37m  [0;94;44m░░[0;34;44m [0;34m██[0m
[0;37m  [0;35m▀▀▀▀[0;35;44m▄▄▄▄[0;35m▀[0;37m     [0;34m█[0;34;45m▀▀▀ [0;37m   [0;34m█[0;94;44m░[0;35;44m▄▄▄▓[0;37m   [0;35m▀[0;35;44m▄▄▄[0;35m■[0;35;44m▄■[0;37;44m░[0;34m█[0;37;44m░[0;34m█[0;37m        [0;35m▀[0;35;44m▄▄▄[0;35m■[0;35;44m▄■[0;37;44m░[0;34m█[0;37;44m░[0;34m█[0;37m [0;35;44m▄▄[0;35m▀[0;35;44m▄▄[0;37m          [0;34m▀[0;35m▀▀▀▀[0;37m  [0;35m▀■[0;35;44m▄[0;35m█▄[0;37m [0;35;44m▄▄[0;35m▀[0;35;44m▄▄[0;37m   [0;35;44m▄▄[0;35m▀[0;35;44m▄▄[0;37m  [0;35;44m▄▄[0;35m▀[0;35;44m▄▄[0m
[0;37m               [0;34m▀▀[0;37m     [0;34m■▀[0;35m▀▀[0;37m         [0;34m▄▄[0;37m  [0;34m█[0;37;44m▒[0;34m█[0;37;44m▒[0;34m█[0;37m          [0;34m▄▄[0;37m  [0;34m█[0;37;44m▒[0;34m█[0;37;44m▒[0;34m█[0;37m                                                 [0m
[0;37m                                 [0;34m▄[0;37;44m▄▀▀▄▄▄▓▄▀[0;34m█[0;37m        [0;34m▄[0;37;44m▄▀▀▄▄▄▓▄▀[0;34m█[0;37m                                                 [0m
[0;37m                                  [0;34m▀[0;37m  [0;34m▀▀▀▀▀▀[0;37m          [0;34m▀[0;37m  [0;34m▀▀▀▀▀▀[0;37m                                                  [0m"""


def banner() -> None:
    art = RAW.replace("[0;", "\x1b[0;").replace("[0m", "\x1b[0m")
    print(art)
    print(f"{Fore.LIGHTBLACK_EX}        Instagram OSINT  //  made by sky eyes{Style.RESET_ALL}\n")


def enable_tor(port: int) -> dict:
    global PROXIES, UA
    proxy = f"socks5h://127.0.0.1:{port}"
    PROXIES = {"http": proxy, "https": proxy, "port": port}
    UA = TOR_UA
    print(f"{Fore.MAGENTA}{Style.BRIGHT}[T] Tor routing ON  ->  {proxy}{Style.RESET_ALL}")
    print(f"{Fore.LIGHTBLACK_EX}      (Tor Browser = 9150, standalone tor = 9050){Style.RESET_ALL}\n")
    return PROXIES


def new_driver():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    opts = Options()
    if PROXIES:
        chrome_proxy = PROXIES["http"].replace("socks5h://", "socks5://")
        opts.add_argument(f"--proxy-server={chrome_proxy}")
        opts.add_argument('--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE localhost')
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_argument("--disable-blink-features=AutomationControlled")
    return webdriver.Chrome(options=opts)


def grab_session_cookies():
    driver = new_driver()
    cookies = {}
    try:
        print(f"{Fore.YELLOW}[*] Opening Instagram login in your browser...{Style.RESET_ALL}")
        driver.get("https://www.instagram.com/accounts/login/")
        print(f"{Fore.CYAN}[>] Complete the login in the browser window.{Style.RESET_ALL}")
        input(f"{Fore.WHITE}[>] Press ENTER here once you are logged in...{Style.RESET_ALL}")
        for attempt in range(10):
            try:
                present = {c["name"]: c["value"] for c in driver.get_cookies()}
            except Exception:
                present = {}
            if "sessionid" in present and "ds_user_id" in present:
                cookies = present
                print(f"{Fore.GREEN}[+] Session captured. Cookies: {', '.join(cookies.keys())}{Style.RESET_ALL}")
                break
            print(f"{Fore.YELLOW}[~] No sessionid yet. Re-checking... ({attempt + 1}/10){Style.RESET_ALL}")
            time.sleep(2)
        if not cookies:
            print(f"{Fore.RED}[!] Still no session cookie. Try --login again.{Style.RESET_ALL}")
            driver.quit()
            driver = None
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[~] Cancelled.{Style.RESET_ALL}")
        driver.quit()
        driver = None
    if cookies:
        print(f"{Fore.CYAN}[*] Session held in memory only. Nothing is written to disk.{Style.RESET_ALL}")
        driver.get("https://www.instagram.com/")
        time.sleep(2)
    return cookies, driver


def build_web_session(cookies: dict):
    import requests

    s = requests.Session()
    s.headers.update({
        "User-Agent": UA,
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "X-IG-App-ID": APP_ID,
        "X-IG-WWW-Claim": "0",
        "X-Requested-With": "XMLHttpRequest",
        "sec-fetch-site": "same-origin",
        "Origin": "https://www.instagram.com",
    })
    if PROXIES:
        s.proxies.update({"http": PROXIES["http"], "https": PROXIES["https"]})
    for name, value in cookies.items():
        s.cookies.set(name, value, domain=".instagram.com")
    return s


class SKYGRAM:
    def __init__(self, username: str, cookies: dict = None, driver=None):
        self.username = username
        self.cookies = cookies or {}
        self.driver = driver
        self.authenticated = bool(self.cookies.get("sessionid"))
        self.cookie_string = "; ".join(f"{k}={v}" for k, v in self.cookies.items())
        self.web = build_web_session(self.cookies) if self.authenticated else None
        if self.web:
            try:
                self.web.get(f"https://www.instagram.com/{username}/", timeout=25)
            except Exception:
                pass
        self.loader = self._build_loader()

    def _build_loader(self):
        import instaloader

        loader = instaloader.Instaloader()
        loader.dirname_pattern = "{target}"
        if PROXIES:
            loader.context._session.proxies.update({"http": PROXIES["http"], "https": PROXIES["https"]})
        if self.authenticated:
            for name, value in self.cookies.items():
                loader.context._session.cookies.set(name, value, domain=".instagram.com")
            loader.context.userid = int(self.cookies.get("ds_user_id", 0) or 0)
        return loader

    def _comment_query(self, media_id: str, cursor: str = None) -> dict:
        variables = {"media_id": media_id, "first": 50}
        if cursor:
            variables["after"] = cursor
        return variables

    def fetch_comments_browser(self, shortcode: str, media_id: str) -> list:
        from selenium.webdriver.common.by import By

        comments = []
        try:
            self.driver.get(f"https://www.instagram.com/p/{shortcode}/")
        except Exception:
            pass
        time.sleep(3.0)

        for _ in range(4):
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1.5)
            try:
                more = self.driver.find_elements(
                    By.XPATH, '//span[contains(text(), "View more comments")]'
                )
                if more:
                    more[0].click()
                    time.sleep(2.0)
                else:
                    break
            except Exception:
                break

        try:
            anchors = self.driver.find_elements(By.XPATH, '//a[contains(@href, "/c/")]')
        except Exception:
            anchors = []

        seen = set()
        for a in anchors:
            cid = a.get_attribute("href").split("/c/")[1].split("/")[0]
            if cid in seen:
                continue
            seen.add(cid)
            try:
                username = a.text.strip()
            except Exception:
                username = "?"
            body = ""
            try:
                li = a.find_element(By.XPATH, "./ancestor::li[1]")
                body = li.text
            except Exception:
                try:
                    nxt = a.find_element(By.XPATH, "./following::span[1]")
                    body = nxt.text
                except Exception:
                    body = ""
            if body.startswith(username):
                body = body[len(username):]
            for junk in ("·", "View translation", "Reply", "likes", "like"):
                body = body.replace(junk, " ")
            body = " ".join(body.split())
            comments.append({"owner": {"username": username}, "text": body[:200], "like_count": 0})
        return comments

    def fetch_comments_http(self, shortcode: str, media_id: str) -> list:
        comments = []
        cursor = None
        while True:
            variables = self._comment_query(media_id, cursor)
            qs = urllib.parse.urlencode({
                "query_hash": COMMENT_QUERY_HASH,
                "variables": json.dumps(variables, separators=(",", ":")),
            })
            url = f"https://www.instagram.com/graphql/query/?{qs}"
            headers = {"Referer": f"https://www.instagram.com/p/{shortcode}/"}
            if self.web.cookies.get("csrftoken"):
                headers["X-CSRFToken"] = self.web.cookies.get("csrftoken")
            try:
                resp = self.web.get(url, headers=headers, timeout=25)
                if resp.status_code != 200:
                    print(f"    {Fore.YELLOW}    [~] Comment HTTP {resp.status_code}{Style.RESET_ALL}")
                    break
                data = resp.json()
            except Exception as e:
                print(f"    {Fore.YELLOW}    [~] Comments failed for {shortcode}: {e}{Style.RESET_ALL}")
                break
            block = (data.get("data") or {}).get("shortcode_media", {}).get("edge_media_to_parent_comment", {})
            for edge in block.get("edges", []):
                comments.append(edge.get("node", {}))
            pi = block.get("page_info", {})
            if not pi.get("has_next_page"):
                break
            cursor = pi.get("end_cursor")
            time.sleep(1.2)
        return comments

    def fetch_comments(self, shortcode: str, media_id: str) -> list:
        if not media_id:
            return []
        if self.driver:
            return self.fetch_comments_browser(shortcode, media_id)
        if self.authenticated:
            return self.fetch_comments_http(shortcode, media_id)
        return []

    def run(self) -> None:
        import instaloader

        print(f"{Style.BRIGHT}{Fore.WHITE}{'=' * 56}{Style.RESET_ALL}")
        mode = f"{Fore.GREEN}SESSION" if self.authenticated else f"{Fore.YELLOW}ANON"
        tag = f" {Fore.MAGENTA}+TOR{Style.RESET_ALL}" if PROXIES else ""
        print(f"{Fore.CYAN}[*] Target: {Fore.WHITE}{Style.BRIGHT}@{self.username}{tag}   {mode}{Style.RESET_ALL}")
        print(f"{Style.BRIGHT}{Fore.WHITE}{'=' * 56}{Style.RESET_ALL}\n")

        try:
            profile = instaloader.Profile.from_username(self.loader.context, self.username)
        except Exception as e:
            print(f"{Fore.RED}[!] {Style.RESET_ALL}{e}")
            self._cleanup()
            sys.exit(1)

        print(f"{Fore.GREEN}[+] Profile resolved{Style.RESET_ALL}")
        print(f"    {Fore.CYAN}Name:     {Fore.WHITE}{profile.full_name}")
        print(f"    {Fore.CYAN}User ID:  {Fore.WHITE}{profile.userid}")
        print(f"    {Fore.CYAN}Followers:{Fore.WHITE} {profile.followers}")
        print(f"    {Fore.CYAN}Following:{Fore.WHITE} {profile.followees}")
        try:
            print(f"    {Fore.CYAN}Posts:    {Fore.WHITE}{profile.mediacount}")
        except Exception:
            print(f"    {Fore.CYAN}Posts:    {Fore.WHITE}N/A")
        print(f"    {Fore.CYAN}Private:  {Fore.WHITE}{profile.is_private}")
        print(f"    {Fore.CYAN}Verified: {Fore.WHITE}{profile.is_verified}")
        print(f"    {Fore.CYAN}Bio:      {Fore.WHITE}{profile.biography}")
        try:
            if profile.external_url:
                print(f"    {Fore.CYAN}URL:      {Fore.WHITE}{profile.external_url}")
        except Exception:
            pass
        print()

        if profile.is_private and not self.authenticated:
            print(f"{Fore.RED}[!] Account is private. Run with --login using an account that follows them.{Style.RESET_ALL}")
            self._cleanup()
            sys.exit(0)

        print(f"{Fore.YELLOW}[*] Enumerating reels...{Style.RESET_ALL}")
        reels = []
        try:
            for p in profile.get_posts():
                if p.is_video or p.typename == "GraphShortVideo":
                    reels.append(p)
                    if len(reels) >= 30:
                        break
        except Exception as e:
            if not reels:
                print(f"{Fore.RED}[!] Enumeration interrupted: {e}{Style.RESET_ALL}")
                self._cleanup()
                return
            print(f"{Fore.YELLOW}[~] Enumeration partial: {len(reels)} reel(s) captured.{Style.RESET_ALL}")

        if not reels:
            print(f"{Fore.RED}[!] No reels found on this profile.{Style.RESET_ALL}")
            self._cleanup()
            return

        print(f"{Fore.GREEN}[+] Found {len(reels)} reel(s){Style.RESET_ALL}\n")

        total_likes = 0
        total_comments = 0

        for idx, reel in enumerate(reels, 1):
            print(f"{Style.BRIGHT}{Fore.WHITE}{'-' * 56}{Style.RESET_ALL}")
            print(f"{Fore.MAGENTA}{Style.BRIGHT}  REEL #{idx}{Style.RESET_ALL}  {Fore.CYAN}code:{Fore.WHITE} {reel.shortcode}")
            print(f"    {Fore.CYAN}Likes:    {Fore.WHITE}{reel.likes}")
            print(f"    {Fore.CYAN}Views:    {Fore.WHITE}{getattr(reel, 'video_view_count', 0)}")
            if reel.caption:
                print(f"    {Fore.CYAN}Caption:  {Fore.WHITE}{reel.caption[:140]}")
            total_likes += reel.likes

            media_id = "".join(ch for ch in str(getattr(reel, "mediaid", "") or "") if ch.isdigit())
            if not self.authenticated:
                print(f"    {Fore.YELLOW}    [~] Login required for comments. Re-run with --login.{Style.RESET_ALL}")
                print()
                continue
            comments = self.fetch_comments(reel.shortcode, media_id)

            if not comments:
                print(f"    {Fore.RED}    [!] No comment text retrieved.{Style.RESET_ALL}")
            else:
                print(f"    {Fore.GREEN}    [+] {len(comments)} comment(s):{Style.RESET_ALL}")
                total_comments += len(comments)
                for c in comments:
                    owner = c.get("owner", {}).get("username", "?")
                    text = c.get("text", "").replace("\n", " ")[:160]
                    cl = c.get("like_count", 0)
                    print(f"    {Fore.WHITE}    {Fore.CYAN}@{owner}{Fore.WHITE}: {text}")
                    if cl:
                        print(f"    {Fore.LIGHTBLACK_EX}              {cl} likes{Style.RESET_ALL}")
            print()

        print(f"{Style.BRIGHT}{Fore.WHITE}{'=' * 56}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{Style.BRIGHT}[+] SUMMARY{Style.RESET_ALL}")
        print(f"    {Fore.CYAN}Reels analyzed:     {Fore.WHITE}{len(reels)}")
        print(f"    {Fore.CYAN}Total reel likes:   {Fore.WHITE}{total_likes}")
        print(f"    {Fore.CYAN}Comments extracted: {Fore.WHITE}{total_comments}")
        print(f"{Style.BRIGHT}{Fore.WHITE}{'=' * 56}{Style.RESET_ALL}\n")
        self._cleanup()

    def _cleanup(self) -> None:
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass


def main():
    parser = argparse.ArgumentParser(
        description="SKY GRAM - Instagram OSINT",
        epilog="Cookies from --login are held in memory for the current run only. Nothing is written to disk.",
    )
    parser.add_argument("username", help="Target Instagram username (without @)")
    parser.add_argument("--login", action="store_true",
                        help="Open a browser, log in, capture the session cookie for full comment access (memory only)")
    parser.add_argument("--tor", action="store_true",
                        help="Route the login browser and all requests through a local Tor SOCKS proxy")
    parser.add_argument("--tor-port", type=int, default=9150,
                        help="Tor SOCKS port (9150 = Tor Browser, 9050 = standalone tor). Default 9150")
    args = parser.parse_args()

    banner()

    if args.tor:
        enable_tor(args.tor_port)

    cookies = None
    driver = None
    if args.login:
        cookies, driver = grab_session_cookies()
        if not cookies:
            print(f"{Fore.YELLOW}[~] No session. Running anonymously (profile + reel likes only).{Style.RESET_ALL}\n")
    else:
        print(f"{Fore.YELLOW}[~] Anonymous mode. Add --login to unlock reel comments.{Style.RESET_ALL}\n")

    target = args.username.lstrip("@")
    SKYGRAM(target, cookies, driver).run()


if __name__ == "__main__":
    main()
