# GitHub App Native Integration

## Overview

This integration allows OpenPango to receive and process GitHub webhook events directly, including CI/CD events like:
- Push events
- Pull request events
- Workflow run completions
- Check suite events

## Installation

### 1. Create GitHub App

1. Go to GitHub Settings → Developer Settings → GitHub Apps
2. Create a new GitHub App with:
   - **Webhook URL:** Your deployed endpoint (e.g., `https://your-domain.com/webhook/github`)
   - **Webhook secret:** Generate a random secret
   - **Permissions:**
     - Read repository metadata
     - Read/Write pull requests
     - Read workflow runs
   - **Subscribe to events:**
     - push
     - pull_request
     - workflow_run
     - check_suite

### 2. Install on Repository

1. Install the app on your repositories
2. Get your app ID and private key

### 3. Configure Environment

```bash
export GITHUB_APP_ID="your-app-id"
export GITHUB_PRIVATE_KEY="your-private-key"
export GITHUB_WEBHOOK_SECRET="your-webhook-secret"
```

## Usage

### Start the Flask Server

```bash
python app_github_webhook.py
```

The webhook endpoint is at `/webhook/github`.

### Example: Processing Push Events

When a push event is received:

```json
{
  "event": "push",
  "repo": "user/repo",
  "branch": "refs/heads/main",
  "commits": 3,
  "timestamp": "2026-03-04T..."
}
```

### Example: Processing Workflow Completions

When a workflow run completes:

```json
{
  "event": "workflow_run",
  "action": "completed",
  "workflow_name": "Tests",
  "conclusion": "success",
  "repo": "user/repo",
  "timestamp": "2026-03-04T..."
}
```

## API Endpoints

### POST /webhook/github
Receives and processes GitHub webhook events. Requires valid signature.

### GET /health
Health check endpoint. Returns event processing count.

## Testing

Run tests:

```bash
python -m pytest tests/test_github_app.py -v
```

## Security

- All webhook signatures are verified using HMAC-SHA256
- Requires valid `X-Hub-Signature-256` header
- Private key is kept secure in environment variables
