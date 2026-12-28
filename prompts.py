"""Prompt builders and clearly-labelled offline templates.

When no AI API key is configured the app can still show simple template
starting points. Those templates are NOT AI-generated, and the UI labels
them that way so nobody is misled.
"""

from __future__ import annotations

PLATFORMS = ["YouTube", "TikTok", "Instagram"]

CONTENT_TYPES = [
    "Video titles",
    "Video description",
    "Social media caption",
    "Hashtags",
    "Content ideas",
]

TONES = ["Friendly", "Energetic", "Professional", "Funny", "Educational"]

SYSTEM_PROMPT = (
    "You are a helpful content-strategy assistant for YouTube, TikTok, and "
    "Instagram creators. Give practical, ready-to-post output. Avoid "
    "clickbait that misleads viewers, and never invent statistics."
)

_INSTRUCTIONS = {
    "Video titles": (
        "Write 10 scroll-stopping but honest video title options. "
        "Keep each title under 60 characters where possible. "
        "Return them as a numbered list only."
    ),
    "Video description": (
        "Write one ready-to-post video description: a strong first two "
        "lines (the hook), a short summary, a call to action, and a "
        "placeholder line for links/timestamps the creator can fill in."
    ),
    "Social media caption": (
        "Write 3 caption options in different lengths (short, medium, "
        "story-style). End each with a question that invites comments."
    ),
    "Hashtags": (
        "Suggest 15 hashtags grouped as: broad reach, niche/topic, and "
        "community. Use lowercase, no spaces inside a hashtag."
    ),
    "Content ideas": (
        "Brainstorm 10 content ideas. For each: a working title, the hook "
        "in one sentence, and the format (e.g. tutorial, story, list, "
        "challenge, before/after)."
    ),
}


def build_prompt(topic: str, platform: str, content_type: str, tone: str) -> str:
    """Build the user prompt sent to the AI provider."""
    instruction = _INSTRUCTIONS.get(content_type, _INSTRUCTIONS["Content ideas"])
    return (
        f"Platform: {platform}\n"
        f"Topic: {topic.strip()}\n"
        f"Tone: {tone}\n\n"
        f"{instruction}"
    )


def template_fallback(topic: str, platform: str, content_type: str) -> str:
    """Return simple offline templates. This is not AI generation."""
    topic = topic.strip() or "your topic"
    title_topic = topic[0].upper() + topic[1:] if topic else topic
    tag = "".join(word.capitalize() for word in topic.split() if word.isalnum())

    templates = {
        "Video titles": "\n".join(
            [
                f"1. {title_topic}: What Nobody Tells You",
                f"2. I Tried {title_topic} for 7 Days",
                f"3. 5 Mistakes Beginners Make With {title_topic}",
                f"4. {title_topic} Explained in 60 Seconds",
                f"5. Stop Doing This With {title_topic}",
            ]
        ),
        "Video description": (
            f"Everything you need to know about {topic} — in one video.\n\n"
            f"In this video we break down {topic} step by step, share what "
            "worked, what did not, and what we would do differently.\n\n"
            "Tell us in the comments: what should we try next?\n\n"
            "Links / timestamps:\n00:00 Intro\n[Add your links here]"
        ),
        "Social media caption": "\n\n".join(
            [
                f"{title_topic} changed how I create. Here is why. 👇",
                f"Day 1 of learning {topic}. Mistakes were made. Lessons "
                "were learned. Full story in the video — what would you do?",
                f"Nobody talks about this side of {topic}... until now. "
                "Agree or disagree?",
            ]
        ),
        "Hashtags": (
            f"Broad: #{platform.lower()} #creator #contentcreator "
            "#viral #fyp\n"
            f"Niche: #{tag} #{tag}Tips #{tag}ForBeginners\n"
            "Community: #creatorsupport #smallcreator #learnontiktok"
        ),
        "Content ideas": "\n".join(
            [
                f"1. Beginner guide — {title_topic} from zero (tutorial)",
                f"2. Myth vs fact about {topic} (list)",
                f"3. My biggest {topic} mistake (story)",
                f"4. 7-day {topic} challenge (challenge)",
                f"5. Before/after: my {topic} progress (before/after)",
            ]
        ),
    }
    return templates.get(content_type, templates["Content ideas"])
