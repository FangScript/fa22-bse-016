# CI/CD Demo Project

This project demonstrates a complete CI/CD pipeline using GitHub Actions and Docker for automated deployment.

## 🚀 Features

- **Automated Build**: Docker image is built automatically on code push
- **Security Scanning**: Trivy security scanner integrated
- **Multi-environment**: Supports staging and production deployments
- **Version Control**: Git-based version control with GitHub
- **Containerized**: Docker-based deployment for consistency

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Containerization**: Docker
- **CI/CD**: GitHub Actions
- **Security**: Trivy scanner
- **Version Control**: Git

## 📁 Project Structure

```
.
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── .dockerignore         # Docker ignore file
├── .github/
│   └── workflows/
│       └── ci-cd.yml     # GitHub Actions workflow
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🚀 Getting Started

### Prerequisites

- Docker installed
- Git installed
- GitHub account

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/FangScript/fa22-bse-016.git
cd fa22-bse-016
```

2. Build and run locally:
```bash
# Build Docker image
docker build -t cicd-demo .

# Run the application
docker run -p 5000:5000 cicd-demo
```

3. Visit `http://localhost:5000` to see the application.

### CI/CD Pipeline

The CI/CD pipeline automatically:

1. **Triggers** on push to main/master branch
2. **Builds** Docker image with latest code
3. **Scans** for security vulnerabilities
4. **Pushes** image to Docker Hub
5. **Deploys** to staging environment
6. **Notifies** about deployment status

## 🔧 Configuration

### Required Secrets

Add these secrets to your GitHub repository:

- `DOCKER_USERNAME`: Your Docker Hub username
- `DOCKER_PASSWORD`: Your Docker Hub password/token

### Setting up Secrets

1. Go to your GitHub repository
2. Navigate to Settings → Secrets and variables → Actions
3. Add the required secrets

## 📊 CI/CD Benefits

### Automation Benefits
- **Reduced Manual Work**: Eliminates manual build and deployment processes
- **Consistency**: Same deployment process every time
- **Speed**: Faster delivery of features and fixes
- **Reliability**: Automated testing and validation

### Quality Benefits
- **Early Detection**: Issues caught early in the pipeline
- **Security**: Automated security scanning
- **Testing**: Automated testing at every stage
- **Rollback**: Easy rollback to previous versions

### Team Benefits
- **Collaboration**: Multiple developers can work simultaneously
- **Visibility**: Clear deployment status and logs
- **Confidence**: Automated testing increases deployment confidence
- **Focus**: Developers can focus on coding, not deployment

## 🔍 Monitoring

The pipeline includes:
- Build status notifications
- Security scan results
- Deployment logs
- Performance metrics

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Push to your fork
5. Create a pull request

## 📄 License

This project is for educational purposes.
