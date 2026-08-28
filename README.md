# Arogya Mitra — Rural Health Assistant

A RAG-based, non-diagnostic health information chatbot built for
low-connectivity, rural-healthcare contexts. It combines:

- **`knowledge_base.py`** — a curated, non-diagnostic dataset of 20 common
  health topics (fever, diarrhea, pregnancy care, malaria, dengue, TB,
  heat stroke, bites/stings, mental wellbeing, etc.), each with general
  guidance and topic-specific urgency flags.
- **`engine.py`** — the RAG core: TF-IDF retrieval over the knowledge base,
  independent deterministic red-flag/urgency keyword detection, and
  optional real-time answer generation via Gemini, tightly system-prompted
  to stay grounded in the KB and never diagnose. If no API key is set, or
  the call fails for any reason, it silently falls back to the templated
  KB answer — the app never breaks and never goes off-script.
- **`locator.py`** — a nearby healthcare facility locator (static demo
  dataset; swap `search_facilities()` for a live Google Places/OSM
  Overpass call in production).
- **`app.py`** — the Streamlit website: chat interface, urgency banners,
  emergency numbers, facility search, and an optional field to paste a
  Gemini API key at runtime.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app works fully offline out of the box (templated KB answers). To
enable real-time, LLM-grounded answers:

- Paste a Gemini API key into the sidebar at runtime, **or**
- Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and
  fill in `GEMINI_API_KEY`, **or**
- Set the `GEMINI_API_KEY` environment variable before launching.

## Safety design

- Urgency detection is 100% keyword-based and runs independently of the
  LLM call, so a model hiccup can never suppress the emergency banner.
- The system prompt forbids diagnosis, disease naming, and medication
  dosing; answers must stay grounded in the curated KB notes.
- Every response ends with a fixed disclaimer directing the user to a
  qualified doctor.

## Extending

- Add more entries to `KB` in `knowledge_base.py` (topic, keywords,
  answer, urgent_flags) — no other code changes needed.
- Swap `locator.search_facilities()` for a live maps API call using real
  user coordinates; the function signature is already a drop-in match.
- Add more languages to `LANG_NAMES` in `engine.py` if `langdetect`
  reports a code you want to support explicitly.
