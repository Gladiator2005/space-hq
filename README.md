# 🚀 Multimodal Space Dashboard

A **portfolio-grade** Streamlit dashboard with an "anti-gravity" glassmorphic UI, integrating NASA and SpaceX APIs with optional Google Gemini AI for multimodal analysis.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

| View | Description | Multimodal AI |
|------|-------------|---------------|
| **📸 APOD** | Astronomy Picture of the Day with date picker | Image → text analysis via Gemini |
| **🔴 Mars Rover** | Browse Curiosity/Perseverance photos by Sol & camera | Per-image caption generation |
| **☄️ NEO Tracker** | Asteroid threat dashboard with scatter plots | — |
| **🚀 SpaceX** | Upcoming/past launches + rocket database | Mission summarization |
| **🤖 Zero-G Chat** | AI assistant for space Q&A + image URL analysis | Text & image multimodal |

## 🎨 Anti-Gravity UI

- Deep-space parallax background with animated starfield
- Glassmorphism cards with `backdrop-filter: blur(16px)`
- Bouncy hover levitation via `cubic-bezier(0.34, 1.56, 0.64, 1)`
- Floating sidebar navigation with staggered entrance animations
- Gradient metric values, glowing typography, custom scrollbars
- "Signal Lost" glitch animation for API failures
- Pulsing NEO alerts for close-approach asteroids
- Mobile responsive (parallax disabled, cards stack vertically)

## 🛠️ Setup

### 1. Clone & install

```bash
cd NASA_Dashboard
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure API keys

Create a `.env` file in the project root:

```env
NASA_API_KEY=DEMO_KEY          # Get a free key at https://api.nasa.gov
GOOGLE_API_KEY=your_gemini_key # Optional — enables AI features
```

> **Note:** The app works without a Gemini key — AI features will show "Offline Mode" banners.

### 3. Run

```bash
streamlit run app.py
```

## 📁 Project Structure

```
NASA_Dashboard/
├── app.py                     # Main entry point & view router
├── services/
│   ├── __init__.py
│   ├── nasa_client.py         # APOD, Mars Rover, NEO endpoints
│   ├── spacex_client.py       # Launches, rockets endpoints
│   └── llm_service.py         # Gemini integration with fallback
├── utils/
│   ├── __init__.py
│   ├── helpers.py             # Rate-limiting decorator
│   └── physics_css.py         # Anti-gravity CSS injection
├── .env                       # API keys (gitignored)
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Deploy to Streamlit Cloud

1. Push to GitHub (`.env` is gitignored)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo and set secrets in the dashboard:
   - `NASA_API_KEY`
   - `GOOGLE_API_KEY` (optional)

## 📄 License

MIT — free for personal & commercial use.
