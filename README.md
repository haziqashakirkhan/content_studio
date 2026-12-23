# AI Content Studio

An AI-powered content research and generation platform built with **CrewAI**. Enter a topic and let a team of specialized AI agents research, organize, write, review, and optimize a complete article.

## Overview

AI Content Studio uses a multi-agent workflow to transform a simple topic into structured, high-quality content.

Instead of relying on a single AI response, multiple agents collaborate, each handling a specific stage of the content creation process.

## Features

- **Topic-based generation:** Enter a topic to start creating content.
- **Multi-agent collaboration:** Specialized agents work together through a CrewAI workflow.
- **Web research:** Gather relevant information using web search.
- **Content planning:** Organize research into a logical structure.
- **Article writing:** Generate structured, readable articles.
- **Content review:** Review and improve the generated content.
- **SEO optimization:** Improve article structure and search visibility.
- **Generation status:** Track the progress of your content generation.
- **Final report:** Receive the completed content as a report.

## AI Agent Workflow

| Agent | Responsibility |
|---|---|
| Research Agent | Researches the topic and gathers relevant information. |
| Strategy Agent | Organizes findings and creates a content plan. |
| Writing Agent | Produces the main article. |
| Editing Agent | Reviews content for clarity, quality, and consistency. |
| SEO Agent | Optimizes the article structure and SEO elements. |

### Workflow

1. User submits a topic.
2. Research Agent gathers information.
3. Strategy Agent organizes the research.
4. Writing Agent creates the article.
5. Editing Agent reviews the content.
6. SEO Agent improves the final output.
7. The platform generates the final report.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CrewAI | Multi-agent orchestration |
| Groq | LLM inference |
| FastAPI | Backend API |
| DDGS | Web search |
| HTML, CSS, JavaScript | Frontend |
| Pytest | Automated testing |
| Ruff | Python linting |
| GitHub Actions | CI/CD automation |
| Render | Deployment |

## Project Structure

```text
AI_content_platform/
│
├── app/
│   ├── main.py
│   └── pipeline.py
│
├── static/
│   └── index.html
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── .env.example
├── .gitignore
├── README.md
├── pytest.ini
├── render.yaml
├── requirements.txt
└── requirements-dev.txt
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/haziqashakirkhan/content_studio.git
```

### 2. Open the project directory

```bash
cd content_studio
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
MODEL=openai/gpt-oss-20b
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

Health check:

```text
http://127.0.0.1:8000/health
```

## Testing and Code Quality

Run automated tests:

```bash
python -m pytest -q
```

Check code quality using Ruff:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

## CI/CD Pipeline

The project uses GitHub Actions to automate code quality checks and testing.

### Pipeline process

1. A developer pushes code to GitHub.
2. GitHub Actions starts the CI workflow.
3. Project dependencies are installed.
4. Ruff checks Python code quality.
5. Pytest executes automated tests.
6. Deployment proceeds according to the workflow configuration.

This helps detect errors before changes are deployed.

## Deployment

The project includes a `render.yaml` configuration for deployment on Render.

To deploy:

1. Push your project to GitHub.
2. Connect the repository to [Render](https://render.com/).
3. Configure the required `GROQ_API_KEY` environment variable.
4. Use the build and start commands defined in `render.yaml`.
5. Deploy the application.

**Note:** The current Render configuration has automatic deployment disabled. Enable it or configure a deployment trigger in your pipeline if you want automatic deployment after successful CI checks.

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access Groq models. |
| `MODEL` | LLM model identifier. |

## Future Improvements

- Persistent report storage and generation history.
- Download reports in PDF and DOCX formats.
- More advanced research and source verification.
- Custom article tone and length controls.
- User authentication and personal workspaces.
- Additional AI agents for content analytics.

## Author

**Haziqa Shakir Khan**

- GitHub: [@haziqashakirkhan](https://github.com/haziqashakirkhan)
- LinkedIn: [Haziqa Shakir Khan](https://linkedin.com/in/haziqa-shakir-khan-8923513a6/)

---

*AI Content Studio — Research smarter. Create better content.*
