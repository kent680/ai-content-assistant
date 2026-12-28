"""AI Content Assistant — a beginner-friendly Streamlit app for creators.

Generate YouTube titles and descriptions, social media captions, hashtags,
and content ideas for YouTube, TikTok, and Instagram.

AI generation uses any OpenAI-compatible API. Configure it with environment
variables or Streamlit secrets (see README.md). Without an API key the app
says so honestly and offers clearly-labelled offline templates instead of
pretending AI generation is working.

Run locally:
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from ai_client import AIClientError, generate_text, load_config
from prompts import CONTENT_TYPES, PLATFORMS, SYSTEM_PROMPT, TONES
from prompts import build_prompt, template_fallback

st.set_page_config(
    page_title="AI Content Assistant",
    page_icon="🎬",
    layout="centered",
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.title("🎬 AI Content Assistant")
st.write(
    "Generate video titles, descriptions, captions, hashtags, and content "
    "ideas for **YouTube**, **TikTok**, and **Instagram**."
)

config = load_config()

# ---------------------------------------------------------------------------
# Sidebar: status + setup help (never shows the key itself)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Setup")
    if config.is_configured:
        st.success("AI API configured ✅")
        st.caption(f"Model: `{config.model}`")
        st.caption(f"Endpoint: `{config.base_url}`")
    else:
        st.warning("AI API not configured yet")
        st.markdown(
            "AI generation is **off** until you add an API key. "
            "Create `.streamlit/secrets.toml` (or set environment "
            "variables) with:\n\n"
            "```toml\n"
            'AI_API_KEY = "your-api-key"\n'
            'AI_MODEL = "gpt-4o-mini"\n'
            "```\n\n"
            "Never commit your real key to GitHub. "
            "See the README for full instructions."
        )
    st.divider()
    st.caption(
        "Open-source project. Contributions welcome — see CONTRIBUTING.md."
    )

# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------
topic = st.text_input(
    "Content topic",
    placeholder="e.g. budget travel in the Philippines",
    help="What is your video or post about?",
)

col_platform, col_type, col_tone = st.columns(3)
with col_platform:
    platform = st.selectbox("Platform", PLATFORMS)
with col_type:
    content_type = st.selectbox("Content type", CONTENT_TYPES)
with col_tone:
    tone = st.selectbox("Tone", TONES)

generate_clicked = st.button("✨ Generate", type="primary", use_container_width=True)

# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------
if generate_clicked:
    if not topic.strip():
        st.error("Please enter a content topic first.")
    elif not config.is_configured:
        # Honest setup message + clearly-labelled offline templates.
        st.info(
            "ℹ️ No AI API key is configured, so AI generation is not "
            "running. Below are simple **offline templates** (not "
            "AI-generated) so you can still try the interface. Add "
            "`AI_API_KEY` to enable real AI generation — see the sidebar "
            "and README."
        )
        st.subheader(f"{content_type} — offline templates")
        st.code(
            template_fallback(topic, platform, content_type),
            language=None,
        )
    else:
        prompt = build_prompt(topic, platform, content_type, tone)
        with st.spinner(f"Generating {content_type.lower()} for {platform}…"):
            try:
                result = generate_text(config, SYSTEM_PROMPT, prompt)
            except AIClientError as exc:
                st.error(str(exc))
            except Exception:  # Last-resort guard: never crash the UI.
                st.error(
                    "Something unexpected went wrong. Please try again, "
                    "and check your API configuration in the README."
                )
            else:
                st.subheader(f"{content_type} for {platform}")
                st.markdown(result)
                st.caption("Tip: copy what you like and make it your own "
                           "before posting.")

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.divider()
st.caption(
    "Built with Python + Streamlit. AI output can be wrong — always review "
    "before posting."
)
