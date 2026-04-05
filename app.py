"""
╔══════════════════════════════════════════════════════════════════╗
║           MULTIMODAL SPACE DASHBOARD — ANTI-GRAVITY UI          ║
║  NASA · SpaceX · Gemini AI · Glassmorphism · Zero-G Physics     ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os
from datetime import datetime, timedelta
from collections import Counter

import numpy as np
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

# ── Load .env before anything else ────────────────────────────────
load_dotenv()

# ── Page Config (must be first Streamlit command) ─────────────────
st.set_page_config(
    page_title="Multimodal Space Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Inject Anti-Gravity CSS ──────────────────────────────────────
from utils.physics_css import (
    inject_css, signal_lost_html, neo_alert_html,
    build_kpi_html, build_donut_html, build_section_title,
    build_mission_badge,
)
inject_css()

# ── Import services ──────────────────────────────────────────────
from services.nasa_client import NASAService
from services.spacex_client import SpaceXService
from services.llm_service import LLMService
from services.spacedevs_client import SpaceDevsService


# ══════════════════════════════════════════════════════════════════
#  SERVICE INITIALIZATION
# ══════════════════════════════════════════════════════════════════

@st.cache_resource
def _init_services():
    return {
        "nasa": NASAService(os.getenv("NASA_API_KEY", "DEMO_KEY")),
        "spacex": SpaceXService(),
        "llm": LLMService(),
        "spacedevs": SpaceDevsService(),
    }

svc = _init_services()

# LLM availability banner
if not svc["llm"].available:
    st.sidebar.warning("🔌 **Offline Mode** — AI features disabled. Add `GOOGLE_API_KEY` to `.env`.")


# ══════════════════════════════════════════════════════════════════
#  SIDEBAR NAVIGATION
# ══════════════════════════════════════════════════════════════════

st.sidebar.markdown("## 🛰️ Mission Control")
view = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Mission Overview",
        "📸 Astronomy Picture of the Day",
        "☄️ Near Earth Objects",
        "🚀 SpaceX Launch Tracker",
        "🇮🇳 Bharat & Global Space",
        "🤖 Zero-G AI Assistant",
    ],
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with NASA & SpaceX APIs • Free tier only")
st.sidebar.caption(f"Session: {datetime.now().strftime('%Y-%m-%d %H:%M')}")


# ══════════════════════════════════════════════════════════════════
#  HELPER: Error Boundary
# ══════════════════════════════════════════════════════════════════

def safe_api_call(func, *args, **kwargs):
    """Call `func` and return (data, None) on success or (None, error_str) on failure."""
    try:
        return func(*args, **kwargs), None
    except Exception as exc:
        return None, str(exc)


# ══════════════════════════════════════════════════════════════════
#  VIEW 0 — MISSION OVERVIEW (Analytics Dashboard)
# ══════════════════════════════════════════════════════════════════

if view == "🏠 Mission Overview":
    st.markdown("# 🛰️ Mission Overview")
    st.caption(f"Live telemetry — {datetime.now().strftime('%A, %B %d, %Y at %H:%M')}")

    # ── Fetch all data in parallel ──
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)

    with st.spinner("Establishing uplink to all data sources…"):
        neo_data, neo_err = safe_api_call(
            svc["nasa"].get_neo_feed,
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d"),
        )
        apod_data, apod_err = safe_api_call(svc["nasa"].get_apod)
        upcoming, up_err = safe_api_call(svc["spacex"].get_upcoming_launches)
        all_past, past_err = safe_api_call(svc["spacex"].get_all_past_launches)

    # ── Process NEO data ──
    neo_objects = []
    neo_by_date = {}
    if neo_data and not neo_err:
        for date_key, neos in neo_data.get("near_earth_objects", {}).items():
            safe_count = 0
            hazard_count = 0
            for neo in neos:
                approach = neo.get("close_approach_data", [{}])[0]
                miss_km = float(approach.get("miss_distance", {}).get("kilometers", 0))
                vel = float(approach.get("relative_velocity", {}).get("kilometers_per_hour", 0))
                diam = neo.get("estimated_diameter", {}).get("meters", {}).get("estimated_diameter_max", 0)
                is_hazard = neo.get("is_potentially_hazardous_asteroid", False)
                if is_hazard:
                    hazard_count += 1
                else:
                    safe_count += 1
                neo_objects.append({
                    "name": neo.get("name", "Unknown"),
                    "diameter_m": round(diam, 1),
                    "miss_distance_km": round(miss_km),
                    "hazardous": is_hazard,
                    "velocity_kmh": round(vel),
                    "date": date_key,
                })
            neo_by_date[date_key] = {"Safe": safe_count, "Hazardous": hazard_count}

    total_neo = len(neo_objects)
    hazardous_total = sum(1 for o in neo_objects if o["hazardous"])
    closest_obj = min(neo_objects, key=lambda o: o["miss_distance_km"]) if neo_objects else None

    # ── Process SpaceX data ──
    total_launches = len(all_past) if all_past else 0
    success_count = sum(1 for l in (all_past or []) if l.get("success") is True)
    fail_count = sum(1 for l in (all_past or []) if l.get("success") is False)
    success_pct = (success_count / total_launches * 100) if total_launches > 0 else 0

    next_launch_name = "N/A"
    next_launch_days = "—"
    if upcoming and not up_err and len(upcoming) > 0:
        nl = upcoming[0]
        next_launch_name = nl.get("name", "Unknown")
        try:
            nld = datetime.fromisoformat(nl["date_utc"].replace("Z", "+00:00"))
            next_launch_days = max((nld - datetime.now(nld.tzinfo)).days, 0)
        except Exception:
            next_launch_days = "TBD"

    # ══════════════════════════════════════════════════════
    #  ROW 1 — KPI CARDS
    # ══════════════════════════════════════════════════════

    kpi_cards = [
        {"icon": "☄️", "value": str(total_neo), "label": "Asteroids (7d)"},
        {"icon": "⚠️", "value": str(hazardous_total), "label": "Hazardous"},
        {"icon": "🎯", "value": f"{closest_obj['miss_distance_km']:,.0f} km" if closest_obj else "N/A", "label": "Closest Approach"},
        {"icon": "🚀", "value": str(next_launch_days), "label": f"Days to {next_launch_name[:16]}"},
        {"icon": "📊", "value": str(total_launches), "label": "Total SpaceX Flights"},
        {"icon": "✨", "value": apod_data.get("title", "—")[:18] if apod_data else "—", "label": "Today's APOD"},
    ]

    st.markdown(build_kpi_html(kpi_cards), unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    #  ROW 2 — NEO TIMELINE + LAUNCH SUCCESS DONUT
    # ══════════════════════════════════════════════════════

    st.markdown(build_section_title("📡 Live Analytics"), unsafe_allow_html=True)

    row2_left, row2_right = st.columns([2, 1])

    with row2_left:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### ☄️ Asteroid Approaches — 7-Day Timeline")

        if neo_by_date:
            timeline_df = pd.DataFrame([
                {"Date": k, "Safe": v["Safe"], "Hazardous": v["Hazardous"]}
                for k, v in sorted(neo_by_date.items())
            ])
            timeline_df = timeline_df.set_index("Date")
            st.bar_chart(timeline_df, color=["#667eea", "#ff6b6b"])
        else:
            st.markdown(signal_lost_html("NEO data unavailable"), unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with row2_right:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### 🚀 SpaceX Success Rate")

        if total_launches > 0:
            donut = build_donut_html(
                pct=success_pct,
                label="Success",
                items=[
                    {"color": "#667eea", "label": f"Success ({success_count})"},
                    {"color": "#ff6b6b", "label": f"Failed ({fail_count})"},
                    {"color": "rgba(255,255,255,0.15)", "label": f"Unknown ({total_launches - success_count - fail_count})"},
                ],
            )
            st.markdown(donut, unsafe_allow_html=True)
        else:
            st.markdown(signal_lost_html("SpaceX data unavailable"), unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    #  ROW 3 — ASTEROID SIZE DISTRIBUTION + UPCOMING LAUNCHES
    # ══════════════════════════════════════════════════════

    st.markdown(build_section_title("🔬 Deep Analysis"), unsafe_allow_html=True)

    row3_left, row3_right = st.columns([1, 1])

    with row3_left:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### 📏 Asteroid Size Distribution")

        if neo_objects:
            # Bucket asteroids by diameter ranges
            def size_bucket(d):
                if d < 50:
                    return "< 50m"
                elif d < 100:
                    return "50–100m"
                elif d < 200:
                    return "100–200m"
                elif d < 500:
                    return "200–500m"
                else:
                    return "500m+"

            buckets = Counter(size_bucket(o["diameter_m"]) for o in neo_objects)
            order = ["< 50m", "50–100m", "100–200m", "200–500m", "500m+"]
            size_df = pd.DataFrame([
                {"Size Range": b, "Count": buckets.get(b, 0)} for b in order
            ]).set_index("Size Range")
            st.bar_chart(size_df, color="#764ba2")
        else:
            st.info("No NEO data to display.")

        st.markdown('</div>', unsafe_allow_html=True)

    with row3_right:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### 🔜 Upcoming SpaceX Launches")

        if up_err:
            st.markdown(signal_lost_html("Launch manifest unavailable"), unsafe_allow_html=True)
        elif not upcoming:
            st.info("✅ No upcoming launches scheduled — check back soon.")
        else:
            launch_rows = []
            for l in upcoming[:6]:
                name = l.get("name", "Unknown")
                date_str = l.get("date_utc", "")[:10]
                try:
                    ld = datetime.fromisoformat(l["date_utc"].replace("Z", "+00:00"))
                    countdown = max((ld - datetime.now(ld.tzinfo)).days, 0)
                    countdown_str = f"T-{countdown}d"
                except Exception:
                    countdown_str = "TBD"
                launch_rows.append({
                    "Mission": name,
                    "Date": date_str,
                    "Countdown": countdown_str,
                    "Flight #": l.get("flight_number", "—"),
                })
            if launch_rows:
                st.dataframe(
                    pd.DataFrame(launch_rows),
                    width="stretch",
                    hide_index=True,
                )
            else:
                st.info("✅ No confirmed upcoming launches right now.")

        st.markdown('</div>', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    #  ROW 4 — NEO SCATTER + APOD CARD + LAUNCHES PER YEAR
    # ══════════════════════════════════════════════════════

    st.markdown(build_section_title("🌌 Explore"), unsafe_allow_html=True)

    row4_left, row4_mid, row4_right = st.columns([1, 1, 1])

    with row4_left:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### 💨 NEO Velocity vs Distance")

        if neo_objects:
            scatter_df = pd.DataFrame(neo_objects)
            st.scatter_chart(
                scatter_df,
                x="miss_distance_km",
                y="velocity_kmh",
                color="hazardous",
                size="diameter_m",
            )
        else:
            st.info("No NEO data.")

        st.markdown('</div>', unsafe_allow_html=True)

    with row4_mid:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### 📅 SpaceX Launches Per Year")

        if all_past and not past_err:
            years = []
            for l in all_past:
                try:
                    y = datetime.fromisoformat(l["date_utc"].replace("Z", "+00:00")).year
                    years.append(y)
                except Exception:
                    pass
            if years:
                year_counts = Counter(years)
                year_df = pd.DataFrame([
                    {"Year": str(y), "Launches": c}
                    for y, c in sorted(year_counts.items())
                ]).set_index("Year")
                st.area_chart(year_df, color="#667eea")
        else:
            st.info("No launch history.")

        st.markdown('</div>', unsafe_allow_html=True)

    with row4_right:
        st.markdown('<div class="dash-panel">', unsafe_allow_html=True)
        st.markdown("#### ✨ Today's APOD")

        if apod_data and not apod_err:
            media_type = apod_data.get("media_type", "image")
            if media_type == "image":
                url = apod_data.get("url", "")
                st.image(url, width="stretch")
            st.markdown(f"**{apod_data.get('title', '')}**")
            explanation = apod_data.get("explanation", "")
            # Truncate to ~200 chars for the card
            if len(explanation) > 200:
                explanation = explanation[:200] + "…"
            st.caption(explanation)
            st.caption(f"📅 {apod_data.get('date', '')}")
        else:
            st.markdown(signal_lost_html("APOD unavailable"), unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
#  VIEW 1 — ASTRONOMY PICTURE OF THE DAY
# ══════════════════════════════════════════════════════════════════

elif view == "📸 Astronomy Picture of the Day":
    st.markdown("# ✨ Astronomy Picture of the Day")


    # Date picker for historical browsing
    selected_date = st.date_input(
        "Pick a date",
        value=datetime.now().date(),
        max_value=datetime.now().date(),
        min_value=datetime(1995, 6, 16).date(),
    )

    with st.spinner("Fetching today's cosmic image…"):
        apod, err = safe_api_call(svc["nasa"].get_apod, selected_date.strftime("%Y-%m-%d"))

    if err:
        # Friendly fallback for 429 / rate-limit errors
        if "429" in str(err):
            today = selected_date.strftime("%Y-%m-%d")
            st.warning(
                f"🚫 **NASA API rate limit reached** (DEMO_KEY limit is 30 req/hr).\n\n"
                f"[Click here to view today's APOD directly on NASA's website →](https://apod.nasa.gov/apod/astropix.html)"
            )
            st.info("🔑 **Fix:** Get a free API key at [api.nasa.gov](https://api.nasa.gov) and add it to your `.env` file as `NASA_API_KEY=your_key`.")
        else:
            st.markdown(signal_lost_html(f"APOD uplink failed — {err}"), unsafe_allow_html=True)
    elif apod:
        col_img, col_info = st.columns([2, 1])

        with col_img:
            media_type = apod.get("media_type", "image")
            if media_type == "image":
                hd_url = apod.get("hdurl", apod.get("url", ""))
                st.image(hd_url, width="stretch")
            else:
                st.video(apod.get("url", ""))

            # AI Analysis
            if st.button("🔍 AI Analysis", type="primary", width="stretch"):
                if media_type == "image":
                    with st.spinner("Gemini is analyzing the cosmos…"):
                        analysis = svc["llm"].analyze_space_image(apod.get("url", ""))
                        st.info(analysis)
                else:
                    st.info("AI analysis is only available for images, not videos.")

        with col_info:
            st.markdown(f"### {apod.get('title', 'Untitled')}")
            st.markdown(apod.get("explanation", ""), unsafe_allow_html=False)
            st.markdown("---")
            st.caption(f"📅 **Date:** {apod.get('date', 'N/A')}")
            st.caption(f"©️ **Copyright:** {apod.get('copyright', 'Public Domain')}")
            if apod.get("hdurl"):
                st.link_button("🔗 Full Resolution", apod["hdurl"])




# ══════════════════════════════════════════════════════════════════
#  VIEW 3 — NEAR EARTH OBJECT THREAT DASHBOARD
# ══════════════════════════════════════════════════════════════════

elif view == "☄️ Near Earth Objects":
    st.markdown("# ☄️ Near Earth Object Tracker")

    # Date range — max 7 days (NASA API limit)
    date_cols = st.columns(2)
    with date_cols[0]:
        start = st.date_input("Start date", value=datetime.now().date() - timedelta(days=7))
    with date_cols[1]:
        end = st.date_input("End date", value=datetime.now().date())

    # clamp range to 7 days
    if (end - start).days > 7:
        st.warning("NASA NEO API limits requests to 7-day windows. Clamping range.")
        start = end - timedelta(days=7)

    with st.spinner("Scanning for asteroids…"):
        neo_data, err = safe_api_call(svc["nasa"].get_neo_feed, start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))

    if err:
        st.markdown(signal_lost_html(f"Asteroid scan failed — {err}"), unsafe_allow_html=True)
    elif neo_data:
        objects = []
        for date_key, neos in neo_data.get("near_earth_objects", {}).items():
            for neo in neos:
                approach = neo.get("close_approach_data", [{}])[0]
                miss_km = float(approach.get("miss_distance", {}).get("kilometers", 0))
                vel = float(approach.get("relative_velocity", {}).get("kilometers_per_hour", 0))
                diam = neo.get("estimated_diameter", {}).get("meters", {}).get("estimated_diameter_max", 0)
                objects.append({
                    "name": neo.get("name", "Unknown"),
                    "diameter_m": round(diam, 1),
                    "miss_distance_km": round(miss_km),
                    "hazardous": neo.get("is_potentially_hazardous_asteroid", False),
                    "velocity_kmh": round(vel),
                    "approach_date": approach.get("close_approach_date", "N/A"),
                })

        if not objects:
            st.info("No near-earth objects found in this date range.")
        else:
            # ── Metrics row ──
            total = len(objects)
            hazardous_count = sum(1 for o in objects if o["hazardous"])
            closest = min(objects, key=lambda o: o["miss_distance_km"])
            largest = max(objects, key=lambda o: o["diameter_m"])

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Total Objects", total)
            m2.metric("⚠️ Hazardous", hazardous_count)
            m3.metric("Closest Approach", f"{closest['miss_distance_km']:,.0f} km")
            m4.metric("Largest Object", f"{largest['diameter_m']:.0f} m")

            # ── Close-approach alerts ──
            close_objects = [o for o in objects if o["miss_distance_km"] < 1_000_000]
            if close_objects:
                st.markdown("### ⚠️ Close Approach Alerts")
                for obj in close_objects:
                    st.markdown(neo_alert_html(obj["name"], obj["miss_distance_km"]), unsafe_allow_html=True)

            # ── Visualisation + table ──
            df = pd.DataFrame(objects)

            viz_col, tbl_col = st.columns([2, 1])
            with viz_col:
                st.markdown("#### Miss Distance vs Diameter")
                st.scatter_chart(
                    df,
                    x="miss_distance_km",
                    y="diameter_m",
                    color="hazardous",
                    size="velocity_kmh",
                )
            with tbl_col:
                st.markdown("#### Object Catalogue")
                st.dataframe(
                    df[["name", "hazardous", "miss_distance_km", "diameter_m", "approach_date"]]
                    .sort_values("miss_distance_km"),
                    width="stretch",
                    hide_index=True,
                )


# ══════════════════════════════════════════════════════════════════
#  VIEW 4 — SPACEX LAUNCH INTELLIGENCE
# ══════════════════════════════════════════════════════════════════

elif view == "🚀 SpaceX Launch Tracker":
    st.markdown("# 🚀 SpaceX Launch Intelligence")

    tab_upcoming, tab_past, tab_rockets = st.tabs(["🔜 Upcoming", "📜 Past Launches", "🛸 Rockets"])

    # ── Upcoming ──
    with tab_upcoming:
        with st.spinner("Fetching launch manifest…"):
            launches, err = safe_api_call(svc["spacex"].get_upcoming_launches)

        if err:
            st.markdown(signal_lost_html(f"Launch manifest unavailable — {err}"), unsafe_allow_html=True)
        elif not launches:
            st.info("No upcoming launches scheduled.")
        else:
            for launch in launches[:8]:
                name = launch.get("name", "Unknown Mission")
                date_str = launch.get("date_utc", "")[:10]

                with st.expander(f"🚀 **{name}** — {date_str}", expanded=False):
                    lc1, lc2 = st.columns([3, 1])
                    with lc1:
                        with st.spinner("Generating summary…"):
                            summary = svc["llm"].summarize_mission(launch)
                        st.markdown(summary)
                        st.markdown(f"**Flight №:** {launch.get('flight_number', 'TBD')}")
                        webcast = (launch.get("links") or {}).get("webcast")
                        if webcast:
                            st.link_button("▶️ Watch Webcast", webcast)
                    with lc2:
                        try:
                            launch_dt = datetime.fromisoformat(launch["date_utc"].replace("Z", "+00:00"))
                            delta = launch_dt - datetime.now(launch_dt.tzinfo)
                            days = max(delta.days, 0)
                            st.metric("T-minus", f"{days} days")
                        except Exception:
                            st.metric("T-minus", "TBD")

    # ── Past Launches ──
    with tab_past:
        with st.spinner("Loading launch history…"):
            past, err = safe_api_call(svc["spacex"].get_past_launches)

        if err:
            st.markdown(signal_lost_html(f"History unavailable — {err}"), unsafe_allow_html=True)
        elif past:
            for launch in past[:10]:
                success = launch.get("success")
                icon = "✅" if success else ("❌" if success is False else "❓")
                name = launch.get("name", "Unknown")
                date_str = launch.get("date_utc", "")[:10]
                details = launch.get("details") or "No details available."

                with st.expander(f"{icon} **{name}** — {date_str}"):
                    st.markdown(details)
                    patch = (launch.get("links") or {}).get("patch", {}).get("small")
                    if patch:
                        st.image(patch, width=120)

    # ── Rockets ──
    with tab_rockets:
        with st.spinner("Loading rocket database…"):
            rockets, err = safe_api_call(svc["spacex"].get_rockets)

        if err:
            st.markdown(signal_lost_html(f"Rocket data unavailable — {err}"), unsafe_allow_html=True)
        elif rockets:
            for rocket in rockets:
                with st.expander(f"🛸 **{rocket.get('name', 'Unknown')}** — {'Active' if rocket.get('active') else 'Retired'}"):
                    rc1, rc2 = st.columns([2, 1])
                    with rc1:
                        st.markdown(rocket.get("description", ""))
                        st.markdown(f"**First flight:** {rocket.get('first_flight', 'N/A')}")
                        st.markdown(f"**Success rate:** {rocket.get('success_rate_pct', 'N/A')}%")
                        st.markdown(f"**Cost per launch:** ${rocket.get('cost_per_launch', 0):,.0f}")
                        wiki = rocket.get("wikipedia")
                        if wiki:
                            st.link_button("📖 Wikipedia", wiki)
                    with rc2:
                        st.metric("Height", f"{rocket.get('height', {}).get('meters', 'N/A')} m")
                        st.metric("Diameter", f"{rocket.get('diameter', {}).get('meters', 'N/A')} m")
                        st.metric("Mass", f"{rocket.get('mass', {}).get('kg', 0):,.0f} kg")
                        imgs = rocket.get("flickr_images", [])
                        if imgs:
                            st.image(imgs[0], width="stretch")


# ══════════════════════════════════════════════════════════════════
#  VIEW 5 — BHARAT & GLOBAL SPACE (ISRO + Global Tracker)
# ══════════════════════════════════════════════════════════════════

elif view == "🇮🇳 Bharat & Global Space":
    st.markdown('# <span class="isro-gradient">🛰️ Bharat & Global Space Control</span>', unsafe_allow_html=True)
    st.caption("International Space Mission Intelligence powered by The Space Devs")

    tab_isro, tab_global, tab_infographics = st.tabs(["🇮🇳 ISRO Missions", "🌐 Global Upcoming", "📊 Mission Infographics"])

    # ── ISRO Missions ──
    with tab_isro:
        with st.spinner("Establishing connection to ISRO telemetry…"):
            isro_data, err = safe_api_call(svc["spacedevs"].get_isro_launches, limit=10)

        if err:
            st.markdown(signal_lost_html(f"ISRO uplink failed — {err}"), unsafe_allow_html=True)
        elif isro_data:
            results = isro_data.get("results", [])
            if not results:
                st.info("No recent ISRO mission data found.")
            else:
                for mission in results:
                    m_name = mission.get("name", "Unknown Mission")
                    m_status = mission.get("status", {}).get("name", "Unknown")
                    m_date = mission.get("net", "")[:10]
                    m_img = mission.get("image")
                    
                    with st.expander(f"🚀 **{m_name}** — {m_status} ({m_date})", expanded=False):
                        st.markdown(build_mission_badge("ISRO"), unsafe_allow_html=True)
                        ic1, ic2 = st.columns([2, 1])
                        with ic1:
                            st.markdown(f"**Rocket:** {(mission.get('rocket') or {}).get('configuration', {}).get('full_name', 'N/A')}")
                            st.markdown(f"**Location:** {(mission.get('pad') or {}).get('name', 'N/A')}")
                            desc = (mission.get("mission") or {}).get("description", "No detailed description available.")
                            st.write(desc)
                            
                            if st.button("🤖 AI Analysis", key=f"isro_ai_{mission['id']}"):
                                with st.spinner("Analyzing mission parameters…"):
                                    analysis = svc["llm"].chat(f"Analyze this ISRO mission: {m_name}. Details: {desc}")
                                    st.info(analysis)
                                    
                        with ic2:
                            if m_img:
                                st.image(m_img, width="stretch", caption=m_name)
                            else:
                                st.info("No mission image available.")

    # ── Global Upcoming ──
    with tab_global:
        with st.spinner("Scanning global launch manifests…"):
            global_data, err = safe_api_call(svc["spacedevs"].get_global_upcoming, limit=8)

        if err:
            st.markdown(signal_lost_html(f"Global manifest unavailable — {err}"), unsafe_allow_html=True)
        elif global_data:
            launches = global_data.get("results", [])
            for launch in launches:
                provider = launch.get("launch_service_provider", {}).get("name", "Unknown")
                l_name = launch.get("name", "Unknown")
                l_date = launch.get("net", "")
                
                st.markdown(f"#### {l_name}")
                st.markdown(build_mission_badge(provider), unsafe_allow_html=True)
                st.caption(f"📅 **NET:** {l_date}")
                
                gc1, gc2 = st.columns([3, 1])
                with gc1:
                    st.write(launch.get("mission", {}).get("description", "No description."))
                with gc2:
                    try:
                        net_dt = datetime.fromisoformat(l_date.replace("Z", "+00:00"))
                        delta = net_dt - datetime.now(net_dt.tzinfo)
                        days = max(delta.days, 0)
                        st.metric("T-minus", f"{days} days")
                    except:
                        st.metric("T-minus", "TBD")
                st.markdown("---")

    # ── Mission Infographics ──
    with tab_infographics:
        st.markdown("#### 🔭 Live Mission Visuals")
        with st.spinner("Fetching latest space infographics…"):
            # We use the general launches to find infographics
            viz_data, _ = safe_api_call(svc["spacedevs"].get_launches, limit=15)
            
        if viz_data:
            results = viz_data.get("results", [])
            cols = st.columns(2)
            found_any = False
            for idx, item in enumerate(results):
                info_url = item.get("infographic")
                if info_url:
                    found_any = True
                    with cols[idx % 2]:
                        st.image(info_url, width="stretch", caption=item.get("name"))
            if not found_any:
                st.info("No live infographics available at this moment. These are typically released 24-48 hours before a major launch.")


# ══════════════════════════════════════════════════════════════════
#  VIEW 6 — ZERO-G AI ASSISTANT (Chat Interface)
# ══════════════════════════════════════════════════════════════════

elif view == "🤖 Zero-G AI Assistant":
    st.markdown("# 🤖 Zero-G AI Assistant")
    st.markdown("Ask me anything about space, or paste an image URL for multimodal analysis.")

    if not svc["llm"].available:
        st.warning("🔌 AI features are in **Offline Mode**. Add `GOOGLE_API_KEY` to `.env` to enable.")

    # ── Session state ──
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "🛸 Hello, astronaut! Ask me about galaxies, missions, black holes — or paste a space image URL and I'll describe it."}
        ]

    # ── Render history ──
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # ── User input ──
    if prompt := st.chat_input("Type a question or paste an image URL…"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking in zero gravity…"):
                # Detect if input is an image URL
                is_image = prompt.strip().startswith("http") and any(
                    ext in prompt.lower() for ext in [".jpg", ".png", ".jpeg", ".gif", ".webp"]
                )

                if is_image:
                    response = svc["llm"].analyze_space_image(prompt.strip())
                else:
                    response = svc["llm"].chat(prompt)

            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

    # ── Clear chat ──
    if st.session_state.messages and len(st.session_state.messages) > 1:
        if st.button("🗑️ Clear conversation"):
            st.session_state.messages = [st.session_state.messages[0]]
            st.rerun()
