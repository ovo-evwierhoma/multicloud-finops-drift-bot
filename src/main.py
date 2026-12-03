from aws_scanner import scan_aws
from azure_scanner import scan_azure

def run_finops_audit():
    print("=== Starting Multi-Cloud FinOps Scan ===\n")
    aws_findings = scan_aws()
    azure_findings = scan_azure()
    all_findings = aws_findings + azure_findings

    print(f"Total Idle/Unattached Resources Found: {len(all_findings)}\n")
    if not all_findings:
        print("Clean environment! No idle volumes, disks, or unassociated IPs detected.")
    else:
        for item in all_findings:
            print(f"[{item['cloud']}] {item['type']} -> {item['id']} ({item['details']})")

if __name__ == "__main__":
    run_finops_audit()
