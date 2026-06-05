import time
import requests
import urllib3
from xml.etree import ElementTree
from config.settings import REQUEST_HEADERS

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

REQUEST_TIMEOUT  = 20
SELENIUM_TIMEOUT = 30

CONTACT_SLUGS = ["contact-us", "contact_us", "contactus", "contact",
                 "about-us",   "about_us",   "aboutus",   "about",
                 "reach-us",   "get-in-touch", "connect"]


# ── Helpers ──────────────────────────────────────────────────────────────────
def _get(url: str) -> tuple[str | None, bool]:
    """
    GET request. Returns (html, is_blocked).
    is_blocked=True  → 403/401/429 or connection refused → switch to Selenium.
    is_blocked=False → other failure or success.
    """
    headers = {**REQUEST_HEADERS,
               "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"}
    for attempt in range(1, 3):
        try:
            r = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT,
                             verify=False, allow_redirects=True)
            r.raise_for_status()
            return r.text, False
        except requests.exceptions.Timeout:
            print(f"[fetcher] Timeout attempt {attempt}: {url}")
            time.sleep(2)
        except requests.exceptions.HTTPError as e:
            code = e.response.status_code if e.response else 0
            if code in (401, 403, 429):
                print(f"[fetcher] Blocked ({code}): {url}")
                return None, True
            print(f"[fetcher] HTTP {code}: {url}")
            return None, False
        except requests.exceptions.SSLError as e:
            print(f"[fetcher] SSL error (attempt {attempt}): {e}")
            time.sleep(1)
        except requests.exceptions.ConnectionError as e:
            err_str = str(e).lower()
            # Connection refused or reset — site is actively blocking requests
            if "connection" in err_str or "remotedisconnected" in err_str:
                print(f"[fetcher] Connection blocked/refused → flagging for Selenium: {url}")
                return None, True
            print(f"[fetcher] Connection error: {e}")
            time.sleep(2)
        except requests.exceptions.RequestException as e:
            print(f"[fetcher] Error: {e}")
            time.sleep(2)
    print(f"[fetcher] All attempts failed → flagging for Selenium: {url}")
    return None, True   # treat repeated failure as blocked → try Selenium


# ── Step 1 & 2: robots.txt + sitemap ─────────────────────────────────────────
def get_sitemap_url(base: str) -> str | None:
    """Read robots.txt and return the Sitemap URL if listed."""
    html, blocked = _get(f"{base}/robots.txt")
    if blocked or not html:
        return None
    for line in html.splitlines():
        if line.lower().startswith("sitemap:"):
            url = line.split(":", 1)[1].strip()
            print(f"[fetcher] robots.txt sitemap: {url}")
            return url
    return None


def get_contact_url_from_sitemap(base: str) -> str | None:
    """
    Try common sitemap paths, parse <loc> URLs, return the best
    contact/about URL found. Returns None if nothing useful found.
    """
    # First check robots.txt for sitemap location
    sitemap_url = get_sitemap_url(base)

    # Common sitemap paths to try
    candidates = []
    if sitemap_url:
        candidates.append(sitemap_url)
    candidates += [
        f"{base}/sitemap.xml",
        f"{base}/sitemap_index.xml",
        f"{base}/sitemap.html",
        f"{base}/page-sitemap.xml",
    ]

    for sm_url in candidates:
        print(f"[fetcher] Trying sitemap: {sm_url}")
        html, blocked = _get(sm_url)
        if blocked or not html:
            continue

        # Parse XML sitemap
        urls = _parse_sitemap_xml(html)

        # If it's a sitemap index, fetch child sitemaps too
        if not urls and "<sitemapindex" in html.lower():
            urls = _parse_sitemap_index(html)

        # If HTML sitemap, extract links
        if not urls and "<html" in html.lower():
            urls = _parse_sitemap_html(html)

        if urls:
            print(f"[fetcher] Sitemap has {len(urls)} URLs")
            contact = _find_contact_in_urls(urls)
            if contact:
                print(f"[fetcher] Best contact URL from sitemap: {contact}")
                return contact

    print(f"[fetcher] No sitemap found or no contact URL in sitemap")
    return None


def _parse_sitemap_xml(xml: str) -> list[str]:
    """Parse <loc> tags from sitemap XML."""
    try:
        root = ElementTree.fromstring(xml)
        ns   = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text.strip() for el in root.findall(".//sm:loc", ns) if el.text]
        if not locs:
            # Try without namespace
            locs = [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]
        return locs
    except Exception:
        return []


