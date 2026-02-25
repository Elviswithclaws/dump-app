# 💩 DUMP — The #2 App

**Serious health. Seriously funny.**

DUMP is an AI-powered digestive health app that analyzes your poop and tells you what to eat for the next 12-24 hours. It uses Claude's vision capabilities to provide real medical insights wrapped in humor and puns.

Take a photo. Get analyzed. Stay regular.

---

## Features

- **AI Poop Analysis** — Real-time stool analysis using Claude Vision (Bristol Stool Scale, color, consistency)
- **Health Recommendations** — Personalized food and lifestyle suggestions for the next 12-24 hours
- **The Poop Blog** — Your complete dump diary with health scores and trends
- **Dump Streak** — Track your daily logging streak (consistency is key!)
- **Daily Tips** — Digestive health tips that are actually useful
- **Share Results** — Because sometimes you need to brag about a perfect Bristol Type 4

---

## Quick Start

### 1. Clone & Run

```bash
git clone https://github.com/Elviswithclaws/dump-app.git
cd dump-app
python server.py
```

### 2. Open in Browser

Navigate to **http://localhost:5001** on your phone or computer.

### 3. Add Your API Key

You have two options:

**Option A: Environment variable (recommended)**
```bash
export ANTHROPIC_API_KEY=sk-ant-your-key-here
python server.py
```

**Option B: In the app**
Open Settings (gear icon) and paste your API key.

**Option C: Command line**
```bash
python server.py --api-key=sk-ant-your-key-here
```

### 4. Start Dumping!

Point your camera at your masterpiece and let the AI do the rest.

---

## How It Works

1. **Snap** — Take a photo of your poop (we've seen worse, trust us)
2. **Analyze** — Claude Vision examines your stool using the Bristol Stool Scale
3. **Learn** — Get a health score, dietary recommendations, and hydration tips
4. **Track** — Build your poop blog and watch your digestive health improve
5. **Laugh** — Because every analysis comes with a poop pun

---

## Tech Stack

- **Frontend**: Vanilla HTML/CSS/JS with a mobile-first design
- **Backend**: Python HTTP server (zero dependencies!)
- **AI**: Claude Opus 4.6 with Vision (via Anthropic API)
- **Storage**: Browser localStorage (your data stays on YOUR device)

---

## Privacy

- Images are sent directly to the Anthropic API for analysis and are **never stored** on any server
- All dump history is stored locally in your browser
- Your API key is stored locally and never shared
- No analytics, no tracking, no crap (well, actually lots of crap)

---

## Medical Disclaimer

DUMP provides general wellness information based on AI analysis. It is **not** a substitute for professional medical advice, diagnosis, or treatment. If you notice blood, persistent changes in bowel habits, or other concerning symptoms, please consult a healthcare professional.

That said, tracking your poops is genuinely one of the best things you can do for your digestive health. Doctors agree!

---

## API Key

Get your Anthropic API key at [console.anthropic.com](https://console.anthropic.com). DUMP works best with Claude Opus 4.6 which has advanced vision capabilities.

Without an API key, DUMP runs in demo mode with sample analysis results.

---

## Development

The entire app is two files:

```
dump-app/
├── server.py          # Python backend (API proxy + static server)
├── public/
│   └── index.html     # Complete frontend app
├── .gitignore
└── README.md
```

No build step. No dependencies. No BS. Just run `python server.py` and go.

---

## Contributing

Found a bug? Got a pun? Open an issue or PR. We're always looking for ways to make DUMP better.

---

## License

MIT License — Do whatever you want with it. Just stay regular.

---

*Built with 💩 and Claude by the DUMP team.*
*Remember: every great journey begins with a single flush.*
