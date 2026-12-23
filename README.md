# Content Studio
Five CrewAI agents research, plan, write, fact-check and optimise an article.

## Run locally (Python 3.12)
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements-dev.txt
    cp .env.example .env             # Windows: copy .env.example .env
    uvicorn app.main:app --reload

Add your key from console.groq.com to `.env`, then open http://127.0.0.1:8000.
Run tests with `pytest`.

## CI/CD setup
1. Push this folder to GitHub.
2. In Render, create a Blueprint from the repository and enter your Groq API key.
3. Copy the service's Deploy Hook into the GitHub Actions secret `RENDER_DEPLOY_HOOK`.
4. Protect `main`: require a pull request, one approval and the `test` check.

## Limits
- One report runs at a time; reports are lost when the server restarts.
- There is no login, so anyone with the URL can use your API quota.
- The fact-check is done by an AI against search excerpts. Verify claims before publishing.
