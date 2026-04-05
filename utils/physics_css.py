"""
Anti-Gravity CSS injection for the Multimodal Space Dashboard.
Contains all glassmorphism, parallax, floating, and micro-interaction styles.
"""

ANTI_GRAVITY_CSS = """
<style>
    /* ═══════════════════════════════════════════════════
       DEEP SPACE BACKGROUND WITH PARALLAX LAYERS
       ═══════════════════════════════════════════════════ */
    .stApp {
        background: linear-gradient(135deg, #0c0e1b 0%, #1a1d3a 50%, #0f0c29 100%);
        background-attachment: fixed;
    }

    /* Starfield particle overlay */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image:
            radial-gradient(1.5px 1.5px at 20px 30px,  rgba(255,255,255,0.5), transparent),
            radial-gradient(1px 1px at 40px 70px,       rgba(200,200,255,0.4), transparent),
            radial-gradient(1.2px 1.2px at 90px 40px,   rgba(180,200,255,0.3), transparent),
            radial-gradient(1px 1px at 130px 80px,       rgba(255,255,255,0.35), transparent),
            radial-gradient(1.5px 1.5px at 160px 30px,  rgba(200,220,255,0.45), transparent);
        background-size: 200px 200px;
        animation: starDrift 120s linear infinite;
        pointer-events: none;
        z-index: 0;
    }

    @keyframes starDrift {
        from { background-position: 0 0; }
        to   { background-position: 1000px 500px; }
    }

    /* ═══════════════════════════════════════════════════
       FLOATING GLASSMORPHISM CARDS
       ═══════════════════════════════════════════════════ */
    div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stMetric"]),
    div[data-testid="stExpander"],
    div.glass-card {
        background: rgba(255, 255, 255, 0.03) !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border-radius: 20px !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37) !important;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        padding: 1rem !important;
    }

    /* Anti-gravity hover levitation */
    div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stMetric"]):hover,
    div[data-testid="stExpander"]:hover,
    div.glass-card:hover {
        transform: translateY(-8px) scale(1.02) !important;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5) !important;
        border-color: rgba(255, 255, 255, 0.2) !important;
    }

    /* ═══════════════════════════════════════════════════
       FLOATING NAVIGATION (SIDEBAR)
       ═══════════════════════════════════════════════════ */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(12, 14, 27, 0.95) 0%, rgba(26, 29, 58, 0.9) 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.06) !important;
    }

    section[data-testid="stSidebar"] [data-testid="stRadio"] label {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(8px);
        border-radius: 12px;
        padding: 10px 14px !important;
        margin-bottom: 6px;
        border: 1px solid rgba(255, 255, 255, 0.06);
        transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    section[data-testid="stSidebar"] [data-testid="stRadio"] label:nth-child(1) { animation: sidebarFloat 0.6s ease-out 0.1s both; }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:nth-child(2) { animation: sidebarFloat 0.6s ease-out 0.2s both; }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:nth-child(3) { animation: sidebarFloat 0.6s ease-out 0.3s both; }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:nth-child(4) { animation: sidebarFloat 0.6s ease-out 0.4s both; }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:nth-child(5) { animation: sidebarFloat 0.6s ease-out 0.5s both; }

    @keyframes sidebarFloat {
        from { opacity: 0; transform: translateY(20px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        transform: translateY(-4px) scale(1.02);
        background: rgba(102, 126, 234, 0.15);
        border-color: rgba(102, 126, 234, 0.3);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.15);
    }

    /* ═══════════════════════════════════════════════════
       WEIGHTLESS TYPOGRAPHY WITH GLOW
       ═══════════════════════════════════════════════════ */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    h1 {
        font-family: 'Outfit', sans-serif !important;
        color: #e8eaff !important;
        text-shadow: 0 0 30px rgba(102, 126, 234, 0.4), 0 0 60px rgba(118, 75, 162, 0.15) !important;
        letter-spacing: 0.03em !important;
        font-weight: 600 !important;
        font-size: 2.2rem !important;
    }

    h2, h3 {
        font-family: 'Outfit', sans-serif !important;
        color: #d0d4ff !important;
        text-shadow: 0 0 20px rgba(100, 150, 255, 0.25) !important;
        letter-spacing: 0.02em !important;
    }

    p, span, li, div {
        color: #b8bce0 !important;
    }

    /* ═══════════════════════════════════════════════════
       GRADIENT METRIC VALUES
       ═══════════════════════════════════════════════════ */
    [data-testid="stMetricValue"] {
        font-family: 'Outfit', sans-serif !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }

    [data-testid="stMetricLabel"] {
        color: #8b90b8 !important;
        font-size: 0.85rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.08em !important;
    }

    /* ═══════════════════════════════════════════════════
       FLOATING ANIMATION FOR SPINNERS / LOADING
       ═══════════════════════════════════════════════════ */
    @keyframes float {
        0%   { transform: translateY(0px); }
        50%  { transform: translateY(-12px); }
        100% { transform: translateY(0px); }
    }

    .stSpinner > div {
        animation: float 3s ease-in-out infinite !important;
    }

    /* ═══════════════════════════════════════════════════
       SIGNAL LOST ANIMATION (for API failures)
       ═══════════════════════════════════════════════════ */
    @keyframes glitch {
        0%   { transform: translate(0); }
        20%  { transform: translate(-2px, 2px); }
        40%  { transform: translate(2px, -2px); }
        60%  { transform: translate(-1px, -1px); }
        80%  { transform: translate(1px, 1px); }
        100% { transform: translate(0); }
    }

    .signal-lost {
        animation: glitch 0.5s ease-in-out infinite alternate;
        color: #ff6b6b !important;
        text-shadow: 0 0 10px rgba(255, 107, 107, 0.5);
        font-family: 'Outfit', monospace !important;
        font-size: 1.4rem;
        text-align: center;
        padding: 2rem;
    }

    /* ═══════════════════════════════════════════════════
       NEO ALERT PULSE (for close-approach objects)
       ═══════════════════════════════════════════════════ */
    @keyframes dangerPulse {
        0%   { box-shadow: 0 0 5px rgba(255, 200, 50, 0.4); }
        50%  { box-shadow: 0 0 20px rgba(255, 200, 50, 0.8), 0 0 40px rgba(255, 100, 50, 0.3); }
        100% { box-shadow: 0 0 5px rgba(255, 200, 50, 0.4); }
    }

    .neo-alert {
        animation: dangerPulse 2s ease-in-out infinite;
        border: 1px solid rgba(255, 200, 50, 0.5) !important;
        border-radius: 10px;
        padding: 0.8rem 1rem;
        background: rgba(255, 200, 50, 0.08) !important;
    }

    /* ═══════════════════════════════════════════════════
       BUTTONS — PREMIUM GRADIENT STYLE
       ═══════════════════════════════════════════════════ */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.02em !important;
        transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    }

    .stButton > button:hover {
        transform: translateY(-3px) scale(1.03) !important;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5) !important;
    }

    .stButton > button:active {
        transform: translateY(0) scale(0.98) !important;
    }

    /* ═══════════════════════════════════════════════════
       IMAGES — FLOATING FRAME
       ═══════════════════════════════════════════════════ */
    img {
        border-radius: 16px !important;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4) !important;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
    }

    img:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 12px 40px rgba(102, 126, 234, 0.25) !important;
    }

    /* ═══════════════════════════════════════════════════
       CHAT BUBBLES — FLOATING ENTRANCE
       ═══════════════════════════════════════════════════ */
    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.04) !important;
        backdrop-filter: blur(12px) !important;
        border-radius: 18px !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        margin-bottom: 0.8rem !important;
        animation: chatFloat 0.5s ease-out both !important;
    }

    @keyframes chatFloat {
        from { opacity: 0; transform: translateY(15px) scale(0.97); }
        to   { opacity: 1; transform: translateY(0) scale(1); }
    }

    /* ═══════════════════════════════════════════════════
       INPUTS & SELECT BOXES — DARK GLASS STYLE
       ═══════════════════════════════════════════════════ */
    .stSelectbox > div > div,
    .stNumberInput > div > div > input,
    .stDateInput > div > div > input,
    .stTextInput > div > div > input,
    [data-testid="stChatInput"] textarea {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 12px !important;
        color: #e0e0ff !important;
        transition: border-color 0.3s ease !important;
    }

    .stSelectbox > div > div:focus-within,
    .stNumberInput > div > div > input:focus,
    .stDateInput > div > div > input:focus,
    .stTextInput > div > div > input:focus,
    [data-testid="stChatInput"] textarea:focus {
        border-color: rgba(102, 126, 234, 0.5) !important;
        box-shadow: 0 0 15px rgba(102, 126, 234, 0.15) !important;
    }

    /* ═══════════════════════════════════════════════════
       EXPANDERS — GLASS PANEL
       ═══════════════════════════════════════════════════ */
    details[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.03) !important;
        backdrop-filter: blur(12px) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
    }

    details[data-testid="stExpander"] summary {
        color: #d0d4ff !important;
        font-weight: 500 !important;
    }

    /* ═══════════════════════════════════════════════════
       DATA FRAMES / TABLES — GLASS STYLE
       ═══════════════════════════════════════════════════ */
    [data-testid="stDataFrame"] {
        border-radius: 16px !important;
        overflow: hidden !important;
    }

    /* ═══════════════════════════════════════════════════
       SCROLLBAR — MINIMAL SPACE THEME
       ═══════════════════════════════════════════════════ */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.02);
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(102, 126, 234, 0.3);
        border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(102, 126, 234, 0.5);
    }

    /* ═══════════════════════════════════════════════════
       MOBILE RESPONSIVE
       ═══════════════════════════════════════════════════ */
    @media (max-width: 768px) {
        div[data-testid="stVerticalBlock"] > div:hover {
            transform: none !important;
        }
        .stApp::before {
            animation: none !important;
        }
        h1 { font-size: 1.6rem !important; }
    }

    /* ═══════════════════════════════════════════════════
       DASHBOARD — KPI CARD GRID
       ═══════════════════════════════════════════════════ */
    .kpi-container {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        margin-bottom: 1.5rem;
    }

    .kpi-card {
        flex: 1;
        min-width: 140px;
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 18px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 1.2rem 1rem;
        text-align: center;
        transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
    }

    .kpi-card:hover {
        transform: translateY(-6px) scale(1.03);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.2);
        border-color: rgba(102, 126, 234, 0.3);
    }

    .kpi-icon {
        font-size: 1.8rem;
        margin-bottom: 0.3rem;
    }

    .kpi-value {
        font-family: 'Outfit', sans-serif;
        font-size: 1.9rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.2;
    }

    .kpi-label {
        font-size: 0.75rem;
        color: #8b90b8;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 0.25rem;
    }

    /* ═══════════════════════════════════════════════════
       DASHBOARD — SECTION HEADERS WITH GLOW DIVIDER
       ═══════════════════════════════════════════════════ */
    .dash-section-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.1rem;
        font-weight: 600;
        color: #c0c4f0 !important;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin: 1.5rem 0 0.8rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid rgba(102, 126, 234, 0.2);
        text-shadow: 0 0 12px rgba(102, 126, 234, 0.2);
    }

    /* ═══════════════════════════════════════════════════
       DASHBOARD — GLASS PANEL (for chart containers)
       ═══════════════════════════════════════════════════ */
    .dash-panel {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border-radius: 18px;
        border: 1px solid rgba(255, 255, 255, 0.07);
        padding: 1.2rem;
        box-shadow: 0 6px 25px rgba(0, 0, 0, 0.3);
        transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
        margin-bottom: 1rem;
    }

    .dash-panel:hover {
        border-color: rgba(255, 255, 255, 0.15);
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.4);
    }

    .dash-panel h4, .dash-panel h3 {
        margin-top: 0 !important;
    }

    /* ═══════════════════════════════════════════════════
       DASHBOARD — DONUT / PIE CHART (pure CSS + HTML)
       ═══════════════════════════════════════════════════ */
    .donut-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 1.5rem;
        padding: 0.5rem;
    }

    .donut-ring {
        width: 140px;
        height: 140px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
    }

    .donut-center {
        width: 90px;
        height: 90px;
        border-radius: 50%;
        background: rgba(12, 14, 27, 0.9);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
        position: absolute;
    }

    .donut-pct {
        font-family: 'Outfit', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea, #f093fb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .donut-sub {
        font-size: 0.65rem;
        color: #8b90b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    .donut-legend {
        display: flex;
        flex-direction: column;
        gap: 0.6rem;
    }

    .legend-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.85rem;
        color: #b8bce0;
    }

    .legend-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        flex-shrink: 0;
    }

    /* ═══════════════════════════════════════════════════
       DASHBOARD — APOD THUMBNAIL CARD
       ═══════════════════════════════════════════════════ */
    .apod-thumb-card {
        display: flex;
        gap: 1rem;
        align-items: center;
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 1rem;
        transition: all 0.35s ease;
    }

    .apod-thumb-card:hover {
        border-color: rgba(102, 126, 234, 0.3);
        transform: translateY(-3px);
    }

    .apod-thumb-card img {
        width: 120px;
        height: 90px;
        object-fit: cover;
        border-radius: 12px;
    }

    .apod-thumb-info h4 {
        margin: 0 0 0.3rem 0;
        font-size: 1rem;
        color: #d0d4ff !important;
    }

    .apod-thumb-info p {
        margin: 0;
        font-size: 0.8rem;
        color: #8b90b8 !important;
    }

    /* ═══════════════════════════════════════════════════
       BHARAT & GLOBAL SPECIALS
       ═══════════════════════════════════════════════════ */
    .isro-gradient {
        background: linear-gradient(135deg, #ff9933 0%, #ffffff 50%, #138808 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }

    .mission-badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
    }

    .badge-isro { background: rgba(255, 153, 51, 0.2); border: 1px solid rgba(255, 153, 51, 0.4); color: #ff9933 !important; }
    .badge-nasa { background: rgba(0, 82, 155, 0.2); border: 1px solid rgba(0, 82, 155, 0.4); color: #80bfff !important; }
    .badge-spacex { background: rgba(255, 255, 255, 0.1); border: 1px solid rgba(255, 255, 255, 0.3); color: #f0f0f0 !important; }

    /* Hide Streamlit branding for cleaner look */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
</style>
"""


