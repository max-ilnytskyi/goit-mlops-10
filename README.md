# MLOps Train Automation

This project creates an automated model training pipeline using AWS Step Functions, AWS Lambda, Terraform, and GitHub Actions.

The original task mentions GitLab CI, but this implementation uses GitHub Actions because the repository is hosted on GitHub.

## Architecture

The pipeline contains two sequential steps:

1. `ValidateData` — invokes the validation Lambda function.
2. `LogMetrics` — invokes the metrics logging Lambda function.

Flow:

```text
GitHub Actions → AWS Step Functions → ValidateData Lambda → LogMetrics Lambda
```

## Project structure

```text
mlops-train-automation/
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── lambda/
│       ├── validate.py
│       ├── log_metrics.py
│       ├── validate.zip
│       └── log_metrics.zip
├── .github/
│   └── workflows/
│       └── train-model.yml
├── README.md
└── .gitignore
```

## Build Lambda archives

From the project root:

```bash
cd terraform/lambda
zip validate.zip validate.py
zip log_metrics.zip log_metrics.py
cd ../..
```

## Deploy infrastructure

Terraform uses the local AWS profile named `terraform`.

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

After deployment, Terraform prints the following outputs:

```text
state_machine_arn
github_actions_role_arn
aws_region
```

## Manual Step Function execution

Replace `<STATE_MACHINE_ARN>` with the Terraform output value.

```bash
aws stepfunctions start-execution \
  --profile terraform \
  --region us-east-1 \
  --state-machine-arn "<STATE_MACHINE_ARN>" \
  --name "manual-train-$(date +%s)" \
  --input '{"source":"manual","commit":"local-test"}'
```

## Check execution in AWS Console

Open:

```text
AWS Console → Step Functions → State machines → mlops-train-automation-pipeline → Executions
```

Expected result:

```text
ValidateData → succeeded
LogMetrics   → succeeded
```

## GitHub Actions CI

The workflow is defined in:

```text
.github/workflows/train-model.yml
```

It runs on every push to the `lesson-10` branch.

The workflow uses GitHub OIDC to assume an AWS IAM role. Static AWS access keys are not used.

Required GitHub repository secrets:

```text
AWS_REGION
AWS_ROLE_TO_ASSUME
STATE_MACHINE_ARN
```

Where:

```text
AWS_REGION          = us-east-1
AWS_ROLE_TO_ASSUME  = Terraform output github_actions_role_arn
STATE_MACHINE_ARN   = Terraform output state_machine_arn
```

## CI input example

GitHub Actions starts the Step Function with JSON input:

```json
{
  "source": "github-actions",
  "commit": "github commit sha",
  "branch": "lesson-10"
}
```

## Manual input example

```json
{
  "source": "manual",
  "commit": "local-test"
}
```