import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import requests
import streamlit as st

API_BASE = os.getenv("API_BASE", "http://localhost:8000/api")

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Company Info Extractor",
    page_icon="🏢",
    layout="wide"
)

# ── Styles ───────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.title-wrap { text-align:center; padding: 1.5rem 0 0.5rem; }
.title-wrap h1 { font-size:2.4rem; font-weight:800; color:#1a56a0; margin-bottom:0.2rem; }
.title-wrap p  { color:#888; font-size:1rem; }

.result-card {
    background:#f8fbff; border:1px solid #d0e4f7;
    border-radius:12px; padding:1.5rem 2rem; margin-top:1.2rem;
}
.result-card h3 { color:#1a56a0; border-bottom:2px solid #d0e4f7; padding-bottom:0.5rem; }

.field-row {
    display:flex; align-items:flex-start; gap:1rem;
    padding:0.55rem 0; border-bottom:1px solid #eef3fa;
}
.field-row:last-child { border-bottom:none; }
.field-icon  { font-size:1.2rem; min-width:28px; }
.field-label { font-weight:600; color:#555; font-size:0.82rem;
               text-transform:uppercase; letter-spacing:.05em; min-width:130px; }
.field-value { color:#111; font-size:0.95rem; word-break:break-word; }
.field-miss  { color:#bbb; font-style:italic; font-size:0.88rem; }

.badge-ok   { background:#e6f4ea; color:#2d7a3a; border-radius:20px; padding:2px 10px; font-size:.75rem; font-weight:600; }
.badge-part { background:#fff3e0; color:#b45309; border-radius:20px; padding:2px 10px; font-size:.75rem; font-weight:600; }
.badge-fail { background:#fdecea; color:#c0392b; border-radius:20px; padding:2px 10px; font-size:.75rem; font-weight:600; }

.hist-row { background:#fff; border:1px solid #e0eaf6; border-radius:8px;
            padding:.7rem 1rem; margin-bottom:.5rem; font-size:.88rem; }
.hist-url { color:#2e75b6; font-weight:600; word-break:break-all; }
.hist-ts  { color:#aaa; font-size:.78rem; }

.stButton>button {
    background:#1a56a0; color:#fff; border:none; border-radius:8px;
    padding:.5rem 1.8rem; font-size:1rem; font-weight:600; width:100%;
}
.stButton>button:hover { background:#154a8a; color:#fff; }
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-wrap">
  <h1>🏢 Company Info Extractor</h1>
  <p>Enter a company URL — we'll pull the name, address, phone & email automatically</p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ── Tabs ─────────────────────────────────────────────────────────────────────
tab_extract, tab_history = st.tabs(["🔍 Extract", "🕓 History"])

# ════════════════════════════════════════════════════════════════
# TAB 1 — EXTRACT
# ════════════════════════════════════════════════════════════════
with tab_extract:
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        url_input = st.text_input(
            "URL", placeholder="e.g. https://www.infosys.com",
            label_visibility="collapsed"
        )
    with col_btn:
        go = st.button("Extract")

    st.markdown(
        "<p style='font-size:.8rem;color:#aaa;margin-top:.2rem'>"
        "Try: infosys.com &nbsp;|&nbsp; wipro.com &nbsp;|&nbsp; tcs.com &nbsp;|&nbsp; hcltech.com"
        "</p>", unsafe_allow_html=True
    )

    if go:
        if not url_input.strip():
            st.warning("Please enter a URL.")
        else:
            url = url_input.strip()
            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            with st.spinner("🔍 Scanning website..."):
                try:
                    resp = requests.post(
                        f"{API_BASE}/extract/",
                        json={"url": url},
                        timeout=30
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                    else:
                        st.error(f"API error {resp.status_code}: {resp.json().get('detail','Unknown error')}")
                        data = None
                except requests.exceptions.ConnectionError:
                    st.error("❌ Cannot connect to the backend API. Make sure `uvicorn main:app` is running.")
                    data = None
                except Exception as e:
                    st.error(f"Unexpected error: {e}")
                    data = None

            if data:
                fields = [
                    ("🏷️", "Company Name",    data.get("company_name")),
                    ("📍", "Address",         data.get("address")),
                    ("📞", "Contact Number",  data.get("contact_number")),
                    ("✉️", "Email ID",        data.get("email_id")),
                ]
                found = sum(1 for _, _, v in fields if v)
                badge = (
                    '<span class="badge-ok">✔ All fields found</span>'   if found == 4 else
                    f'<span class="badge-part">⚠ {found}/4 fields found</span>' if found > 0 else
                    '<span class="badge-fail">✘ Nothing extracted</span>'
                )

                rows = ""
                for icon, label, val in fields:
                    if val:
                        rows += f'<div class="field-row"><span class="field-icon">{icon}</span><span class="field-label">{label}</span><span class="field-value">{val}</span></div>'
                    else:
                        rows += f'<div class="field-row"><span class="field-icon">{icon}</span><span class="field-label">{label}</span><span class="field-miss">Not found</span></div>'

                st.markdown(f"""
                <div class="result-card">
                  <h3>Results &nbsp; {badge}</h3>
                  {rows}
                </div>
                <p style="font-size:.78rem;color:#aaa;text-align:center;margin-top:.5rem">
                  Source: <a href="{url}" target="_blank" style="color:#2e75b6">{url}</a>
                  &nbsp;|&nbsp; Saved as record #{data.get('id')}
                </p>
                """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════
# TAB 2 — HISTORY
# ════════════════════════════════════════════════════════════════
with tab_history:
    st.markdown("#### Past Extractions")

    if st.button("🔄 Refresh"):
        st.rerun()

    try:
        hist_resp = requests.get(f"{API_BASE}/history/", timeout=10)
        records   = hist_resp.json() if hist_resp.status_code == 200 else []
    except Exception:
        records = []
        st.error("Cannot reach backend API.")

    if not records:
        st.info("No extractions yet. Go to the Extract tab and try a URL!")
    else:
        for rec in records:
            status_icon = "✅" if rec["status"] == "success" else ("⚠️" if rec["status"] == "partial" else "❌")
            with st.expander(f"{status_icon}  {rec['url']}   —   {rec.get('created_at','')[:19]}"):
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(f"**🏷️ Company:** {rec.get('company_name') or '—'}")
                    st.markdown(f"**📍 Address:** {rec.get('address') or '—'}")
                with c2:
                    st.markdown(f"**📞 Phone:** {rec.get('contact_number') or '—'}")
                    st.markdown(f"**✉️ Email:** {rec.get('email_id') or '—'}")

                if st.button("🗑 Delete", key=f"del_{rec['id']}"):
                    del_resp = requests.delete(f"{API_BASE}/history/{rec['id']}", timeout=10)
                    if del_resp.status_code == 200:
                        st.success("Deleted.")
                        st.rerun()
