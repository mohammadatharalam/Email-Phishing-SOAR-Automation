# Shuffle SOAR API Integration

## 1. Overview

Shuffle SOAR API integration was implemented using Python to retrieve completed email security investigation workflow executions.

The integration enables investigation results, threat intelligence enrichment findings, risk classifications and Jira incident creation outcomes to be collected from Shuffle SOAR Cloud for centralized monitoring in Splunk Enterprise.

## 2. Integration Objectives

- Establish authenticated connectivity with the Shuffle API.
- Identify the configured email security investigation workflow.
- Retrieve completed workflow execution records.
- Extract individual workflow action results.
- Select the final retained investigation baseline.
- Prepare investigation records for JSON normalization.
- Support subsequent Splunk HEC ingestion.

## 3. Integration Configuration

| Parameter | Configuration |
|---|---|
| SOAR Platform | Shuffle SOAR Cloud |
| Integration Language | Python |
| Authentication | Shuffle API Key |
| Communication Protocol | HTTPS |
| Response Format | JSON |
| Workflow | SOC_Phishing_Email_Investigation |
| Execution Status | FINISHED |
| Environment | SOC_LAB |
| Final Retained Records | 3 |
| Destination SIEM | Splunk Enterprise |

## 4. Python Scripts

| Script | Purpose |
|---|---|
| shuffle_api_test.py | Verify API authentication and workflow connectivity |
| shuffle_execution_fetch.py | Initial execution retrieval and normalization development |
| shuffle_execution_fetch_updated.py | Final retained investigation retrieval and normalization |

The updated execution retrieval script represents the final investigation data processing workflow.

## 5. API Authentication

A Shuffle API key was created and configured for authenticated API communication.

Python was used to submit authenticated HTTPS requests to Shuffle SOAR Cloud.

The API connectivity test verified that the configured credentials could access the investigation workflow.

The actual API key is excluded from this documentation.

## 6. API Connectivity Testing

Test Script: shuffle_api_test.py

| Validation Parameter | Result |
|---|---|
| API Authentication | Successful |
| HTTP Response Status | 200 |
| Workflows Identified | 1 |
| Workflow Identification | Successful |
| API Connectivity | PASSED |

Identified Workflow:

SOC_Phishing_Email_Investigation

The successful API response confirmed authenticated access to the configured workflow.

## 7. Initial Execution Retrieval

Script: shuffle_execution_fetch.py

The initial execution retrieval process collected historical workflow execution records for development and investigation data processing.

| Parameter | Result |
|---|---|
| Retrieved Executions | 10 |
| FINISHED Executions | 10 |
| Execution Retrieval | Successful |

The historical execution records included workflow development and configuration testing activities.

These records were reviewed to understand the structure of Shuffle execution responses and individual action results.

Not all historical executions were included in the final investigation baseline.

## 8. Workflow Action Results

The final retained workflow contains the following investigation actions:

| Action | Purpose |
|---|---|
| IOC_Extraction | Extract email security information and source IP indicators |
| AbuseIPDB_Enrichment | Retrieve IP abuse reputation and infrastructure information |
| VirusTotal_Enrichment | Retrieve IP security engine reputation results |
| Risk_Classification | Generate investigation risk and recommended response |
| Jira_Incident_Creation | Create a structured Jira incident ticket |

The Python retrieval process accesses the corresponding action results within completed Shuffle execution records.

## 9. Historical Response Structure Handling

During initial development, historical workflow execution records contained differences in the Risk_Classification response structure.

Some historical responses represented risk classification information as a string, while other responses contained structured JSON objects.

This difference caused an error when the normalization process attempted to access dictionary fields from a string response.

The response handling logic was updated to:

- Identify string-based risk classification responses.
- Attempt JSON parsing where applicable.
- Handle recognized risk classification strings.
- Validate that the resulting structure is a dictionary before accessing fields.
- Prevent unsupported response structures from causing the same dictionary-access error.

This troubleshooting activity improved compatibility with historical execution response formats.

The existing final Shuffle risk classification and Jira incident creation configurations were retained without modification.

## 10. Final Investigation Baseline Selection

Script: shuffle_execution_fetch_updated.py

The final investigation retrieval and normalization process was restricted to three selected investigation records.

| Jira Ticket | Source IP | Risk | Test Event |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | False |
| SOCIR-109 | 45.155.205.233 | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | True |

Earlier workflow development records were excluded from the final retained dataset.

The final baseline preserves the selected Low, Medium and High risk investigation scenarios.

## 11. Retrieved Investigation Information

### Execution Metadata

- Execution ID
- Execution status
- Execution timestamp
- Investigation environment
- Test event indicator

### Email Security Information

