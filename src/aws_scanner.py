import boto3

def scan_aws():
    ec2 = boto3.client("ec2", region_name="us-east-1")
    findings = []

    # 1. Check for unattached EBS volumes
    volumes = ec2.describe_volumes(
        Filters=[{"Name": "status", "Values": ["available"]}]
    ).get("Volumes", [])
    for vol in volumes:
        findings.append({
            "cloud": "AWS",
            "type": "Unattached EBS Volume",
            "id": vol["VolumeId"],
            "details": f"{vol['Size']} GB ({vol['VolumeType']}) in {vol['AvailabilityZone']}"
        })

    # 2. Check for unassociated Elastic IPs (~$3.60/mo wasted each)
    addresses = ec2.describe_addresses().get("Addresses", [])
    for addr in addresses:
        if "AssociationId" not in addr:
            findings.append({
                "cloud": "AWS",
                "type": "Unassociated Elastic IP",
                "id": addr.get("AllocationId", addr.get("PublicIp")),
                "details": f"Public IP {addr.get('PublicIp')} is idle"
            })

    return findings

if __name__ == "__main__":
    results = scan_aws()
    print(f"AWS Scan Complete: {len(results)} idle resource(s) found.")
    for item in results:
        print(f" - [{item['type']}] {item['id']}: {item['details']}")
