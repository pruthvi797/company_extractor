import re
import json
from bs4 import BeautifulSoup

# ── Regex Patterns ────────────────────────────────────────────────────────────

EMAIL_RE = re.compile(
    r"[a-zA-Z0-9][a-zA-Z0-9._%+\-]*@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
)

# Generic international phone: handles +91, +1, +44, +971, local formats
PHONE_RE = re.compile(
    r"(?<!\d)"
    r"(\+?(?:\d{1,3}[\s\-.]?)?"        # optional country code
    r"(?:\(?\d{2,5}\)?[\s\-.]?)"        # area/city code
    r"(?:\d{2,5}[\s\-.]?){1,3}"        # number groups
    r"\d{2,4})"
    r"(?!\d)"
)

PINCODE_RE = re.compile(r"\b\d{6}\b")           # Indian 6-digit PIN
ZIPCODE_RE = re.compile(r"\b\d{5}(?:-\d{4})?\b") # US 5+4 ZIP

# ── Constants ─────────────────────────────────────────────────────────────────

JUNK_EMAILS = [
    "example", "domain", "youremail", "test@", "user@", "email@",
    "sentry", "wixpress", "schema", "googleapis", "w3.org",
    "example.com", "yourcompany", "company.com", "info@example",
    "noreply", "no-reply", "donotreply",
]

# Page-level junk that is NOT a company name
NAME_JUNK_WORDS = [
    "contact", "about", "home", "welcome", "services", "solutions",
    "products", "careers", "blog", "news", "get in touch", "reach us",
    "support", "help", "digital transformation", "it services",
    "technology", "overview", "login", "sign in", "register",
    "innovation", "excellence", "insights", "resources", "industries",
]

# Address-junk: lines containing these are NOT addresses
ADDRESS_JUNK = [
    "copyright", "©", "all rights reserved", "privacy policy",
    "terms of", "cookie", "disclaimer", "does not endorse",
    "not responsible", "forward-looking", "third-party",
    "subscribe", "newsletter", "follow us", "connect with",
    "read more", "learn more", "click here", "view all",
    "powered by", "designed by",
]

# Worldwide city/state keywords that indicate an address line
ADDRESS_SIGNALS = [
    # India
    "hyderabad", "mumbai", "bangalore", "bengaluru", "chennai",
    "delhi", "new delhi", "pune", "noida", "gurugram", "gurgaon",
    "kolkata", "ahmedabad", "jaipur", "lucknow", "kochi", "bhopal",
    "nagar", "colony", "sector", "phase", "plot", "block",
    # Global
    "street", "avenue", "road", "lane", "boulevard", "drive",
    "floor", "suite", "building", "tower", "plaza",
    "new york", "san francisco", "london", "singapore", "dubai",
    "california", "texas", "illinois", "ontario", "toronto",
]

FOOTER_SELECTORS = [
    "footer",
    "[id*='footer']",    "[class*='footer']",
    "[class*='contact']","[class*='address']",
    "[class*='company-info']", "[class*='office']",
    "[class*='reach']",  "[class*='location']",
]


# ── Validators & Cleaners ─────────────────────────────────────────────────────

def _valid_email(email: str) -> bool:
    if not email or len(email) > 120:
        return False
    if any(j in email.lower() for j in JUNK_EMAILS):
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    local, domain = parts
    # RFC 5321: local part max 64 chars
    if len(local) > 64:
        return False
    if "." not in domain or len(domain.split(".")[-1]) < 2:
        return False
    return bool(EMAIL_RE.fullmatch(email))


def _valid_phone(phone: str) -> bool:
    digits = re.sub(r"\D", "", phone)
    return 7 <= len(digits) <= 15


def _clean_phone(phone: str) -> str:
    phone = re.sub(r"\s+", " ", phone).strip().strip(".,;:-")
    return phone