- Sender email address
- Email subject
- Email timestamp
- Source IP address
- Mail server
- SPF result
- DKIM result
- DMARC result
- Initial detection severity

### Threat Intelligence Information

- AbuseIPDB confidence score
- Total abuse reports
- ISP
- Associated domain
- Country code
- Infrastructure usage type
- VirusTotal malicious results
- VirusTotal suspicious results
- VirusTotal harmless results
- VirusTotal undetected results
- VirusTotal timeout results

### Risk and Incident Information

- Final risk classification
- Incident priority
- Recommended response action
- Jira incident key
- Jira creation HTTP status

## 12. API Integration Data Flow

```text
Python API Connectivity Test
        |
        v
Authenticated Shuffle API Request
        |
        v
Workflow Identification
        |
        v
Completed Execution Retrieval
        |
        v
Workflow Action Result Extraction
        |
        v
Final Investigation Baseline Selection
        |
        v
Data Normalization
        |
        v
soar_investigations.json
        |
        v
Splunk HEC Ingestion
```

## 13. Normalized Output File

Output File: soar_investigations.json

The updated retrieval and normalization process successfully generated a structured JSON file containing the three retained investigation records.

| Parameter | Result |
|---|---|
| Total Normalized Records | 3 |
| Unique Execution IDs | 3 |
| Unique Source IP Addresses | 3 |
| Unique Jira Tickets | 3 |
| High Risk Records | 1 |
| Medium Risk Records | 1 |
| Low Risk Records | 1 |
| Simulated Records | 2 |
| Non-test Records | 1 |

The generated JSON file serves as the input for the Splunk investigation ingestion script.

## 14. Jira Incident Information Retrieval

Jira incident creation information is extracted from the Jira_Incident_Creation action results contained within Shuffle workflow execution records.

The Python integration does not directly query Jira for current issue lifecycle information.

The retrieved incident creation results include:

- Jira incident key
- Incident creation HTTP status
- Generated incident priority
- Associated risk classification
- Recommended response action

All three retained Jira incident creation requests returned HTTP status code 201.

## 15. Splunk Integration

The normalized investigation records are subsequently processed by:

splunk_investigation_ingestion.py

Target Splunk Index: soc_investigations

Event Source: shuffle_soar

Event Type: soar_investigation

The Python retrieval and ingestion processes provide centralized visibility into completed Shuffle investigations.

## 16. Splunk Verification Search

The following SPL query can be used to review investigation records retrieved through the Shuffle API and subsequently ingested into Splunk:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table execution_id execution_status jira_ticket
        src_ip risk priority jira_status test_event
| sort jira_ticket
```

Expected Results:

- Three retained investigation records.
- Three unique execution identifiers.
- Execution status FINISHED for all retained records.
- Jira tickets SOCIR-108, SOCIR-109 and SOCIR-110.
- Jira creation HTTP status 201 for all retained records.

## 17. API Integration Validation

| Validation Parameter | Result |
|---|---|
| API Authentication | PASSED |
| API Connectivity | PASSED |
| Workflow Identification | PASSED |
| Historical Execution Retrieval | PASSED |
| Workflow Action Result Extraction | PASSED |
| Historical Response Structure Handling | Implemented |
| Final Baseline Selection | PASSED |
| Final JSON Generation | PASSED |
| Unique Execution ID Validation | PASSED |
| Subsequent Splunk Ingestion | 3/3 SUCCESS |

## 18. Security Considerations

- Shuffle API keys must remain confidential.
- API credentials must not be included in public documentation.
- Authentication headers must not be exposed in screenshots or logs.
- Credential files must be excluded from public repositories.
- API access should follow the principle of least privilege where supported.
- Retrieved investigation records must be reviewed for sensitive information.
- Python source files must be sanitized before public publication.
- Exposed API credentials should be revoked and replaced.

## 19. Integration Limitations

- Python API retrieval was executed through manual script runs.
- Continuous scheduled execution retrieval was not implemented.
- The final dataset contains three selected investigation records.
- Historical development executions were excluded from the final baseline.
- Exact API endpoint paths, request parameters and pagination behavior require verification against the final Python source files.
- API rate-limit handling and production-scale retrieval performance were not validated.
- Live Jira incident lifecycle synchronization was not implemented.
- Historical threat intelligence results do not represent current IP reputation assessments.

## 20. Conclusion

The Shuffle SOAR API integration successfully enabled authenticated workflow identification, completed execution retrieval and investigation data processing using Python.

The updated retrieval and normalization process generated three structured investigation records associated with the final retained Jira incident baseline.

The resulting investigation data was successfully ingested into Splunk Enterprise to support centralized SOC investigation monitoring.

Shuffle API Integration Validation Status: PASSED

Environment: SOC_LAB