def inject_css():
    """Inject the anti-gravity CSS into the Streamlit app."""
    import streamlit as st
    st.markdown(ANTI_GRAVITY_CSS, unsafe_allow_html=True)


# Re-usable HTML snippets
def signal_lost_html(message: str = "Signal Lost — Retrying uplink...") -> str:
    """Return HTML for the signal-lost error animation."""
    return f'<div class="signal-lost">📡 {message}</div>'


def neo_alert_html(name: str, distance_km: float) -> str:
    """Return HTML for a pulsing NEO close-approach alert."""
    return (
        f'<div class="neo-alert">'
        f'⚠️ <strong>{name}</strong> — Miss distance: <strong>{distance_km:,.0f} km</strong>'
        f'</div>'
    )


def build_kpi_html(cards: list) -> str:
    """Build the top-row KPI cards.

    `cards` is a list of dicts: [{"icon": "☄️", "value": "42", "label": "Asteroids"}, ...]
    """
    items = ""
    for c in cards:
        items += (
            f'<div class="kpi-card">'
            f'  <div class="kpi-icon">{c["icon"]}</div>'
            f'  <div class="kpi-value">{c["value"]}</div>'
            f'  <div class="kpi-label">{c["label"]}</div>'
            f'</div>'
        )
    return f'<div class="kpi-container">{items}</div>'


