# Smart Study & Exam Revision Planner Agent

A Python-based autonomous study planning agent built with Streamlit for **BTAM531 (Artificial Intelligence - CIA-3)**[cite: 1].

## Features
- **Perception:** Tracks topics, subjects, exam deadlines, mastery levels, missed sessions, and low quiz scores.
- **Decision Making:** Dynamically computes topic priority using mastery gaps, exam proximity, and missed/low-score triggers.
- **Action & Adaptation:** Allocates study blocks within daily available hours, defers lower-priority items, and logs every decision.

## Project Structure
- `agent.py` — Core agent state, priority scoring, and planning logic.
- `app.py` — Interactive Streamlit interface for testing events and viewing plans.
- `requirements.txt` — Python dependencies.
- `README.md` — Project overview and setup guide.

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py