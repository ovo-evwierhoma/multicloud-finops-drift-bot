import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.resourcegraph import ResourceGraphClient
from azure.mgmt.resourcegraph.models import QueryRequest

SUBSCRIPTION_ID = os.getenv("AZURE_SUBSCRIPTION_ID", "ef01b370-2710-427e-a597-eb0763f67113")

def scan_azure():
    # DefaultAzureCredential works seamlessly with local 'az login' AND GitHub Actions OIDC
    credential = DefaultAzureCredential()
    client = ResourceGraphClient(credential)

    kql_query = """
    Resources
    | where (type =~ 'microsoft.compute/disks' and properties.diskState == 'Unattached')
         or (type =~ 'microsoft.network/publicipaddresses' and isnull(properties.ipConfiguration))
    | project name, type, resourceGroup, location
    """

    query = QueryRequest(subscriptions=[SUBSCRIPTION_ID], query=kql_query)
    response = client.resources(query)
    findings = []

    for row in response.data:
        findings.append({
            "cloud": "Azure",
            "type": row["type"].split("/")[-1],
            "id": row["name"],
            "details": f"RG: {row['resourceGroup']} | Location: {row['location']}"
        })

    return findings

if __name__ == "__main__":
    results = scan_azure()
    print(f"Azure Scan Complete: {len(results)} idle resource(s) found.")
    for item in results:
        print(f" - [{item['type']}] {item['id']}: {item['details']}")
