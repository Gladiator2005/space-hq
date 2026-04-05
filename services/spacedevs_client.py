"""The Space Devs (Launch Library 2) API client."""
import requests
import streamlit as st
from typing import Optional, Dict, List


@st.cache_data(ttl=3600, show_spinner=False)
def _fetch_launches(agency_id: Optional[int] = None, limit: int = 10, offset: int = 0) -> Dict:
    """Fetch recent or upcoming launches from Space Devs."""
    url = "https://ll.thespacedevs.com/2.2.0/launch/"
    params = {
        "limit": limit,
        "offset": offset,
        "mode": "detailed",
        "ordering": "-net", # Newest first
    }
    if agency_id:
        params["lsp__id"] = agency_id
        
    resp = requests.get(url, params=params, timeout=20)
    resp.raise_for_status()
    return resp.json()


class SpaceDevsService:
    """Global Launch Intelligence Service."""

    def __init__(self):
        self.base_url = "https://ll.thespacedevs.com/2.2.0"

    def get_launches(self, agency_id: Optional[int] = None, limit: int = 10, offset: int = 0) -> Dict:
        """Fetch general launches."""
        return _fetch_launches(agency_id, limit, offset)

    def get_isro_launches(self, limit: int = 5) -> Dict:
        """Helper to get ISRO-specific launches (Agency ID: 31)."""
        return _fetch_launches(agency_id=31, limit=limit)

    def get_global_upcoming(self, limit: int = 5) -> Dict:
        """Fetch upcoming global launches."""
        url = f"{self.base_url}/launch/upcoming/"
        params = {"limit": limit, "mode": "detailed"}
        resp = requests.get(url, params=params, timeout=20)
        resp.raise_for_status()
        return resp.json()
