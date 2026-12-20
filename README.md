# Multi-Environment Deployment Pipeline

A CI/CD pipeline that tests, builds and deploys a Flask app to **staging** and **production** using Docker and GitHub Actions.

## Project Structure

```
├── app/
│   ├── app.py              # Flask application
│   └── requirements.txt    # Dependencies
├── tests/
│   └── test_app.py         # Unit tests
├── pytest.ini              # pytest settings
└── README.md


## Run Locally

--bash
python3 -m venv venv
source venv/bin/activate
pip install -r app/requirements.txt
pytest
python3 app/app.py


Open http://localhost:8080

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `/` | Greeting with the environment name |
| `/health` | Health check |
| `/version` | Environment, version and hostname |

## Roadmap

- [x] App and tests
- [x] Dockerfile
- [x] Docker Compose (staging + production)
- [x] CI with GitHub Actions
- [x] Push image to GHCR
- [ ] Server setup
- [ ] Auto-deploy to staging
- [ ] Production deploy with approval
- [ ] Health check and rollback
