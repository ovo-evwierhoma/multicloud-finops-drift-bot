# Multi-Cloud FinOps & Drift Audit Bot

[![Multi-Cloud FinOps & Drift Audit](https://github.com/ovo-evwierhoma/multicloud-finops-drift-bot/actions/workflows/finops-scan.yml/badge.svg)](https://github.com/ovo-evwierhoma/multicloud-finops-drift-bot/actions/workflows/finops-scan.yml)

A **$0.00/month** automated FinOps & Infrastructure-as-Code (IaC) governance bot spanning **AWS** and **Microsoft Azure**, built with **Terraform**, **Python**, and **GitHub Actions** using passwordless **OpenID Connect (OIDC)**.

## Architecture

```mermaid
flowchart LR
    GHA[GitHub Actions] -->|OIDC Token| AWS[AWS IAM Read-Only Role]
    GHA -->|OIDC Federated Credential| AZ[Microsoft Entra ID App]
    AWS --> S1[AWS Scanner: boto3]
    AZ --> S2[Azure Scanner: Resource Graph KQL]
    TF[Terraform IaC] -.-> AWS
    TF -.-> AZ_RG[Azure Resource Group]
```

## What It Does
* **Passwordless Multi-Cloud Auth (OIDC):** Authenticates GitHub Actions to AWS and Azure with zero stored access keys or client secrets.
* **AWS FinOps Scan (`src/aws_scanner.py`):** Detects unattached EBS volumes and idle Elastic IPs (~$3.60/mo wasted per idle IP).
* **Azure FinOps Scan (`src/azure_scanner.py`):** Queries Azure Resource Graph via KQL for unattached Managed Disks and idle Public IPs.
* **Terraform Governance (`terraform/`):** Manages least-privilege AWS IAM policies and tagged Azure resource groups declaratively.
