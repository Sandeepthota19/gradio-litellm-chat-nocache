# Gradio + LiteLLM Chat Application

A dockerized chat application using Gradio UI, LiteLLM proxy, PostgreSQL database, and Redis semantic caching.

## Quick Start

### 1. Clone and Setup

```bash
git clone https://github.com/Sandeepthota19/gradio-litellm-chat.git
cd gradio-litellm-chat
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_api_key_here
LITELLM_MASTER_KEY=sk-1234
POSTGRES_PASSWORD=litellm123
```

### 3. Run with Docker Compose

```bash
docker-compose up -d
```

### 4. Access the Application

| Service | URL | Credentials |
|---------|-----|-------------|
| **Gradio Chat UI** | http://localhost:7860 | - |
| **LiteLLM Admin UI** | http://localhost:4000/ui | Username: `admin`, Password: `admin123` |
| **LiteLLM API** | http://localhost:4000 | - |
| **Redis Insight** | http://localhost:8001 | - |

### 5. Stop the Application

```bash
docker-compose down
```

To also remove the database data:
```bash
docker-compose down -v
```

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Gradio UI     │────▶│  LiteLLM Proxy  │────▶│   Gemini API    │
│   (Port 7860)   │     │   (Port 4000)   │     │                 │
└─────────────────┘     └────────┬────────┘     └─────────────────┘
                                 │
                    ┌────────────┴────────────┐
                    ▼                         ▼
           ┌─────────────────┐       ┌─────────────────┐
           │   PostgreSQL    │       │   Redis Stack   │
           │   (Port 5432)   │       │ (Semantic Cache)│
           └─────────────────┘       └─────────────────┘
```

## Features

- **Gradio Chat UI**: Simple chat interface
- **LiteLLM Proxy**: Unified API gateway for LLMs
- **PostgreSQL**: Stores users, API keys, and usage data
- **Redis Semantic Cache**: Caches similar queries for faster responses

## Troubleshooting

**View logs:**
```bash
docker-compose logs -f
```

**View specific service logs:**
```bash
docker-compose logs -f litellm
docker-compose logs -f postgres
docker-compose logs -f redis
docker-compose logs -f gradio-app
```

**Rebuild after changes:**
```bash
docker-compose up -d --build
```

**Reset database:**
```bash
docker-compose down -v
docker-compose up -d
```

## License

MIT
