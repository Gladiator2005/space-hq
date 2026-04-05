"""SpaceX API v4 client with proper caching and error handling."""
import requests
import streamlit as st
from datetime import datetime, timezone
from typing import List, Dict


@st.cache_data(ttl=1800, show_spinner=False)
def _fetch_upcoming_launches() -> List[Dict]:
    resp = requests.get("https://api.spacexdata.com/v4/launches/upcoming", timeout=15)
    resp.raise_for_status()
    now = datetime.now(timezone.utc)
    launches = []
    for l in resp.json():
        try:
            dt = datetime.fromisoformat(l["date_utc"].replace("Z", "+00:00"))
            if dt > now:
                launches.append(l)
        except Exception:
            pass
    return sorted(launches, key=lambda x: x.get("date_unix", 0))


@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_past_launches() -> List[Dict]:
    resp = requests.get("https://api.spacexdata.com/v4/launches/past", timeout=15)
    resp.raise_for_status()
    data = resp.json()
    # Return latest 20 for the detail view
    return sorted(data, key=lambda x: x.get("date_unix", 0), reverse=True)[:20]


@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_all_past_launches() -> List[Dict]:
    """Full history for dashboard analytics (success rate, yearly counts)."""
    resp = requests.get("https://api.spacexdata.com/v4/launches/past", timeout=15)
    resp.raise_for_status()
    return resp.json()


@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_rockets() -> List[Dict]:
    resp = requests.get("https://api.spacexdata.com/v4/rockets", timeout=15)
    resp.raise_for_status()
    return resp.json()


class SpaceXService:
    """Thin wrapper delegating to cached standalone functions."""

    def get_upcoming_launches(self) -> List[Dict]:
        return _fetch_upcoming_launches()

    def get_past_launches(self) -> List[Dict]:
        return _fetch_past_launches()

    def get_all_past_launches(self) -> List[Dict]:
        return _fetch_all_past_launches()

    def get_rockets(self) -> List[Dict]:
        return _fetch_rockets()