def _parse_sitemap_index(xml: str) -> list[str]:
    """Sitemap index — fetch first few child sitemaps and collect their URLs."""
    all_urls = []
    try:
        root = ElementTree.fromstring(xml)
        child_sitemaps = [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]
        for child_url in child_sitemaps[:3]:   # limit to first 3 child sitemaps
            child_html, _ = _get(child_url)
            if child_html:
                all_urls.extend(_parse_sitemap_xml(child_html))
    except Exception:
        pass
    return all_urls


def _parse_sitemap_html(html: str) -> list[str]:
    """Extract hrefs from an HTML sitemap page."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "lxml")
    return [str(a["href"]) for a in soup.find_all("a", href=True) if str(a["href"]).startswith("http")]


def _find_contact_in_urls(urls: list[str]) -> str | None:
    """Score each URL and return the best contact/about match."""
    scored = []
    for url in urls:
        slug = url.lower().rstrip("/").split("/")[-1].replace("-", "").replace("_", "")
        for i, kw in enumerate(CONTACT_SLUGS):
            kw_clean = kw.replace("-", "").replace("_", "")
            if slug == kw_clean:
                scored.append((i, url))   # lower i = higher priority
                break
    if scored:
        scored.sort(key=lambda x: x[0])
        return scored[0][1]
    return None


# ── Step 3: Normal requests fetch ────────────────────────────────────────────
def fetch_page(url: str) -> tuple[str | None, bool]:
    print(f"[fetcher] requests: {url}")
    return _get(url)


# ── Step 5+: Selenium fallback ────────────────────────────────────────────────
def fetch_page_selenium(url: str) -> str | None:
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.by import By
        from webdriver_manager.chrome import ChromeDriverManager

        print(f"[fetcher] Selenium: {url}")
        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--blink-settings=imagesEnabled=false")
        options.add_argument("--disable-extensions")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.page_load_strategy = "eager"
        options.add_argument(f"user-agent={REQUEST_HEADERS['User-Agent']}")

        service = Service(ChromeDriverManager().install())
        driver  = webdriver.Chrome(service=service, options=options)
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        })
        driver.set_page_load_timeout(SELENIUM_TIMEOUT)

        try:
            driver.get(url)
            print(f"[fetcher] Selenium page loaded")
        except Exception as e:
            print(f"[fetcher] Selenium partial load (DOM ready, resources pending): {type(e).__name__}")

        # Wait for body
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
        except Exception:
            pass

        # Scroll in steps to trigger all lazy-loaded content
        total_height = driver.execute_script("return document.body.scrollHeight")
        for step in range(0, total_height, 400):
            driver.execute_script(f"window.scrollTo(0, {step});")
            time.sleep(0.1)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Extra wait for contact-specific elements to render
        contact_selectors = [
            "a[href^='mailto:']", "a[href^='tel:']",
            "[class*='address']", "[class*='contact']",
            "[class*='phone']",   "[class*='email']",
            "[itemprop='telephone']", "[itemprop='email']",
            "[itemprop='address']",
        ]
        for sel in contact_selectors:
            try:
                WebDriverWait(driver, 3).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, sel))
                )
                print(f"[fetcher] Selenium found contact element: {sel}")
                break
            except Exception:
                continue

        html = driver.page_source
        driver.quit()
        return html

    except Exception as e:
        print(f"[fetcher] Selenium failed: {e}")
        return None


# ── Contact page from HTML links ──────────────────────────────────────────────
def find_contact_url(base_url: str, soup) -> str | None:
    """Strict contact/about page discovery from parsed HTML links."""
    base = base_url.rstrip("/")
    for slug_group in [CONTACT_SLUGS[:4], CONTACT_SLUGS[4:]]:   # contact first, then about
        for a in soup.find_all("a", href=True):
            href      = a["href"].lower().strip("/")
            text      = a.get_text(strip=True).lower()
            seg       = href.split("/")[-1].replace("-", "").replace("_", "")
            text_clean = text.replace(" ", "").replace("-", "")
            for kw in slug_group:
                kw_clean = kw.replace("-", "").replace("_", "")
                if seg == kw_clean or text_clean == kw_clean:
                    full = a["href"]
                    return full if full.startswith("http") else base + "/" + full.lstrip("/")
    return None