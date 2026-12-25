import os
import json
import subprocess
import urllib3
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

TOKEN_FILE = BASE_DIR / "credentials" / "splunk_hec.xml"
CA_FILE = BASE_DIR / "certificates" / "cacert.pem"

FINGERPRINT = "d8322000fd93f876f85e6dc1d7db9f69555dc32bcf913377c90124a90a2b6da4"

# Load encrypted HEC token
command = (
    f"$s = Import-Clixml -LiteralPath '{TOKEN_FILE}'; "
    "[System.Net.NetworkCredential]::new('', $s).Password"
)

token = subprocess.check_output(
    ["powershell.exe", "-NoProfile", "-NonInteractive",
     "-Command", command],
    text=True
).strip()

# Secure HTTPS connection
http = urllib3.PoolManager(
    cert_reqs="CERT_REQUIRED",
    ca_certs=str(CA_FILE),
    assert_fingerprint=FINGERPRINT
)

# Test event
payload = {
    "index": "soc_investigations",
    "sourcetype": "_json",
    "source": "hec_connectivity_test",
    "event": {
        "event_type": "hec_test",
        "environment": "SOC_LAB",
        "message": "Secure HEC integration test",
        "test_event": True
    }
}

response = http.request(
    "POST",
    "https://127.0.0.1:8088/services/collector/event",
    body=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Splunk {token}",
        "Content-Type": "application/json"
    },
    timeout=10,
    retries=False,
    redirect=False
)

print("HTTP Status:", response.status)
print("Response:", response.data.decode())