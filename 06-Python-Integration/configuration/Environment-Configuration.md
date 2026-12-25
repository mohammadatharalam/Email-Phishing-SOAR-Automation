# Environment Configuration

## 1. Overview

The SOAR EDE Python integration uses environment-based path configuration to access encrypted credentials and SSL certificates stored outside the project repository.

This approach removes hardcoded private directory paths from the Python scripts while maintaining the existing authentication, certificate verification, and investigation data integrity controls.

## 2. Tested Environment

| Component | Version / Configuration |
|---|---|
| Operating System | Windows 11 |
| Python | 3.15.2 |
| pip | 26.2.2 |
| requests | 2.34.2 |
| urllib3 | 2.8.1 |
| Shell | Windows PowerShell |
| Credential Storage | PowerShell encrypted CLIXML |
| Environment Variable | SOAR_PRIVATE_DIR |

## 3. Environment Variable Configuration

The following environment variable must be configured before executing the Python integration scripts:

```powershell
$env:SOAR_PRIVATE_DIR = "C:\Path\To\Private\Directory"
```

Replace the placeholder with the actual private directory location.

Verify the configuration:

```powershell
$env:SOAR_PRIVATE_DIR
Test-Path $env:SOAR_PRIVATE_DIR
```

Expected directory validation result:

```text
True
```

The environment variable is available within the current PowerShell session and its child processes. It must be configured again when starting a new session unless separately configured as a persistent environment variable.

## 4. Private Directory Structure

The private directory must remain outside the Git repository.

```text
Private-Directory/
├── credentials/
│   ├── shuffle_api.xml
│   └── splunk_hec.xml
└── certificates/
    └── cacert.pem
```

| File | Purpose |
|---|---|
| shuffle_api.xml | Encrypted Shuffle API credential |
| splunk_hec.xml | Encrypted Splunk HEC credential |
| cacert.pem | Certificate authority file for secure HEC communication |

Windows PowerShell encrypted CLIXML credentials are tied to the Windows user and computer under which they were encrypted. Other users must configure their own credentials.

## 5. Python Environment Variable Handling

The Python scripts retrieve the private directory location using the built-in os module.

```python
import os
from pathlib import Path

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
```

This configuration prevents the scripts from proceeding when the required environment variable is missing or the configured directory does not exist.

No additional environment configuration library is required.

## 6. Configured Python Scripts

| Script | Function |
|---|---|
| hec_test.py | Secure Splunk HEC connectivity testing |
| shuffle_api_test.py | Shuffle API connectivity testing |
| shuffle_execution_fetch_updated.py | Execution retrieval and investigation data normalization |
| splunk_investigation_ingestion.py | Splunk HEC ingestion and duplicate prevention validation |

All four scripts have been updated to retrieve the private directory location from the SOAR_PRIVATE_DIR environment variable.

Investigation data and ingestion state paths are resolved relative to the integration scripts.

## 7. Python Dependencies

Install the required external libraries from the project root:

```powershell
python -m pip install -r ".\06-Python-Integration\requirements.txt"
```

Verify dependency compatibility:

```powershell
python -m pip check
```

The dependency file contains the versions used in the validated lab environment.

## 8. Example Configuration File

The configuration directory contains:

```text
.env.example
```

This file provides a placeholder environment variable and the expected private directory structure.

It does not contain actual credentials, tokens, or private certificate files.

The example file is documentation only and is not automatically loaded by the Python scripts. The environment variable must be configured through PowerShell.

## 9. Configuration Validation Results

| Validation | Result |
|---|---|
| Environment variable accessibility | Passed |
| Private directory availability | Passed |
| Python syntax compilation | Passed |
| Splunk HEC connectivity | HTTP 200 |
| Shuffle API connectivity | HTTP 200 |
| Approved investigation records | 3 |
| Unique execution IDs | 3 |
| Unique source IPs | 3 |
| Unique Jira tickets | 3 |
| Missing required fields | 0 |
| Duplicate records skipped | 3 |
| New records submitted during duplicate validation | 0 |
| Failed records | 0 |
| Original ingestion state integrity | Passed |

## 10. Security Controls

- Private credentials and certificates are stored outside the project repository.
- Shuffle API and Splunk HEC credentials are retrieved from encrypted PowerShell CLIXML files.
- SSL certificate and fingerprint verification remain enabled for Splunk HEC communication.
- Hardcoded private directory paths have been removed from the four integration scripts.
- Missing environment configuration causes the scripts to stop.
- Original investigation data and ingestion state are excluded from Git through configured ignore rules.
- Sanitized JSON files are maintained separately for documentation purposes.
- Existing duplicate prevention controls remain unchanged.
- Private directory access should be restricted to authorized users.

## 11. Troubleshooting

| Issue | Recommended Action |
|---|---|
| Environment variable not configured | Set SOAR_PRIVATE_DIR in the current PowerShell session |
| Private directory does not exist | Verify the configured directory path |
| Credential file missing | Verify the credentials directory |
| Credential decryption failure | Verify the Windows user and computer used to create the CLIXML file |
| SSL verification failure | Verify the trusted CA certificate and configured certificate fingerprint |
| Missing Python dependency | Install dependencies using requirements.txt |
| Execution ID mismatch | Stop ingestion and investigate the existing state without resetting it |

## 12. Scope and Limitations

The environment-based configuration improves directory path portability across compatible Windows systems. It does not establish cross-platform compatibility.

The workflow identifiers, certificate fingerprint, approved investigation records, and service endpoints remain specific to the configured lab environment and may require separate configuration for another deployment.

The current ingestion script includes a baseline safety condition that prevents submission of previously untracked execution IDs. It is therefore configured for controlled validation of the existing investigation baseline rather than continuous ingestion of new investigations.

Sanitized investigation files and sample execution state files are intended for documentation only and must not replace live ingestion files.

Fresh environment installation and complete repository security verification have not yet been validated.

## 13. Conclusion

Environment-based private directory configuration has been successfully implemented and tested across all four Python integration scripts.

The configuration preserves existing authentication mechanisms, SSL verification, investigation normalization, and duplicate prevention controls while separating private credentials from the project repository.