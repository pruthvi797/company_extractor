INFO:     127.0.0.1:49874 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:61504 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.wipro.com
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.wipro.com/sitemap.xml
[fetcher] Trying sitemap: https://www.wipro.com/sitemap.xml
[fetcher] Sitemap has 7743 URLs
[fetcher] Best contact URL from sitemap: https://www.wipro.com/partners/apple/contact-us/
[extractor]   Sitemap gave us: https://www.wipro.com/partners/apple/contact-us/
[fetcher] requests: https://www.wipro.com/partners/apple/contact-us/
[extractor]   sitemap contact page: fetched 125665 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=Wipro | addr=None | phone=None | email=None
[extractor]   ✔ Filled: company_name=Wipro
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : ❌ missing
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.wipro.com
[extractor]   homepage: fetched 189139 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=Wipro | addr=None | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : ❌ missing
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.wipro.com/#contactUs
[fetcher] requests: https://www.wipro.com/#contactUs
[extractor]   contact page: fetched 189139 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=Wipro | addr=None | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : ❌ missing
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.wipro.com
[fetcher] Selenium page loaded
INFO:     127.0.0.1:62667 - "GET /api/history/ HTTP/1.1" 200 OK
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium homepage: Selenium fetched 367301 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Powered by Onetrust | addr=Virgin Islands, British | phone=None | email=None
[parser]   FullPage  → name=Wipro | addr=None | phone=None | email=None
[extractor]   ✔ Filled: address=Virgin Islands, British
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : Virgin Islands, British
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://www.wipro.com/#contactUs
[fetcher] Selenium: https://www.wipro.com/#contactUs
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium contact page: Selenium fetched 367150 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Powered by Onetrust | addr=Virgin Islands, British | phone=None | email=None
[parser]   FullPage  → name=Wipro | addr=None | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : Virgin Islands, British
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ══ EXTRACTION COMPLETE ══ 2/4 fields found ══
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Wipro
[extractor]   address        : Virgin Islands, British
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────
INFO:     127.0.0.1:53196 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.hcltech.com
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.hcltech.com/sitemap-index.xml
[fetcher] Trying sitemap: https://www.hcltech.com/sitemap-index.xml
[fetcher] Sitemap has 4 URLs
[fetcher] Trying sitemap: https://www.hcltech.com/sitemap.xml
[fetcher] Sitemap has 6882 URLs
[fetcher] Best contact URL from sitemap: https://www.hcltech.com/about-us
[extractor]   Sitemap gave us: https://www.hcltech.com/about-us
[fetcher] requests: https://www.hcltech.com/about-us
[extractor]   sitemap contact page: fetched 200543 chars
[parser]   JSON-LD   → name=HCLTech | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=HCLTech mobile | addr=Travel, Transport, Logistics and Hospitality | phone=None | email=None
[parser]   FullPage  → name=Supercharging Progress | addr=We give back to our communities, and we are focused on doing the right things for our planet and the communities where we work and live | phone=2025 1976 | email=None
[extractor]   ✔ Filled: company_name=HCLTech | address=Travel, Transport, Logistics and Hospitality | contact_number=2025 1976
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HCLTech
[extractor]   address        : Travel, Transport, Logistics and Hospitality
[extractor]   contact_number : 2025 1976
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.hcltech.com
[extractor]   homepage: fetched 177873 chars
[parser]   JSON-LD   → name=HCLTech | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Travel, Transport, Logistics and Hospitality | phone=None | email=None
[parser]   FullPage  → name=AI, Cloud and Engineering | addr=HCLTech’s RailTwin transformed a Class 1 freight rail network with real-time AI-driven digital twin, boosting efficiency, capacity and predictive operations | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HCLTech
[extractor]   address        : Travel, Transport, Logistics and Hospitality
[extractor]   contact_number : 2025 1976
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.hcltech.com/contact-us/request-for-services
[fetcher] requests: https://www.hcltech.com/contact-us/request-for-services
[extractor]   contact page: fetched 149275 chars
[parser]   JSON-LD   → name=HCLTech | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=HCLTech mobile | addr=Travel, Transport, Logistics and Hospitality | phone=None | email=HCLFederal@immixgroup.com
[parser]   FullPage  → name=HCLTech | addr=Plot No. 3A, Sector 126 | Noida – 201304, India | phone=None | email=HCLFederal@immixgroup.com
[extractor]   ✔ Filled: email_id=HCLFederal@immixgroup.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HCLTech
[extractor]   address        : Travel, Transport, Logistics and Hospitality
[extractor]   contact_number : 2025 1976
[extractor]   email_id       : HCLFederal@immixgroup.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via contact page. Done.
INFO:     127.0.0.1:53197 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:53209 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:57786 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.mphasis.com
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.mphasis.com/sitemap.xml
[fetcher] Trying sitemap: https://www.mphasis.com/sitemap.xml
[fetcher] Sitemap has 2 URLs
[fetcher] Trying sitemap: https://www.mphasis.com/sitemap.xml
[fetcher] Sitemap has 2 URLs
[fetcher] Trying sitemap: https://www.mphasis.com/sitemap_index.xml
[fetcher] HTTP 0: https://www.mphasis.com/sitemap_index.xml
[fetcher] Trying sitemap: https://www.mphasis.com/sitemap.html
[fetcher] HTTP 0: https://www.mphasis.com/sitemap.html
[fetcher] Trying sitemap: https://www.mphasis.com/page-sitemap.xml
[fetcher] HTTP 0: https://www.mphasis.com/page-sitemap.xml
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.mphasis.com
[extractor]   homepage: fetched 193820 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=Mphasis: Customized Tech Solutions, Cloud, Transformation | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Theory Practice, an Mphasis Company | phone=None | email=None
[parser]   FullPage  → name=The Next Applied | addr=At Mphasis, we thrive on innovation. We turn ideas into action, delivering solutions like the Neo series to help enterprises stay efficient and competitive in an AI-driven world | phone=None | email=None
[extractor]   ✔ Filled: company_name=Mphasis: Customized Tech Solutions, Cloud, Transformation | address=Theory Practice, an Mphasis Company
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Mphasis: Customized Tech Solutions, Cloud, Transformation
[extractor]   address        : Theory Practice, an Mphasis Company
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.mphasis.com/home/corporate/contactus.html
[fetcher] requests: https://www.mphasis.com/home/corporate/contactus.html
[extractor]   contact page: fetched 139721 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Theory Practice, an Mphasis Company | phone=None | email=None
[parser]   FullPage  → name=Mphasis | addr=Raidurgam, Hyderabad-500032 - Telangana | phone=+1 (212) 686 6655 | email=None
[extractor]   ✔ Filled: contact_number=+1 (212) 686 6655
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Mphasis: Customized Tech Solutions, Cloud, Transformation
[extractor]   address        : Theory Practice, an Mphasis Company
[extractor]   contact_number : +1 (212) 686 6655
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.mphasis.com
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: a[href^='mailto:']
[extractor]   Selenium homepage: Selenium fetched 290248 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=Mphasis: Customized Tech Solutions, Cloud, Transformation | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Theory Practice, an Mphasis Company | phone=None | email=None
[parser]   FullPage  → name=The Next Applied | addr=At Mphasis, we thrive on innovation. We turn ideas into action, delivering solutions like the Neo series to help enterprises stay efficient and competitive in an AI-driven world | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Mphasis: Customized Tech Solutions, Cloud, Transformation
[extractor]   address        : Theory Practice, an Mphasis Company
[extractor]   contact_number : +1 (212) 686 6655
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://www.mphasis.com/home/corporate/contactus.html
[fetcher] Selenium: https://www.mphasis.com/home/corporate/contactus.html
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: a[href^='mailto:']
[extractor]   Selenium contact page: Selenium fetched 234102 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Theory Practice, an Mphasis Company | phone=None | email=None
[parser]   FullPage  → name=Mphasis | addr=Raidurgam, Hyderabad-500032 - Telangana | phone=+1 (212) 686 6655 | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Mphasis: Customized Tech Solutions, Cloud, Transformation
[extractor]   address        : Theory Practice, an Mphasis Company
[extractor]   contact_number : +1 (212) 686 6655
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ══ EXTRACTION COMPLETE ══ 3/4 fields found ══
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Mphasis: Customized Tech Solutions, Cloud, Transformation
[extractor]   address        : Theory Practice, an Mphasis Company
[extractor]   contact_number : +1 (212) 686 6655
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────
INFO:     127.0.0.1:57787 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:63304 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:51896 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.mindtree.com
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] Trying sitemap: https://www.mindtree.com/sitemap.xml
[fetcher] Sitemap has 5 URLs
[fetcher] Trying sitemap: https://www.mindtree.com/sitemap_index.xml
[fetcher] Sitemap has 5 URLs
[fetcher] Trying sitemap: https://www.mindtree.com/sitemap.html
[fetcher] Sitemap has 5 URLs
[fetcher] Trying sitemap: https://www.mindtree.com/page-sitemap.xml
[fetcher] Sitemap has 5 URLs
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.mindtree.com
[extractor]   homepage: fetched 174474 chars
[parser]   JSON-LD   → name=LTM | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=LTIMindtree Logo | addr=The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it | phone=None | email=None
[parser]   FullPage  → name=LTIMindtree is now LTM | addr=Our technology and domain expertise converge to create new ways of working, new productivity paradigms, and new roads to value | phone=None | email=None
[extractor]   ✔ Filled: company_name=LTM | address=The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : LTM
[extractor]   address        : The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.mindtree.com/content/ltimcorporatewebsite/us/contactus
[fetcher] requests: https://www.mindtree.com/content/ltimcorporatewebsite/us/contactus
[extractor]   contact page: fetched 174474 chars
[parser]   JSON-LD   → name=LTM | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=LTIMindtree Logo | addr=The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it | phone=None | email=None
[parser]   FullPage  → name=LTIMindtree is now LTM | addr=Our technology and domain expertise converge to create new ways of working, new productivity paradigms, and new roads to value | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : LTM
[extractor]   address        : The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.mindtree.com
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium homepage: Selenium fetched 351663 chars
[parser]   JSON-LD   → name=LTM | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=LTIMindtree Logo | addr=The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it | phone=None | email=None
[parser]   FullPage  → name=LTIMindtree is now LTM | addr=Our technology and domain expertise converge to create new ways of working, new productivity paradigms, and new roads to value | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : LTM
[extractor]   address        : The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://www.mindtree.com/content/ltimcorporatewebsite/us/contactus
[fetcher] Selenium: https://www.mindtree.com/content/ltimcorporatewebsite/us/contactus
INFO:     127.0.0.1:51223 - "GET /api/history/ HTTP/1.1" 200 OK
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium contact page: Selenium fetched 351663 chars
[parser]   JSON-LD   → name=LTM | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=LTIMindtree Logo | addr=The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it | phone=None | email=None
[parser]   FullPage  → name=LTIMindtree is now LTM | addr=Our technology and domain expertise converge to create new ways of working, new productivity paradigms, and new roads to value | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : LTM
[extractor]   address        : The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ══ EXTRACTION COMPLETE ══ 2/4 fields found ══
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : LTM
[extractor]   address        : The most forward-thinking leaders aren't just adopting new tools. They are taking Business Creativity to the next level. To not simply outperform the market, but to Outcreate it
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────
INFO:     127.0.0.1:49876 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.hexaware.com
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://hexaware.com/sitemap.xml
[fetcher] Trying sitemap: https://hexaware.com/sitemap.xml
[fetcher] Sitemap has 3612 URLs
[fetcher] Best contact URL from sitemap: https://hexaware.com/contact-us/
[extractor]   Sitemap gave us: https://hexaware.com/contact-us/
[fetcher] requests: https://hexaware.com/contact-us/
[extractor]   sitemap contact page: fetched 124628 chars
[parser]   JSON-LD   → name=Hexaware Technologies | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Technology, Products & Platforms | phone=None | email=None
[parser]   FullPage  → name=Hexaware Technologies | addr=None | phone=None | email=None
[extractor]   ✔ Filled: company_name=Hexaware Technologies | address=Technology, Products & Platforms
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.hexaware.com
[extractor]   homepage: fetched 178945 chars
[parser]   JSON-LD   → name=Hexaware Technologies | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Technology, Products & Platforms | phone=None | email=None
[parser]   FullPage  → name=Hexaware Technologies | addr=Learn how a leading European print technology company transformed finance operations leveraging SAP S/4HANA, automation, and AI-driven multilingual support | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://hexaware.com/contact-us/
[fetcher] requests: https://hexaware.com/contact-us/
[extractor]   contact page: fetched 124628 chars
[parser]   JSON-LD   → name=Hexaware Technologies | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Technology, Products & Platforms | phone=None | email=None
[parser]   FullPage  → name=Hexaware Technologies | addr=None | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.hexaware.com
[fetcher] Selenium page loaded
INFO:     127.0.0.1:52036 - "GET /api/history/ HTTP/1.1" 200 OK
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium homepage: Selenium fetched 330500 chars
[parser]   JSON-LD   → name=Hexaware Technologies | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Powered by Onetrust | addr=Technology, Products & Platforms | phone=None | email=None
[parser]   FullPage  → name=Hexaware Technologies | addr=Learn how a leading European print technology company transformed finance operations leveraging SAP S/4HANA, automation, and AI-driven multilingual support | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://hexaware.com/contact-us/
[fetcher] Selenium: https://hexaware.com/contact-us/
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium contact page: Selenium fetched 272426 chars
[parser]   JSON-LD   → name=Hexaware Technologies | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Powered by Onetrust | addr=Technology, Products & Platforms | phone=None | email=None
[parser]   FullPage  → name=Hexaware Technologies | addr=None | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ══ EXTRACTION COMPLETE ══ 2/4 fields found ══
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Hexaware Technologies
[extractor]   address        : Technology, Products & Platforms
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────
INFO:     127.0.0.1:56863 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.zoho.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: http://www.zoho.com/sitemap-index.xml
[fetcher] Trying sitemap: http://www.zoho.com/sitemap-index.xml
[fetcher] Sitemap has 480 URLs
[fetcher] Trying sitemap: https://www.zoho.com/sitemap.xml
[fetcher] Sitemap has 503 URLs
[fetcher] Trying sitemap: https://www.zoho.com/sitemap_index.xml
[fetcher] HTTP 0: https://www.zoho.com/sitemap_index.xml
[fetcher] Trying sitemap: https://www.zoho.com/sitemap.html
[fetcher] HTTP 0: https://www.zoho.com/sitemap.html
[fetcher] Trying sitemap: https://www.zoho.com/page-sitemap.xml
[fetcher] HTTP 0: https://www.zoho.com/page-sitemap.xml
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.zoho.com
[extractor]   homepage: fetched 16381 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=Zoho | addr=None | phone=None | email=None
[extractor]   ✔ Filled: company_name=Zoho
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Zoho
[extractor]   address        : ❌ missing
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   No contact/about link found in homepage HTML

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.zoho.com
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: a[href^='mailto:']
[extractor]   Selenium homepage: Selenium fetched 147080 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=18001031123 | email=sales@zohocorp.com
[parser]   FullPage  → name=Zoho | addr=Unified project management platform for intelligent, data-driven work | phone=18001031123 | email=sales@zohocorp.com
[extractor]   ✔ Filled: address=Unified project management platform for intelligent, data-driven work | contact_number=18001031123 | email_id=sales@zohocorp.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Zoho
[extractor]   address        : Unified project management platform for intelligent, data-driven work
[extractor]   contact_number : 18001031123
[extractor]   email_id       : sales@zohocorp.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via Selenium homepage. Done.
INFO:     127.0.0.1:56868 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:58735 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:65505 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.freshworks.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.freshworks.com/sitemaps/index.xml
[fetcher] Trying sitemap: https://www.freshworks.com/sitemaps/index.xml
[fetcher] Sitemap has 7 URLs
[fetcher] Trying sitemap: https://www.freshworks.com/sitemap.xml
[fetcher] HTTP 0: https://www.freshworks.com/sitemap.xml
[fetcher] Trying sitemap: https://www.freshworks.com/sitemap_index.xml
[fetcher] HTTP 0: https://www.freshworks.com/sitemap_index.xml
[fetcher] Trying sitemap: https://www.freshworks.com/sitemap.html
[fetcher] HTTP 0: https://www.freshworks.com/sitemap.html
[fetcher] Trying sitemap: https://www.freshworks.com/page-sitemap.xml
[fetcher] HTTP 0: https://www.freshworks.com/page-sitemap.xml
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.freshworks.com
[fetcher] HTTP 0: https://www.freshworks.com
[extractor]   homepage: no HTML returned

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.freshworks.com
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: a[href^='mailto:']
[extractor]   Selenium homepage: Selenium fetched 2019764 chars
[parser]   JSON-LD   → name=Freshworks Inc | addr=2950 S. Delaware Street, Suite 201, San Mateo, CA, 94403, US | phone=+1-855-747-6767 | email=support@freshworks.com
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Freshworks Logo Dark | addr=Freshsales Suite | phone=None | email=sales@freshworks.com
[parser]   FullPage  → name=Freshworks | addr=None | phone=None | email=sales@freshworks.com
[extractor]   ✔ Filled: company_name=Freshworks Inc | address=2950 S. Delaware Street, Suite 201, San Mateo, CA, 94403, US | contact_number=+1-855-747-6767 | email_id=support@freshworks.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Freshworks Inc
[extractor]   address        : 2950 S. Delaware Street, Suite 201, San Mateo, CA, 94403, US
[extractor]   contact_number : +1-855-747-6767
[extractor]   email_id       : support@freshworks.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via Selenium homepage. Done.
INFO:     127.0.0.1:62348 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:55575 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.atlassian.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.atlassian.com/sitemap.xml
[fetcher] Trying sitemap: https://www.atlassian.com/sitemap.xml
[fetcher] Sitemap has 22561 URLs
[fetcher] Best contact URL from sitemap: https://www.atlassian.com/company/contact
[extractor]   Sitemap gave us: https://www.atlassian.com/company/contact
[fetcher] requests: https://www.atlassian.com/company/contact
[extractor]   sitemap contact page: fetched 194144 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=Atlassian | addr=San Francisco, CA 94104 United States | phone=61292621443 | email=press@atlassian.com
[parser]   FullPage  → name=Atlassian | addr=San Francisco, CA 94104 United States | phone=61292621443 | email=press@atlassian.com
[extractor]   ✔ Filled: company_name=Atlassian | address=San Francisco, CA 94104 United States | contact_number=61292621443 | email_id=press@atlassian.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Atlassian
[extractor]   address        : San Francisco, CA 94104 United States
[extractor]   contact_number : 61292621443
[extractor]   email_id       : press@atlassian.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via sitemap. Done.
INFO:     127.0.0.1:55576 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:55581 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:51587 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.zendesk.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] robots.txt sitemap: https://www.zendesk.com/generated_sitemap.xml
[fetcher] Trying sitemap: https://www.zendesk.com/generated_sitemap.xml
[fetcher] Sitemap has 2 URLs
[fetcher] Trying sitemap: https://www.zendesk.com/sitemap.xml
[fetcher] Sitemap has 2 URLs
[fetcher] Trying sitemap: https://www.zendesk.com/sitemap_index.xml
[fetcher] HTTP 0: https://www.zendesk.com/sitemap_index.xml
[fetcher] Trying sitemap: https://www.zendesk.com/sitemap.html
[fetcher] Sitemap has 39 URLs
[fetcher] Trying sitemap: https://www.zendesk.com/page-sitemap.xml
[fetcher] HTTP 0: https://www.zendesk.com/page-sitemap.xml
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.zendesk.com
[extractor]   homepage: fetched 841532 chars
[parser]   JSON-LD   → name=Zendesk | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=route work more accurately | phone=None | email=None
[parser]   FullPage  → name=Zendesk | addr=None | phone=None | email=None
[extractor]   ✔ Filled: company_name=Zendesk | address=route work more accurately
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Zendesk
[extractor]   address        : route work more accurately
[extractor]   contact_number : ❌ missing
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.zendesk.com/in/contact/
[fetcher] requests: https://www.zendesk.com/in/contact/
[extractor]   contact page: fetched 602585 chars
[parser]   JSON-LD   → name=Zendesk | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=Zendesk | addr=San Francisco, CA 94105 | phone=18888519456 | email=ask.philippines@zendesk.com
[extractor]   ✔ Filled: contact_number=18888519456 | email_id=ask.philippines@zendesk.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Zendesk
[extractor]   address        : route work more accurately
[extractor]   contact_number : 18888519456
[extractor]   email_id       : ask.philippines@zendesk.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via contact page. Done.
INFO:     127.0.0.1:51588 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:64734 - "GET /api/history/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:63844 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.hubspot.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] Trying sitemap: https://www.hubspot.com/sitemap.xml
[fetcher] Sitemap has 3157 URLs
[fetcher] Best contact URL from sitemap: https://www.hubspot.com/company/contact
[extractor]   Sitemap gave us: https://www.hubspot.com/company/contact
[fetcher] requests: https://www.hubspot.com/company/contact
[extractor]   sitemap contact page: fetched 2147710 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=HubSpot | addr=San Francisco, CA 94104 | phone=18884827768 | email=None
[parser]   FullPage  → name=HubSpot | addr=San Francisco, CA 94104 | phone=18884827768 | email=None
[extractor]   ✔ Filled: company_name=HubSpot | address=San Francisco, CA 94104 | contact_number=18884827768
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.hubspot.com
[extractor]   homepage: fetched 622808 chars
[parser]   JSON-LD   → name=HubSpot | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=HubSpot | addr=Drive retention with actionable insights, customer health scores, and real-time usage data | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.hubspot.com/www.hubspot.com/company/contact
[fetcher] requests: https://www.hubspot.com/www.hubspot.com/company/contact
[fetcher] HTTP 0: https://www.hubspot.com/www.hubspot.com/company/contact
[extractor]   contact page: no HTML returned
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.hubspot.com
[fetcher] Selenium page loaded
INFO:     127.0.0.1:61105 - "GET /api/history/ HTTP/1.1" 200 OK
[fetcher] Selenium found contact element: [class*='contact']
[extractor]   Selenium homepage: Selenium fetched 756618 chars
[parser]   JSON-LD   → name=HubSpot | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=None | phone=None | email=None
[parser]   FullPage  → name=HubSpot | addr=Drive retention with actionable insights, customer health scores, and real-time usage data | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://www.hubspot.com/company/contact?hubs_content=www.hubspot.com/&hubs_content-cta=nav-utility-contact
[fetcher] Selenium: https://www.hubspot.com/company/contact?hubs_content=www.hubspot.com/&hubs_content-cta=nav-utility-contact
INFO:     127.0.0.1:60347 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.twilio.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] Trying sitemap: https://www.twilio.com/sitemap.xml
[fetcher] Sitemap has 7 URLs
[fetcher] Trying sitemap: https://www.twilio.com/sitemap_index.xml
[fetcher] HTTP 0: https://www.twilio.com/sitemap_index.xml
[fetcher] Trying sitemap: https://www.twilio.com/sitemap.html
[fetcher] HTTP 0: https://www.twilio.com/sitemap.html
[fetcher] Trying sitemap: https://www.twilio.com/page-sitemap.xml
[fetcher] Selenium page loaded
[fetcher] HTTP 0: https://www.twilio.com/page-sitemap.xml
[fetcher] No sitemap found or no contact URL in sitemap
[extractor]   No sitemap contact URL found

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.twilio.com
[extractor]   homepage: fetched 713839 chars
[parser]   JSON-LD   → name=Twilio | addr=None | phone=None | email=contact@twilio.com
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Twilio gives you the tools to connect digital experiences on any channel, full customer context, and AI to work efficiently. All on a single platform with flexible plans and pay-as-you-go pricing | phone=None | email=None
[parser]   FullPage  → name=Twilio | addr=Your toolkit is expanding. Discover a new generation of building blocks designed to orchestrate context-rich conversations across channels, for humans and AI agents | phone=+15017122661 | email=None
[extractor]   ✔ Filled: company_name=Twilio | address=Twilio gives you the tools to connect digital experiences on any channel, full customer context, and AI to work efficiently. All on a single platform with flexible plans and pay-as-you-go pricing | contact_number=+15017122661 | email_id=contact@twilio.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Twilio
[extractor]   address        : Twilio gives you the tools to connect digital experiences on any channel, full customer context, and AI to work efficiently. All on a single platform with flexible plans and pay-as-you-go pricing
[extractor]   contact_number : +15017122661
[extractor]   email_id       : contact@twilio.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via homepage. Done.
INFO:     127.0.0.1:59479 - "POST /api/extract/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:53579 - "GET /api/history/ HTTP/1.1" 200 OK
[fetcher] Selenium found contact element: a[href^='tel:']
[extractor]   Selenium contact page: Selenium fetched 2292071 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Cambridge, MA 02141 | phone=+18884827768 | email=None
[parser]   FullPage  → name=HubSpot | addr=San Francisco, CA 94104 | phone=+18884827768 | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ══ EXTRACTION COMPLETE ══ 3/4 fields found ══
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : HubSpot
[extractor]   address        : San Francisco, CA 94104
[extractor]   contact_number : 18884827768
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────
INFO:     127.0.0.1:51125 - "GET /api/history/ HTTP/1.1" 200 OK

