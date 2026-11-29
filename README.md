# LocalStack CI/CD Pipeline

![CI](https://github.com/lahiruuuuuu/localstack-cicd-pipeline/actions/workflows/ci.yml/badge.svg)
![Deploy](https://github.com/lahiruuuuuu/localstack-cicd-pipeline/actions/workflows/deploy.yml/badge.svg)

An automated CI/CD pipeline for Infrastructure as Code. Every push is linted, tested, deployed with Terraform to a LocalStack environment, and smoke-tested, so a broken change cannot reach the environment.

> **Note:** This project was validated against [LocalStack](https://www.localstack.cloud/), a local AWS emulator, not real AWS. No AWS account was used.

## Architecture

```
Client -> API Gateway (REST, proxy) -> Lambda (Python 3.12) -> CloudWatch Logs
                                          |
                                     IAM execution role
```

All resources are defined in Terraform (`terraform/main.tf`).

## Pipeline

| Workflow | Trigger | Steps |
|---|---|---|
| **CI** (`ci.yml`) | Pull request, manual | flake8 lint, pytest, `terraform fmt -check`, `terraform validate` |
| **Deploy** (`deploy.yml`) | Push to `main`, manual | Lint, pytest, start LocalStack, `terraform apply`, smoke test on `/health` |

The smoke test calls the deployed `/health` endpoint and fails the pipeline unless it returns HTTP 200.

## Tech stack

Terraform, GitHub Actions, LocalStack, AWS Lambda, API Gateway, IAM, CloudWatch Logs, Python, pytest, flake8

## Project structure

```
src/         Lambda handler
tests/       Unit tests
terraform/   Infrastructure as Code
.github/     CI and deploy workflows
```

## Run locally

Requirements: Docker, Terraform, Python 3.12+, a LocalStack auth token.

```bash
pip install pytest flake8
flake8 src tests
python -m pytest

localstack start -d
terraform -chdir=terraform init
terraform -chdir=terraform apply
curl "$(terraform -chdir=terraform output -raw api_url)/health"
```

## CI setup

The deploy workflow needs a repository secret named `LOCALSTACK_AUTH_TOKEN`.

## What I learned

- Building a pipeline that gates deployment on lint, tests and a live smoke test
- Pointing the Terraform AWS provider at LocalStack endpoints
- Keeping secrets out of code with GitHub Actions secrets
- Debugging pipeline failures from CI logs