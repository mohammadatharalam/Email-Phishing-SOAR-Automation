import os
import subprocess
import requests
from pathlib import Path

private_dir = os.environ.get("SOAR_PRIVATE_DIR")

if not private_dir:
    raise RuntimeError(
        "SOAR_PRIVATE_DIR environment variable is not configured."
    )

BASE_DIR = Path(private_dir)

if not BASE_DIR.is_dir():
    raise FileNotFoundError(
        "Configured private directory does not exist."
    )

KEY_PATH = BASE_DIR / "credentials" / "shuffle_api.xml"

# Read encrypted Shuffle API key
command = f"""
$secure = Import-Clixml -LiteralPath '{KEY_PATH}'
[System.Net.NetworkCredential]::new('', $secure).Password
"""

api_key = subprocess.check_output(
    ["powershell.exe", "-NoProfile", "-Command", command],
    text=True
).strip()

# Shuffle API configuration
url = "https://shuffler.io/api/v1/workflows"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Accept": "application/json"
}

# Test API connectivity
response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("HTTP Status:", response.status_code)

if response.status_code == 200:
    workflows = response.json()

    if isinstance(workflows, list):
        print("Shuffle API connection successful")
        print("Total Workflows:", len(workflows))

        for workflow in workflows:
            print("------------------------------")
            print("Workflow Name:", workflow.get("name"))
            print("Workflow ID:", workflow.get("id"))
    else:
        print("Unexpected API response format")
else:
    print("Shuffle API connection failed")