[extractor] ╔══════════════════════════════════════════════════╗
[extractor] ║  Extracting: https://www.tatamotors.com/
[extractor] ╚══════════════════════════════════════════════════╝

[extractor] ── STEP 1: robots.txt + Sitemap scan ────────────────
[fetcher] Trying sitemap: https://www.tatamotors.com/sitemap.xml
[fetcher] Sitemap has 26 URLs
[fetcher] Best contact URL from sitemap: https://www.tatamotors.com/contact-us/
[extractor]   Sitemap gave us: https://www.tatamotors.com/contact-us/
[fetcher] requests: https://www.tatamotors.com/contact-us/
[extractor]   sitemap contact page: fetched 82183 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Planet resilience | phone=18002097979 | email=None
[parser]   FullPage  → name=Tata Motors | addr=Worli, Mumbai - 400 018 | phone=18002097979 | email=None
[extractor]   ✔ Filled: company_name=Tata Motors | address=Planet resilience | contact_number=18002097979
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Tata Motors
[extractor]   address        : Planet resilience
[extractor]   contact_number : 18002097979
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 2: Homepage via requests ────────────────────
[fetcher] requests: https://www.tatamotors.com
[extractor]   homepage: fetched 95138 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Planet resilience | phone=None | email=None
[parser]   FullPage  → name=Tata Motors | addr=The social impact arm committed to sustainable community development through initiatives in education, healthcare, water conservation, and skill-building | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Tata Motors
[extractor]   address        : Planet resilience
[extractor]   contact_number : 18002097979
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 3: Contact page from homepage links ──────────
[extractor]   Found: https://www.tatamotors.com/contact-us
[fetcher] requests: https://www.tatamotors.com/contact-us
[extractor]   contact page: fetched 82183 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Planet resilience | phone=18002097979 | email=None
[parser]   FullPage  → name=Tata Motors | addr=Worli, Mumbai - 400 018 | phone=18002097979 | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Tata Motors
[extractor]   address        : Planet resilience
[extractor]   contact_number : 18002097979
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 4: Selenium on homepage ───────────────────────
[fetcher] Selenium: https://www.tatamotors.com
[fetcher] Selenium page loaded
INFO:     127.0.0.1:49628 - "GET /api/history/ HTTP/1.1" 200 OK
[extractor]   Selenium homepage: Selenium fetched 100233 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Planet resilience | phone=None | email=None
[parser]   FullPage  → name=Tata Motors | addr=The social impact arm committed to sustainable community development through initiatives in education, healthcare, water conservation, and skill-building | phone=None | email=None
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Tata Motors
[extractor]   address        : Planet resilience
[extractor]   contact_number : 18002097979
[extractor]   email_id       : ❌ missing
[extractor] ────────────────────────────────────────────────

[extractor] ── STEP 5: Contact page from Selenium HTML ────────────
[extractor]   Found: https://www.tatamotors.com/contact-us
[fetcher] Selenium: https://www.tatamotors.com/contact-us
[fetcher] Selenium page loaded
[fetcher] Selenium found contact element: a[href^='mailto:']
[extractor]   Selenium contact page: Selenium fetched 79678 chars
[parser]   JSON-LD   → name=None | addr=None | phone=None | email=None
[parser]   Microdata → name=None | addr=None | phone=None | email=None
[parser]   Footer    → name=None | addr=Planet resilience | phone=18002097979 | email=cac@tatamotors.com
[parser]   FullPage  → name=Tata Motors | addr=Worli, Mumbai - 400 018 | phone=18002097979 | email=cac@tatamotors.com
[extractor]   ✔ Filled: email_id=cac@tatamotors.com
[extractor] ── Current Values ───────────────────────────────
[extractor]   company_name   : Tata Motors
[extractor]   address        : Planet resilience
[extractor]   contact_number : 18002097979
[extractor]   email_id       : cac@tatamotors.com
[extractor] ────────────────────────────────────────────────
[extractor] ✅ All fields found via Selenium contact page. Done.
