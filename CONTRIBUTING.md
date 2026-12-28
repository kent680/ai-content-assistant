# Contributing to AI Content Assistant

Thanks for your interest in contributing! This is a beginner-friendly
project, and first-time contributors are very welcome.

## Getting started

1. Fork this repository and clone your fork.
2. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   streamlit run app.py
   ```

   You do not need an AI API key to work on the UI — without one, the app
   shows clearly-labelled offline templates. If you do use a key, keep it
   in `.streamlit/secrets.toml` or `.env`. **Never commit a real API key.**

## Making changes

1. Create a branch: `git checkout -b feature/short-description`
2. Make your change. Keep it small and focused.
3. Run the tests: `python -m unittest discover -s tests`
4. Commit with a clear message, e.g. `Add Tagalog caption templates`.
5. Push your branch and open a pull request describing what you changed
   and why.

## Guidelines

- Keep the code beginner-readable: clear names, short functions, comments
  where the "why" is not obvious.
- Never hardcode API keys, tokens, or passwords.
- If a feature needs an AI API, handle the "no key configured" case
  honestly — do not fake AI output.
- Update `CHANGELOG.md` under **Unreleased** for user-visible changes.

## Reporting bugs and ideas

Open a GitHub issue with:

- what you expected to happen,
- what actually happened,
- steps to reproduce (for bugs), and
- your Python and Streamlit versions (`python --version`,
  `streamlit version`).

Please do not include API keys or other secrets in issues or pull requests.
