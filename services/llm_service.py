"""LLM service wrapping Google Gemini with graceful fallback."""
import os
from io import BytesIO
from typing import Optional

import requests
from PIL import Image


class LLMService:
    """Multimodal AI service using Google Gemini (free tier).
    
    Falls back to descriptive text if no API key is configured.
    """

    def __init__(self):
        self.available = False
        self.model = None
        api_key = os.getenv("GOOGLE_API_KEY", "").strip()

        if not api_key or api_key == "your_gemini_key":
            return

        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel("gemini-2.0-flash")
            self.available = True
        except Exception as exc:
            print(f"[LLMService] Gemini init failed: {exc}")

    # ── Multimodal: Image → Text ──────────────────────────

    def analyze_space_image(self, image_url: str) -> str:
        """Download an image and ask Gemini to describe it."""
        if not self.available:
            return self._fallback()
        try:
            img_resp = requests.get(image_url, timeout=15)
            img_resp.raise_for_status()
            img = Image.open(BytesIO(img_resp.content))

            prompt = (
                "You are an expert astrophysicist. Analyze this space image in ≤100 words. "
                "Cover: 1) What is shown  2) Scientific significance  3) Notable features."
            )
            result = self.model.generate_content([prompt, img])
            return result.text.strip()
        except Exception as exc:
            return f"⚠️ Image analysis error: {exc}"

    # ── Text → Text ───────────────────────────────────────

    def summarize_mission(self, mission_data: dict) -> str:
        """Compress SpaceX mission data into a 2-sentence summary."""
        details = mission_data.get("details") or "No details provided."
        if not self.available:
            return details
        try:
            prompt = (
                f"Summarize this SpaceX mission in exactly 2 sentences:\n"
                f"Name: {mission_data.get('name')}\n"
                f"Date: {mission_data.get('date_utc')}\n"
                f"Details: {details}"
            )
            result = self.model.generate_content(prompt)
            return result.text.strip()
        except Exception as exc:
            return f"⚠️ Summary error: {exc}"

    def chat(self, user_message: str) -> str:
        """General-purpose space Q&A."""
        if not self.available:
            return self._fallback()
        try:
            result = self.model.generate_content(
                f"You are a friendly space expert. Answer concisely (≤150 words):\n\n{user_message}"
            )
            return result.text.strip()
        except Exception as exc:
            return f"⚠️ Chat error: {exc}"

    # ── Helpers ────────────────────────────────────────────

    def _fallback(self) -> str:
        return (
            "🔭 **Offline Mode** — AI features require a Gemini API key.\n\n"
            "Add `GOOGLE_API_KEY=your_key` to the `.env` file to enable "
            "image analysis, mission summaries, and the AI chat."
        )
