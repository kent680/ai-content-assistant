# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Initial public release of AI Content Assistant.
- Streamlit interface with topic input, platform selector
  (YouTube / TikTok / Instagram), content type selector, and tone selector.
- Generation interfaces for video titles, video descriptions, social media
  captions, hashtags, and content ideas.
- Secure AI API integration architecture for any OpenAI-compatible
  provider, configured through environment variables or Streamlit secrets.
- Honest setup message plus clearly-labelled offline templates when no
  AI API key is configured.
- Friendly error handling for missing keys, rejected keys, rate limits,
  timeouts, and unexpected provider responses.
- Project documentation: README, CONTRIBUTING guide, and MIT license.
