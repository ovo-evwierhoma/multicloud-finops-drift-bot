terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
  subscription_id = "ef01b370-2710-427e-a597-eb0763f67113"
}

# Dedicated Resource Group for FinOps governance & drift detection ($0.00/month)
resource "azurerm_resource_group" "finops_rg" {
  name     = "rg-finops-drift-bot"
  location = "eastus"

  tags = {
    Project     = "MultiCloud-FinOps-Drift-Bot"
    ManagedBy   = "Terraform"
    Environment = "Production"
  }
}

output "resource_group_id" {
  value = azurerm_resource_group.finops_rg.id
}
