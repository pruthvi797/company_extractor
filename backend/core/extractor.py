from backend.core.fetcher import (
    fetch_page, fetch_page_selenium,
    find_contact_url, get_contact_url_from_sitemap
)
from backend.core.parser import parse_page


def _missing(result: dict) -> list:
    return [k for k, v in result.items() if not v]


def _found(result: dict) -> list:
    return [k for k, v in result.items() if v]


def _fill(result: dict, new: dict):
    """Fill only missing fields from new dict."""
    filled = []
    for field, value in new.items():
        if not result.get(field) and value:
            result[field] = value
            filled.append(f"{field}={value}")
    if filled:
        print(f"[extractor]   ✔ Filled: {' | '.join(filled)}")


def _log_result(result: dict):
    print("[extractor] ── Current Values ───────────────────────────────")
    print(f"[extractor]   company_name   : {result.get('company_name') or '❌ missing'}")
    print(f"[extractor]   address        : {result.get('address')       or '❌ missing'}")
    print(f"[extractor]   contact_number : {result.get('contact_number') or '❌ missing'}")
    print(f"[extractor]   email_id       : {result.get('email_id')       or '❌ missing'}")
    print("[extractor] ────────────────────────────────────────────────")


def _fetch_and_parse(url: str, label: str) -> tuple[dict, object, bool]:
    """
    Fetch via requests + parse. Returns (result, soup, is_blocked).
    """
    html, is_blocked = fetch_page(url)
    if is_blocked:
        print(f"[extractor]   {label}: blocked (403) → will need Selenium")
        return {}, None, True
    if not html:
        print(f"[extractor]   {label}: no HTML returned")
        return {}, None, False
    print(f"[extractor]   {label}: fetched {len(html)} chars")
    result, soup = parse_page(html, url)
    return result, soup, False


def _fetch_selenium_parse(url: str, label: str) -> tuple[dict, object]:
    """Fetch via Selenium + parse."""
    html = fetch_page_selenium(url)
    if not html:
        print(f"[extractor]   {label}: Selenium returned nothing")
        return {}, None
    print(f"[extractor]   {label}: Selenium fetched {len(html)} chars")
    result, soup = parse_page(html, url)
    return result, soup


def extract(url: str) -> dict:
    base   = url.rstrip("/")
    result: dict[str, str | None] = {"company_name": None, "address": None, "contact_number": None, "email_id": None}
    homepage_blocked = False

    print(f"\n[extractor] ╔══════════════════════════════════════════════════╗")
    print(f"[extractor] ║  Extracting: {url}")
    print(f"[extractor] ╚══════════════════════════════════════════════════╝")

    # ── STEP 1: robots.txt + sitemap → direct contact page URL ───────────────
    print(f"\n[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────")
    contact_from_sitemap = get_contact_url_from_sitemap(base)

    if contact_from_sitemap:
        print(f"[extractor]   Sitemap gave us: {contact_from_sitemap}")
        sm_result, sm_soup, sm_blocked = _fetch_and_parse(contact_from_sitemap, "sitemap contact page")
        _fill(result, sm_result)
        _log_result(result)
        if not _missing(result):
            print(f"[extractor] ✅ All fields found via sitemap. Done.")
            return result
    else:
        print(f"[extractor]   No sitemap contact URL found")

    # ── STEP 2: Homepage via requests ────────────────────────────────────────
    print(f"\n[extractor] ── STEP 2: Homepage via requests ────────────────────")
    home_result, home_soup, homepage_blocked = _fetch_and_parse(base, "homepage")

    if homepage_blocked:
        print(f"[extractor]   Homepage blocked → skipping to Selenium pipeline")
    elif home_result or home_soup:
        _fill(result, home_result)
        _log_result(result)
        if not _missing(result):
            print(f"[extractor] ✅ All fields found via homepage. Done.")
            return result

    # ── STEP 3: Contact/about page from homepage HTML ─────────────────────────
    if not homepage_blocked and home_soup:
        print(f"\n[extractor] ── STEP 3: Contact page from homepage links ──────────")
        contact_url = find_contact_url(base, home_soup)
        if contact_url:
            print(f"[extractor]   Found: {contact_url}")
            c_result, _, c_blocked = _fetch_and_parse(contact_url, "contact page")
            _fill(result, c_result)
            _log_result(result)
            if not _missing(result):
                print(f"[extractor] ✅ All fields found via contact page. Done.")
                return result
        else:
            print(f"[extractor]   No contact/about link found in homepage HTML")

    # ── STEP 4: Selenium on homepage ─────────────────────────────────────────
    print(f"\n[extractor] ── STEP 4: Selenium on homepage ───────────────────────")
    sel_result, sel_soup = _fetch_selenium_parse(base, "Selenium homepage")
    _fill(result, sel_result)
    _log_result(result)
    if not _missing(result):
        print(f"[extractor] ✅ All fields found via Selenium homepage. Done.")
        return result

    # ── STEP 5: Contact page from Selenium-rendered homepage ──────────────────
    if sel_soup:
        print(f"\n[extractor] ── STEP 5: Contact page from Selenium HTML ────────────")
        sel_contact_url = find_contact_url(base, sel_soup)
        if sel_contact_url:
            print(f"[extractor]   Found: {sel_contact_url}")
            sc_result, sc_soup = _fetch_selenium_parse(sel_contact_url, "Selenium contact page")
            _fill(result, sc_result)
            _log_result(result)
            if not _missing(result):
                print(f"[extractor] ✅ All fields found via Selenium contact page. Done.")
                return result
        else:
            print(f"[extractor]   No contact link found in Selenium HTML")

    # ── Final result ──────────────────────────────────────────────────────────
    found_count = len(_found(result))
    print(f"\n[extractor] ══ EXTRACTION COMPLETE ══ {found_count}/4 fields found ══")
    _log_result(result)

    if found_count == 0:
        result["error"] = "Could not extract any data from this URL"

    return result