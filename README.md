# Advisor Intelligence Briefing

This project provides a lightweight Flask web application that helps financial advisors generate a research-driven profile of their ideal clients.

## Features

- Responsive form for capturing advisor firm details (ideal client, geography, team size, AUM, focus areas, value proposition, and website).
- Server-side report generation that synthesizes targeting recommendations, messaging guidance, and growth opportunities tailored to the submitted profile.
- Clean UI with clear separation of input form and generated report.

## Getting Started

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Run the development server:

   ```bash
   flask --app app run --debug
   ```

3. Open the application in your browser at <http://127.0.0.1:5000/> and submit the form to generate a report.

## Project Structure

```
app.py              # Flask application and report generation logic
templates/          # Jinja templates (form and report layout)
static/             # CSS assets
```

## Health Check

The application exposes a `/health` endpoint that returns a simple JSON payload to support uptime checks.
