"""Unit tests for prompt building and offline templates.

Run with: python -m unittest discover -s tests
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from prompts import CONTENT_TYPES, build_prompt, template_fallback  # noqa: E402


class TestBuildPrompt(unittest.TestCase):
    def test_prompt_includes_topic_platform_and_tone(self):
        prompt = build_prompt(
            "budget travel", "YouTube", "Video titles", "Friendly"
        )
        self.assertIn("budget travel", prompt)
        self.assertIn("YouTube", prompt)
        self.assertIn("Friendly", prompt)

    def test_unknown_content_type_still_builds_a_prompt(self):
        prompt = build_prompt("cooking", "TikTok", "Something else", "Funny")
        self.assertIn("cooking", prompt)


class TestTemplateFallback(unittest.TestCase):
    def test_every_content_type_returns_text_with_topic(self):
        for content_type in CONTENT_TYPES:
            with self.subTest(content_type=content_type):
                result = template_fallback(
                    "budget travel", "Instagram", content_type
                )
                self.assertTrue(result.strip())
                # Hashtags join words together, e.g. #BudgetTravel.
                self.assertIn(
                    "budget",
                    result.lower().replace(" ", ""),
                )

    def test_empty_topic_does_not_crash(self):
        result = template_fallback("", "YouTube", "Hashtags")
        self.assertTrue(result.strip())


if __name__ == "__main__":
    unittest.main()