def build_donut_html(pct: float, label: str, items: list) -> str:
    """Build a CSS donut chart.

    `pct` is the main percentage (e.g. 95.2).
    `label` is the center label (e.g. "Success").
    `items` is a list of legend dicts: [{"color": "#667eea", "label": "Success (190)"}, ...]
    """
    # conic-gradient for the ring
    fill_deg = pct * 3.6  # 100% = 360deg
    gradient = f"conic-gradient(#667eea 0deg {fill_deg}deg, rgba(255,255,255,0.08) {fill_deg}deg 360deg)"

    legend = ""
    for item in items:
        legend += (
            f'<div class="legend-item">'
            f'  <div class="legend-dot" style="background:{item["color"]}"></div>'
            f'  {item["label"]}'
            f'</div>'
        )

    return (
        f'<div class="donut-container">'
        f'  <div class="donut-ring" style="background:{gradient}">'
        f'    <div class="donut-center">'
        f'      <div class="donut-pct">{pct:.1f}%</div>'
        f'      <div class="donut-sub">{label}</div>'
        f'    </div>'
        f'  </div>'
        f'  <div class="donut-legend">{legend}</div>'
        f'</div>'
    )


def build_section_title(text: str) -> str:
    """Return HTML for a dashboard section header with glow divider."""
    return f'<div class="dash-section-title">{text}</div>'


def build_mission_badge(agency: str) -> str:
    """Return HTML for a styled mission badge."""
    agency = agency.upper()
    css_class = "badge-isro" if "ISRO" in agency else ("badge-nasa" if "NASA" in agency else "badge-spacex")
    return f'<div class="mission-badge {css_class}">{agency}</div>'
