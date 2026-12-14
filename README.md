# Movement Curator Studio

Movement Curator Studio is an original creative companion for contemporary dance makers. It adapts the idea of a conversational creative assistant to movement research, dance dramaturgy, and rehearsal planning.

## Features

- Choose a movement curator, dance dramaturg, or rehearsal coach perspective.
- Add a theme, energy, space, and approximate duration as context.
- Generate a short movement score without an API key.
- Continue a Korean or English creative conversation using OpenAI.
- Clear the conversation at any time.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enter your own OpenAI API key in the sidebar for live chat. Alternatively, configure `OPENAI_API_KEY` in Streamlit Community Cloud secrets. Do not commit API keys to GitHub. The movement score generator works without a key.

This is a student-made ideation tool. Adapt every score to the dancers, available space, and rehearsal conditions.
