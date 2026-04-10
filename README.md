# DevOps CA1

This project is a simple Flask web application containerized with Docker. When the home page is opened, the application appends a `Visited` entry to `data/log.txt` and renders a basic HTML page.

## Project Overview

- Backend: Python Flask
- Frontend: HTML template rendered by Flask
- Containerization: Docker
- Orchestration: Docker Compose
- Persistent data: `data/log.txt` mounted into the container

## Features

- Serves a web page on port `5000`
- Logs every visit to `data/log.txt`
- Runs inside a Docker container
- Supports volume mounting so log data persists outside the container

## Project Structure

```text
.
|-- app.py
|-- Dockerfile
|-- docker-compose.yml
|-- requirements.txt
|-- README.md
|-- commands.txt
|-- data/
|   `-- log.txt
`-- templates/
    `-- index.html
```

## How It Works

The application starts from `app.py`. A single route `/` renders `templates/index.html`. Before returning the page, the app opens `data/log.txt` in append mode and writes `Visited` on a new line.

Docker builds the app from the `python:3.10` base image, installs dependencies from `requirements.txt`, copies the source code into the image, and starts the server with `python app.py`.

The Compose file exposes port `5000` and mounts the local `data` folder to `/app/data` inside the container.

## Requirements

- Python 3.10+ if running locally
- Docker Desktop / Docker Engine
- Git

## Run Locally Without Docker

1. Install dependencies:

```powershell
pip install -r requirements.txt
```

2. Start the app:

```powershell
python app.py
```

3. Open:

```text
http://127.0.0.1:5000
```

## Run With Docker

Build the image:

```powershell
docker build -t devops-app .
```

Run the container with a mounted volume:

```powershell
docker run -p 5000:5000 -v "D:\Desktop\devops ca1\data:/app/data" devops-app
```

Then open:

```text
http://127.0.0.1:5000
```

## Run With Docker Compose

```powershell
docker-compose up --build
```

This starts the service defined in `docker-compose.yml` and keeps the `data` directory mounted for persistent logging.

## Git Workflow Used

- Initialized a new Git repository
- Added and committed the project files
- Connected the local repo to GitHub
- Renamed the branch to `main`
- Pushed the project to GitHub
- Created a feature branch `feature/new-feature`
- Used `git stash` while switching branches
- Returned to the feature branch and restored changes
- Committed the feature work
- Pushed the feature branch to GitHub

## Docker Verification

The Docker image was successfully built as:

```text
devops-app:latest
```

The container also ran successfully and served the Flask application on port `5000`.

## Output Verification

- Browser access to `/` returned HTTP `200`
- Visit entries were recorded in `data/log.txt`
- Docker image appeared in `docker images`
- Feature branch was pushed successfully to GitHub

## Repository

GitHub remote used for this project:

```text
https://github.com/Ankit-Basu/docker-assessment.git
```

## Notes

- The Flask server shown in the current setup is the built-in development server.
- The mounted `data` directory ensures log entries remain available across container restarts.
- A missing `/favicon.ico` request returned `404`, which is normal unless a favicon is added.
