# 🚀 Deployment Guide

## One-Click Deployment Options

### 1️⃣ Gitpod (Recommended)
**Best for: Quick testing and development**

1. Click: [![Open in Gitpod](https://gitpod.io/button/open-in-gitpod.svg)](https://gitpod.io/#https://github.com/chakrabortydisha841-tech/ai-code-review-agent)
2. Wait for the workspace to load (auto-installs dependencies)
3. Set your API key in the terminal:
   ```bash
   export ANTHROPIC_API_KEY='your-key-here'
   ```
4. Run: `python main.py review --file examples/vulnerable_code.py`

**Features:**
- ✅ Full VS Code IDE in browser
- ✅ Auto-setup
- ✅ Free tier available
- ✅ Pre-configured workspace

### 2️⃣ Repl.it
**Best for: Simple execution**

1. Click: [![Run on Repl.it](https://repl.it/badge/github/chakrabortydisha841-tech/ai-code-review-agent)](https://repl.it/github/chakrabortydisha841-tech/ai-code-review-agent)
2. Fork the repl
3. Add your API key in Secrets (🔒 icon):
   - Key: `ANTHROPIC_API_KEY`
   - Value: `your-api-key-here`
4. Click "Run"

**Features:**
- ✅ Simplest setup
- ✅ Built-in secret management
- ✅ Free tier available
- ✅ One-click run

### 3️⃣ GitHub Codespaces
**Best for: GitHub users**

1. Click: [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=chakrabortydisha841-tech/ai-code-review-agent)
2. Wait for codespace to build
3. In terminal: `export ANTHROPIC_API_KEY='your-key-here'`
4. Run: `python main.py review --file examples/vulnerable_code.py`

**Features:**
- ✅ Native GitHub integration
- ✅ VS Code environment
- ✅ 60 hours/month free
- ✅ Auto-save to GitHub

### 4️⃣ Railway
**Best for: Production deployment**

1. Click: [![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/new?template=https://github.com/chakrabortydisha841-tech/ai-code-review-agent)
2. Connect your GitHub account
3. Add environment variable:
   - `ANTHROPIC_API_KEY`: your-api-key-here
4. Deploy

**Features:**
- ✅ Production-ready
- ✅ Auto-deploy on push
- ✅ Custom domains
- ✅ $5/month free credit

## Docker Deployment

### Local Docker

```bash
# Build
docker build -t ai-code-review .

# Run with API key
docker run -e ANTHROPIC_API_KEY='your-key-here' ai-code-review
```

### Docker Compose

```bash
# Create .env file
echo "ANTHROPIC_API_KEY=your-key-here" > .env

# Run
docker-compose up
```

## Traditional Deployment

### Heroku

```bash
heroku create your-app-name
heroku config:set ANTHROPIC_API_KEY='your-key-here'
git push heroku main
```

### Google Cloud Run

```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-code-review
gcloud run deploy --image gcr.io/PROJECT_ID/ai-code-review \
  --set-env-vars ANTHROPIC_API_KEY='your-key-here'
```

### AWS Lambda

Use the `Dockerfile` with AWS Lambda container images:
```bash
aws ecr create-repository --repository-name ai-code-review
docker tag ai-code-review:latest AWS_ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-code-review:latest
docker push AWS_ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-code-review:latest
```

## CI/CD Integration

### GitHub Actions
Already configured! See `.github/workflows/code-review.yml`

Add your API key to repository secrets:
1. Go to Settings → Secrets → Actions
2. Add `ANTHROPIC_API_KEY`

### GitLab CI

```yaml
code_review:
  image: python:3.11
  script:
    - pip install -r requirements.txt
    - python main.py review --directory .
  variables:
    ANTHROPIC_API_KEY: $ANTHROPIC_API_KEY
```

## Getting Your API Key

1. Visit: https://console.anthropic.com
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy and save it securely

⚠️ **Never commit your API key to git!**

## Troubleshooting

### Issue: "No module named 'anthropic'"
**Solution:** Run `pip install -r requirements.txt`

### Issue: "API key not found"
**Solution:** Ensure you set the environment variable:
```bash
export ANTHROPIC_API_KEY='your-key-here'
```

### Issue: Docker container exits immediately
**Solution:** Check logs with `docker logs CONTAINER_ID`

### Issue: Permission denied
**Solution:** Make sure the script is executable:
```bash
chmod +x main.py
```

## Support

For issues, open a GitHub issue or reach out:
- GitHub: [@chakrabortydisha841-tech](https://github.com/chakrabortydisha841-tech)
