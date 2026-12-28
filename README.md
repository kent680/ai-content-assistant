# 🎬 AI Content Assistant

An open-source AI-powered content creation assistant for YouTube, TikTok,
and Instagram creators.

AI Content Assistant is a beginner-friendly [Streamlit](https://streamlit.io)
app that helps creators draft the text around their videos and posts —
titles, descriptions, captions, hashtags, and fresh content ideas — using
any OpenAI-compatible AI API.

> **Honest by design:** if no AI API key is configured, the app clearly
> says so and shows simple offline templates instead of pretending AI
> generation is working.

## ✨ Features

- 📺 **YouTube video titles** — 10 honest, scroll-stopping options
- 📝 **Video descriptions** — hook, summary, call to action, link placeholders
- 💬 **Social media captions** — short, medium, and story-style options
- #️⃣ **Hashtags** — grouped by broad reach, niche, and community
- 💡 **Content ideas** — title, hook, and format for each idea
- 🎯 Platform selector (YouTube / TikTok / Instagram) and tone selector
- 🔐 Secure configuration via environment variables or Streamlit secrets —
  API keys are never hardcoded
- 🧩 Works with any OpenAI-compatible chat-completions API
- 🛟 Friendly error handling for missing keys, rate limits, and timeouts

## 📸 Screenshots

<!-- TODO: add real screenshots here, e.g. docs/screenshots/home.png -->

| Home | Generated titles |
| --- | --- |
| _Screenshot placeholder_ | _Screenshot placeholder_ |

## 🚀 Quick start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ai-content-assistant.git
cd ai-content-assistant
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your AI API key

You need an API key from an OpenAI-compatible provider. **Never** paste a
real key into code or commit it to GitHub.

Option A — Streamlit secrets (recommended for Streamlit):

Create `.streamlit/secrets.toml`:

```toml
AI_API_KEY = "your-api-key"
AI_API_BASE_URL = "https://api.openai.com/v1"
AI_MODEL = "gpt-4o-mini"
```

This file is listed in `.gitignore`, so it will not be committed.

Option B — environment variables / `.env`:

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

```dotenv
AI_API_KEY=your-api-key
AI_API_BASE_URL=https://api.openai.com/v1
AI_MODEL=gpt-4o-mini
```

`AI_API_BASE_URL` and `AI_MODEL` are optional. Point them at any
OpenAI-compatible provider (for example a local model server) if you prefer.

### 5. Run the app

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (usually
<http://localhost:8501>), enter a topic, pick a platform and content type,
and click **Generate**.

> No API key yet? The app still runs and shows clearly-labelled offline
> templates so you can explore the interface.

## 🗂️ Project structure

```text
ai-content-assistant/
├── app.py              # Streamlit user interface
├── ai_client.py        # Secure AI API client (config + error handling)
├── prompts.py          # Prompt builders + offline template fallbacks
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment configuration (no real keys)
├── .streamlit/
│   └── config.toml     # Streamlit theme settings
├── docs/
│   └── screenshots/    # Screenshots for this README
├── tests/
│   └── test_prompts.py # Unit tests for prompts/templates
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE             # MIT
```

## 🧪 Running tests

```bash
python -m unittest discover -s tests
```

## 🛣️ Roadmap

- [ ] Save generated ideas to a file or database
- [ ] Multi-language output (including Tagalog/Taglish)
- [ ] Thumbnail text suggestions
- [ ] One-click copy buttons per result
- [ ] Deploy a public demo (e.g. Streamlit Community Cloud)

## 🤝 Contributing

Contributions are welcome — especially from first-time open-source
contributors. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## 📄 License

Released under the [MIT License](LICENSE).
