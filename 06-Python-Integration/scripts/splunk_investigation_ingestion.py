import os
import json
import subprocess
import urllib3
from pathlib import Path

# Project configuration
BASE_DIR = Path(__file__).resolve().parent

private_dir = os.environ.get("SOAR_PRIVATE_DIR")

if not private_dir:
    raise RuntimeError(
        "SOAR_PRIVATE_DIR environment variable is not configured."
    )

PRIVATE_DIR = Path(private_dir)

if not PRIVATE_DIR.is_dir():
    raise FileNotFoundError(
        "Configured private directory does not exist."
    )

DATA_DIR = BASE_DIR.parent / "sample-data"

DATA_PATH = DATA_DIR / "soar_investigations.json"
TOKEN_PATH = PRIVATE_DIR / "credentials" / "splunk_hec.xml"
CERT_PATH = PRIVATE_DIR / "certificates" / "cacert.pem"
STATE_PATH = DATA_DIR / "ingested_executions.json"

HEC_URL = "https://127.0.0.1:8088/services/collector/event"

SPLUNK_INDEX = "soc_investigations"
SOURCETYPE = "_json"

CERT_FINGERPRINT = (
    "d8322000fd93f876f85e6dc1d7db9f695"
    "55dc32bcf913377c90124a90a2b6da4"
)

ALLOWED_TICKETS = {
    "SOCIR-108",
    "SOCIR-109",
    "SOCIR-110"
}

# Read validated investigation records
with open(DATA_PATH, "r", encoding="utf-8") as file:
    records = json.load(file)

tickets = [record.get("jira_ticket") for record in records]
execution_ids = [record.get("execution_id") for record in records]

if len(records) != 3 or set(tickets) != ALLOWED_TICKETS:
    raise ValueError("Unexpected Jira tickets in JSON file")

if not all(execution_ids) or len(set(execution_ids)) != 3:
    raise ValueError("Invalid or duplicate execution IDs")

# Decrypt existing Splunk HEC token
command = f"""
$secure = Import-Clixml -LiteralPath '{TOKEN_PATH}'
[System.Net.NetworkCredential]::new('', $secure).Password
"""

hec_token = subprocess.check_output(
    ["powershell.exe", "-NoProfile", "-Command", command],
    text=True
).strip()

# Secure HTTPS connection
http = urllib3.PoolManager(
    cert_reqs="CERT_REQUIRED",
    ca_certs=str(CERT_PATH),
    assert_fingerprint=CERT_FINGERPRINT
)

headers = {
    "Authorization": f"Splunk {hec_token}",
    "Content-Type": "application/json"
}

# Load previously submitted execution IDs
if not STATE_PATH.is_file():
    raise FileNotFoundError(
        "Ingestion state file missing. Stopping to prevent duplicates."
    )

with open(STATE_PATH, "r", encoding="utf-8") as file:
    ingested_ids = set(json.load(file))

# Protect existing investigation records during migration
if not set(execution_ids).issubset(ingested_ids):
    raise ValueError(
        "Execution IDs do not match ingestion history. "
        "Verify existing Splunk records before proceeding."
    )

# Save ingestion history
def save_state():
    temp_path = STATE_PATH.with_suffix(".tmp")

    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(sorted(ingested_ids), file, indent=4)

    temp_path.replace(STATE_PATH)


sent = 0
skipped = 0
failed = 0

print("=" * 60)
print("SOC INVESTIGATION INGESTION")
print("=" * 60)
print("Total Records Loaded:", len(records))

for record in records:

    execution_id = record["execution_id"]
    ticket = record["jira_ticket"]

    if execution_id in ingested_ids:
        print(f"SKIPPED: {ticket} | Already submitted")
        skipped += 1
        continue

    payload = {
        "time": record["execution_time"],
        "host": "SOC-LAB",
        "source": "shuffle_soar",
        "sourcetype": SOURCETYPE,
        "index": SPLUNK_INDEX,
        "event": record
    }

    try:
        response = http.request(
            "POST",
            HEC_URL,
            body=json.dumps(
                payload,
                ensure_ascii=False
            ).encode("utf-8"),
            headers=headers,
            timeout=30,
            retries=False,
            redirect=False
        )

        result = json.loads(response.data.decode("utf-8"))

        if response.status == 200 and result.get("code") == 0:

            ingested_ids.add(execution_id)
            save_state()

            sent += 1

            print(
                f"SUCCESS: {ticket} | "
                f"Risk: {record['risk']} | "
                f"HTTP: {response.status}"
            )

        else:
            failed += 1
            print(f"FAILED: {ticket} | Response: {result}")

    except Exception as error:
        failed += 1
        print(f"ERROR: {ticket} | {error}")
        print("Stopping ingestion. Verify Splunk before retrying.")
        break

print("\n" + "=" * 60)
print("INGESTION SUMMARY")
print("=" * 60)

print("Successfully Submitted:", sent)
print("Duplicates Skipped:", skipped)
print("Failed:", failed)
print("Total Tracked Executions:", len(ingested_ids))
print("Target Index:", SPLUNK_INDEX)
print("State File:", STATE_PATH)