def _clean_address(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = text.strip(".,;: \n")
    text = re.sub(r",\s*,", ",", text)
    return text


def _is_junk_address(text: str) -> bool:
    low = text.lower()
    if any(j in low for j in ADDRESS_JUNK):
        return True
    if len(text) > 250:   # real addresses are short
        return True
    return False


def _score_address(text: str) -> int:
    """Score how likely a text line is to be a real address. Higher = better."""
    if _is_junk_address(text):
        return 0
    score = 0
    low = text.lower()
    if PINCODE_RE.search(text):  score += 5  # Indian PIN code — strongest signal
    if ZIPCODE_RE.search(text):  score += 5  # US ZIP code
    if re.search(r"\b\d{4,}\b", text): score += 1   # any long number
    if "," in text:              score += 2  # structured with commas
    if 15 < len(text) < 200:    score += 1  # reasonable length
    for word in ADDRESS_SIGNALS:
        if word in low:
            score += 2
            break  # only count once per line
    return score


def _is_junk_name(name: str) -> bool:
    """Return True if this string is NOT a real company name."""
    if not name:
        return True
    stripped = name.strip()
    # Taglines end with punctuation
    if stripped and stripped[-1] in ".!?":
        return True
    # Taglines / headlines have many words
    if len(stripped.split()) > 6:
        return True
    low = stripped.lower()
    # Exact match or starts/ends with junk word
    for junk in NAME_JUNK_WORDS:
        if low == junk or low.startswith(junk + " ") or low.endswith(" " + junk):
            return True
    # Too short or too long
    if len(stripped) < 2 or len(stripped) > 80:
        return True
    return False


def _brand_from_domain(url: str) -> str | None:
    """Extract a brand name from a URL. e.g. https://www.iicl.in → IICL"""
    m = re.search(r"https?://(?:www\.)?([^/]+)", url)
    if not m:
        return None
    domain = m.group(1)
    brand  = domain.split(".")[0]
    if not brand or brand in ("www", "app", "mail"):
        return None
    # Short → uppercase (IICL, TCS), longer → title case (Infosys)
    return brand.upper() if len(brand) <= 5 else brand.title()


# ── Layer 1: JSON-LD (schema.org) ─────────────────────────────────────────────
def extract_jsonld(soup: BeautifulSoup) -> dict:
    result: dict[str, str | None] = {}
    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            data    = json.loads(tag.string or "")
            entries = data.get("@graph", [data]) if isinstance(data, dict) else data
            if not isinstance(entries, list):
                entries = [entries]
            for entry in entries:
                if not isinstance(entry, dict):
                    continue
                t = entry.get("@type", "")
                # Accept any org/business type
                if not any(x in t for x in [
                    "Organization", "LocalBusiness", "Corporation",
                    "Company", "GovernmentOrganization", "NGO",
                    "EducationalOrganization", "MedicalOrganization",
                ]):
                    continue
                if not result.get("company_name") and entry.get("name"):
                    result["company_name"] = str(entry["name"]).strip()
                if not result.get("email_id"):
                    raw = str(entry.get("email", ""))
                    if _valid_email(raw):
                        result["email_id"] = raw.strip()
                if not result.get("contact_number"):
                    raw = str(entry.get("telephone", ""))
                    if _valid_phone(raw):
                        result["contact_number"] = _clean_phone(raw)
                if not result.get("address"):
                    addr = entry.get("address")
                    if isinstance(addr, str) and len(addr) > 5:
                        result["address"] = _clean_address(addr)
                    elif isinstance(addr, dict):
                        parts = [
                            addr.get("streetAddress", ""),
                            addr.get("addressLocality", ""),
                            addr.get("addressRegion", ""),
                            addr.get("postalCode", ""),
                            addr.get("addressCountry", ""),
                        ]
                        combined = ", ".join(p.strip() for p in parts if p.strip())
                        if combined:
                            result["address"] = _clean_address(combined)
        except (json.JSONDecodeError, TypeError):
            continue
    return result


# ── Layer 2: HTML Microdata (itemprop) ────────────────────────────────────────
def extract_microdata(soup: BeautifulSoup) -> dict:
    result: dict[str, str | None] = {}
    prop_map = {
        "name": "company_name", "legalname": "company_name",
        "telephone": "contact_number", "phone": "contact_number",
        "email": "email_id",
        "streetaddress": "address", "address": "address",
        "postaladdress": "address",
    }
    for el in soup.find_all(itemprop=True):
        prop  = str(el.get("itemprop", "")).lower().strip()
        field = prop_map.get(prop)
        if not field or result.get(field):
            continue
        value = str(el.get("content") or el.get("href") or el.get_text(strip=True)).strip()
        if not value:
            continue
        if field == "email_id":
            value = value.replace("mailto:", "").split("?")[0].strip()
            if _valid_email(value):
                result["email_id"] = value
        elif field == "contact_number":
            value = value.replace("tel:", "").strip()
            if _valid_phone(value):
                result["contact_number"] = _clean_phone(value)
        elif field == "address":
            cleaned = _clean_address(value)
            if not _is_junk_address(cleaned) and len(cleaned) > 8:
                result["address"] = cleaned
        elif field == "company_name":
            if not _is_junk_name(value):
                result["company_name"] = value
    return result


# ── Layer 3: Footer scan ──────────────────────────────────────────────────────
def extract_from_footer(soup: BeautifulSoup) -> dict:
    result: dict[str, str | None] = {}

    # Collect all footer-like elements, deduplicated
    seen, footers = set(), []
    for sel in FOOTER_SELECTORS:
        for el in soup.select(sel):
            if id(el) not in seen:
                seen.add(id(el))
                footers.append(el)

    for footer in footers:
        text = footer.get_text(separator="\n", strip=True)

        # Email — mailto links first, then regex
        if not result.get("email_id"):
            for a in footer.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith("mailto:"):
                    raw = href.replace("mailto:", "").split("?")[0].strip()
                    if _valid_email(raw):
                        result["email_id"] = raw
                        break
        if not result.get("email_id"):
            for m in EMAIL_RE.finditer(text):
                if _valid_email(m.group()):
                    result["email_id"] = m.group()
                    break

        # Phone — tel links first, then regex
        if not result.get("contact_number"):
            for a in footer.find_all("a", href=True):
                href = str(a["href"])
                if href.startswith("tel:"):
                    raw = href.replace("tel:", "").strip()
                    if _valid_phone(raw):
                        result["contact_number"] = _clean_phone(raw)
                        break
        if not result.get("contact_number"):
            for m in PHONE_RE.finditer(text):
                candidate = m.group().strip()
                if _valid_phone(candidate):
                    result["contact_number"] = _clean_phone(candidate)
                    break

        # Address — <address> tag, then scored lines
        if not result.get("address"):
            addr_tag = footer.find("address")
            if addr_tag:
                raw = addr_tag.get_text(separator=", ", strip=True)
                cleaned = _clean_address(raw)
                if not _is_junk_address(cleaned):
                    result["address"] = cleaned

        if not result.get("address"):
            lines = [l.strip() for l in text.splitlines() if 8 < len(l.strip()) < 250]
            scored = [(s, l) for l in lines if (s := _score_address(l)) >= 3]
            if scored:
                scored.sort(reverse=True)
                result["address"] = _clean_address(scored[0][1])

        # Company name — logo alt in footer
        if not result.get("company_name"):
            for img in footer.find_all("img"):
                alt = str(img.get("alt", "")).strip()
                src = str(img.get("src", "")).lower()
                cls = " ".join(img.get("class", [])).lower() if img.get("class") else ""
                if alt and any(x in src + cls + str(img.get("id","")).lower() for x in ["logo","brand"]):
                    if not _is_junk_name(alt) and not alt.lower().endswith((".png",".jpg",".svg",".webp")):
                        result["company_name"] = alt
                        break

    return result


# ── Layer 4: Full page fallback ───────────────────────────────────────────────
def extract_from_full_page(soup: BeautifulSoup, page_url: str = "") -> dict:
    result: dict[str, str | None] = {}
    page_text = soup.get_text(separator="\n")

    # ── Email ────────────────────────────────────────────────────────────────
    for a in soup.find_all("a", href=True):
        href = str(a["href"])
        if href.startswith("mailto:"):
            raw = href.replace("mailto:", "").split("?")[0].strip()
            if _valid_email(raw):
                result["email_id"] = raw
                break
    if not result.get("email_id"):
        for m in EMAIL_RE.finditer(page_text):
            if _valid_email(m.group()):
                result["email_id"] = m.group()
                break

    # ── Phone ────────────────────────────────────────────────────────────────
    for a in soup.find_all("a", href=True):
        href = str(a["href"])
        if href.startswith("tel:"):
            raw = href.replace("tel:", "").strip()
            if _valid_phone(raw):
                result["contact_number"] = _clean_phone(raw)
                break
    if not result.get("contact_number"):
        for m in PHONE_RE.finditer(page_text):
            candidate = m.group().strip()
            if _valid_phone(candidate):
                result["contact_number"] = _clean_phone(candidate)
                break

    # ── Address — <address> tag ───────────────────────────────────────────────
    if not result.get("address"):
        addr_tag = soup.find("address")
        if addr_tag:
            raw = addr_tag.get_text(separator=", ", strip=True)
            cleaned = _clean_address(raw)
            if not _is_junk_address(cleaned):
                result["address"] = cleaned

    # ── Address — score all page lines ───────────────────────────────────────
    if not result.get("address"):
        lines  = [l.strip() for l in page_text.splitlines() if 8 < len(l.strip()) < 250]
        scored = [(s, l) for l in lines if (s := _score_address(l)) >= 5]
        if scored:
            scored.sort(reverse=True)
            result["address"] = _clean_address(scored[0][1])

    # ── Company name — 5 source priority ────────────────────────────────────

    # 1. og:site_name
    og = soup.find("meta", property="og:site_name")
    if og and og.get("content"):
        name = str(og["content"]).strip()
        if not _is_junk_name(name):
            result["company_name"] = name

    # 2. <title> — split by separators, pick best non-junk segment
    if not result.get("company_name"):
        title = soup.find("title")
        if title:
            raw   = title.get_text(strip=True)
            parts = [p.strip() for p in re.split(r"[|\-–—»·•·/]", raw) if p.strip()]
            valid = [p for p in parts if not _is_junk_name(p)]
            if valid:
                # Shortest valid segment = most likely the brand name
                # e.g. "Freshworks – Customer Service" → ["Freshworks"] wins over ["Customer Service"]
                # e.g. "Microsoft – Cloud, AI" → ["Microsoft"] wins
                result["company_name"] = min(valid, key=len)

    # 3. Logo img alt anywhere on page
    if not result.get("company_name"):
        for img in soup.find_all("img"):
            alt = str(img.get("alt", "")).strip()
            src = str(img.get("src", "")).lower()
            cls = " ".join(img.get("class", [])).lower() if img.get("class") else ""
            iid = str(img.get("id", "")).lower()
            if alt and any(x in src + cls + iid for x in ["logo", "brand", "header-img"]):
                if not _is_junk_name(alt) and not alt.lower().endswith((".png",".jpg",".svg",".webp")):
                    result["company_name"] = alt
                    break

    # 4. application-name or twitter:site meta tags
    if not result.get("company_name"):
        for attr, val in [("name","application-name"), ("name","twitter:site"),
                          ("name","author"), ("property","og:title")]:
            tag = soup.find("meta", {attr: val})
            if tag and tag.get("content"):
                name = str(tag["content"]).strip().lstrip("@")
                if not _is_junk_name(name):
                    result["company_name"] = name
                    break

    # 5. Domain name — absolute last resort
    if not result.get("company_name") and page_url:
        brand = _brand_from_domain(page_url)
        if brand:
            result["company_name"] = brand

    return result


# ── Master parser ─────────────────────────────────────────────────────────────
def parse_page(html: str, page_url: str = "") -> tuple[dict, object]:
    soup      = BeautifulSoup(html, "lxml")
    jsonld    = extract_jsonld(soup)
    microdata = extract_microdata(soup)
    footer    = extract_from_footer(soup)
    fullpage  = extract_from_full_page(soup, page_url)

    merged: dict[str, str | None] = {}
    for field in ["company_name", "address", "contact_number", "email_id"]:
        merged[field] = (
            jsonld.get(field)    or
            microdata.get(field) or
            footer.get(field)    or
            fullpage.get(field)  or
            None
        )

    print(f"[parser]   JSON-LD   → name={jsonld.get('company_name')} | addr={jsonld.get('address')} | phone={jsonld.get('contact_number')} | email={jsonld.get('email_id')}")
    print(f"[parser]   Microdata → name={microdata.get('company_name')} | addr={microdata.get('address')} | phone={microdata.get('contact_number')} | email={microdata.get('email_id')}")
    print(f"[parser]   Footer    → name={footer.get('company_name')} | addr={footer.get('address')} | phone={footer.get('contact_number')} | email={footer.get('email_id')}")
    print(f"[parser]   FullPage  → name={fullpage.get('company_name')} | addr={fullpage.get('address')} | phone={fullpage.get('contact_number')} | email={fullpage.get('email_id')}")

    return merged, soup