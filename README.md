# DevSecOps CI/CD Pipeline

A fully automated **shift-left security** pipeline that integrates SAST, container scanning, and secrets detection into every build — with deployment to AWS EKS via Helm.

## Pipeline Stages
```
Code Push → Lint & Test → SonarQube (SAST) → GitLeaks (Secrets) →
Docker Build → Trivy Scan → Push to ECR → Helm Deploy to EKS → Smoke Test
```

## Security Tools
| Tool       | Purpose                        | Gate |
|------------|-------------------------------|------|
| SonarQube  | Static code analysis (SAST)   | Fail on Critical |
| Trivy      | Container image vulnerability | Fail on HIGH/CRITICAL |
| GitLeaks   | Secrets / credential leakage  | Fail on any finding |

## Usage
Push to `main` triggers the full pipeline. PRs run security checks without deploying.
