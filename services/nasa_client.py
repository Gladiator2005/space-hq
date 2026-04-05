"""NASA API client with proper caching and error handling."""
import os
import requests
import streamlit as st
from typing import Optional, Dict, List


# ──────────────────────────────────────────────────────────
#  Standalone cached functions (Streamlit can't hash `self`)
# ──────────────────────────────────────────────────────────

@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_apod(api_key: str, date: Optional[str] = None) -> Dict:
    """Fetch Astronomy Picture of the Day."""
    params = {"api_key": api_key}
    if date:
        params["date"] = date
    resp = requests.get("https://api.nasa.gov/planetary/apod", params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()


@st.cache_data(ttl=1800, show_spinner=False)
def _fetch_mars_photos(api_key: str, rover: str, sol: int, camera: Optional[str] = None) -> List[Dict]:
    """Fetch Mars Rover photos for a given Sol."""
    url = f"https://api.nasa.gov/mars-photos/api/v1/rovers/{rover}/photos"
    params = {"sol": sol, "api_key": api_key}
    if camera:
        params["camera"] = camera
    resp = requests.get(url, params=params, timeout=20)
    resp.raise_for_status()
    return resp.json().get("photos", [])


@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_neo_feed(api_key: str, start_date: str, end_date: str) -> Dict:
    """Fetch Near Earth Objects for a date range."""
    params = {"start_date": start_date, "end_date": end_date, "api_key": api_key}
    resp = requests.get("https://api.nasa.gov/neo/rest/v1/feed", params=params, timeout=20)
    resp.raise_for_status()
    return resp.json()


class NASAService:
    """Thin wrapper that delegates to cached standalone functions."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("NASA_API_KEY", "DEMO_KEY")

    def get_apod(self, date: Optional[str] = None) -> Dict:
        return _fetch_apod(self.api_key, date)

    def get_mars_photos(self, rover: str = "curiosity", sol: int = 1000, camera: Optional[str] = None) -> List[Dict]:
        return _fetch_mars_photos(self.api_key, rover, sol, camera)

    def get_neo_feed(self, start_date: str, end_date: str) -> Dict:
        return _fetch_neo_feed(self.api_key, start_date, end_date)
