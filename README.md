# Hybrid Token-Efficient AI Routing Agent

**AMD General AI Challenge – Track 1**

**Team:** RadSnap

A Dockerized hybrid AI agent that intelligently routes tasks between deterministic local solvers and Fireworks AI models to reduce token consumption while maintaining fast and accurate responses.

---

# Repository

This repository contains the source code for the submitted Docker image.

**Submitted Docker Image**

```text
piyush9765/amd-agent:latest
```

---

# Evaluation Interface

The container is designed to comply with the AMD General AI Challenge evaluation harness.

It:

- Reads tasks from

```
/input/tasks.json
```

- Writes answers to

```
/output/results.json
```

- Uses only environment variables for configuration.

---

# Required Environment Variables

The evaluator should provide the following variables:

| Variable | Description |
|----------|-------------|
| FIREWORKS_API_KEY | Fireworks API Key |
| FIREWORKS_BASE_URL | Fireworks API Endpoint |
| ALLOWED_MODELS | Comma-separated list of permitted models |

No API keys or model names are hardcoded.

---

# Pull the Submitted Image

```bash
docker pull piyush9765/amd-agent:latest
```

---

# Run the Container

Linux/macOS

```bash
docker run --rm \
-e FIREWORKS_API_KEY=$FIREWORKS_API_KEY \
-e FIREWORKS_BASE_URL=$FIREWORKS_BASE_URL \
-e ALLOWED_MODELS=$ALLOWED_MODELS \
-v /path/to/input:/input \
-v /path/to/output:/output \
piyush9765/amd-agent:latest
```

Windows PowerShell

```powershell
docker run --rm `
-e FIREWORKS_API_KEY=$env:FIREWORKS_API_KEY `
-e FIREWORKS_BASE_URL=$env:FIREWORKS_BASE_URL `
-e ALLOWED_MODELS=$env:ALLOWED_MODELS `
-v "${PWD}\input:/input" `
-v "${PWD}\output:/output" `
piyush9765/amd-agent:latest
```

---

# Expected Behaviour

On execution, the container automatically:

1. Reads `/input/tasks.json`
2. Routes each task to the appropriate solver
3. Generates responses
4. Writes `/output/results.json`
5. Exits with status code **0**

No manual interaction is required.

---

# Local Development

Clone the repository

```bash
git clone https://github.com/piyush9765/amd-general-ai-agent.git
cd amd-general-ai-agent
```

Build the Docker image

```bash
docker build -t amd-agent .
```

Run locally

```powershell
docker run --rm -e FIREWORKS_API_KEY=$env:FIREWORKS_API_KEY -e FIREWORKS_BASE_URL=$env:FIREWORKS_BASE_URL -e ALLOWED_MODELS=$env:ALLOWED_MODELS -v "${PWD}\input:/input" -v "${PWD}\output:/output" amd-agent
```

---

# Project Architecture

```
                 Input Tasks
                      │
                      ▼
           Intelligent Task Router
            ┌────────┴────────┐
            │                 │
            ▼                 ▼
     Local Deterministic   Fireworks AI
         Solvers             Models
            │                 │
            └────────┬────────┘
                     ▼
               results.json
```

---

# Routing Strategy

### Local Processing

- Mathematical Computation
- Symbolic Reasoning
- Rule-Based Logic
- Fuzzy Matching

### LLM Processing

- Summarization
- Code Generation
- Debugging
- Named Entity Recognition
- Logical Reasoning
- Factual Question Answering

---

# Technology Stack

- Python 3.11
- Docker
- Fireworks AI
- OpenAI SDK
- spaCy
- SymPy
- RapidFuzz
- Pydantic
- orjson

---

# Submission Details

**Track**

AMD General AI Challenge – Track 1

**Team**

RadSnap

**Docker Image**

```text
piyush9765/amd-agent:latest
```

---

# Author

**Team RadSnap**
