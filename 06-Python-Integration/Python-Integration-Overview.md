# Python Integration Overview

## 1. Overview

Python was integrated into the automated email security investigation project to retrieve completed Shuffle SOAR execution records, normalize investigation data and ingest structured investigation results into Splunk Enterprise.

The integration extends the existing Splunk, Shuffle SOAR and Jira workflow by providing centralized visibility into completed investigation outcomes.

## 2. Integration Objectives

- Establish authenticated connectivity with the Shuffle API.
- Retrieve completed workflow execution records.
- Extract email security investigation information.
- Normalize threat intelligence enrichment results.
- Extract risk classifications and Jira incident creation results.
- Generate structured JSON investigation records.
- Ingest normalized records through Splunk HEC.
- Prevent duplicate investigation event ingestion.
- Support centralized SOC dashboard monitoring.

## 3. Development Environment

| Parameter | Configuration |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python |
| Python Version | 3.15.2 |
| Development Environment | Visual Studio Code |
| SOAR Platform | Shuffle SOAR Cloud |
| SIEM Platform | Splunk Enterprise |
| Incident Management | Jira Cloud |
| Data Format | JSON |
| Ingestion Interface | Splunk HTTP Event Collector |
| Environment | SOC_LAB |

## 4. Python Integration Architecture

```text
Shuffle SOAR Cloud
        |
        v
Shuffle API
        |
        v
Python Execution Retrieval
        |
        v
Investigation Data Normalization
        |
        v
soar_investigations.json
        |
        v
Python HEC Ingestion
        |
        +---- Duplicate Prevention State File
        |
        v
Splunk HTTP Event Collector
        |
        v
soc_investigations Index
        |
        v
SOC Investigation Dashboard
```

Python retrieves completed execution records directly from Shuffle SOAR through its API.

Jira incident creation information is extracted from the corresponding Shuffle execution results rather than retrieved directly from the Jira API.

## 5. Python Scripts

| Script | Purpose |
|---|---|
| shuffle_api_test.py | Verify authenticated Shuffle API connectivity |
| hec_test.py | Verify Splunk HEC event submission |
| shuffle_execution_fetch.py | Initial workflow execution retrieval and normalization development |
| shuffle_execution_fetch_updated.py | Retrieve and normalize the retained investigation baseline |
| splunk_investigation_ingestion.py | Submit normalized investigation records to Splunk and prevent duplicate ingestion |

The updated execution retrieval script and investigation ingestion script represent the final retained investigation data processing workflow.

Earlier script versions were retained during development and troubleshooting.

## 6. Python Libraries and Technologies

The integration uses Python HTTP communication, JSON processing and local file handling capabilities.

| Library or Technology | Purpose |
|---|---|
| requests | HTTP API communication and connectivity testing |
| urllib3 | HTTPS connectivity and certificate fingerprint verification testing |
| JSON Processing | Parse API responses and generate structured investigation records |
| Local File Handling | Store normalized records and ingestion state |

Exact script-level dependencies should be verified against the final Python source files before generating a requirements file.

## 7. Shuffle API Connectivity

Authenticated Shuffle API connectivity was successfully established using an API key.

The connectivity test returned HTTP status code 200 and identified the configured investigation workflow.

Workflow Name: SOC_Phishing_Email_Investigation

Completed execution records were retrieved for investigation processing.

The final retained dataset was restricted to the three selected investigation records associated with SOCIR-108, SOCIR-109 and SOCIR-110.

## 8. Investigation Data Normalization

The normalization process extracts investigation information from completed Shuffle workflow execution results.

### Execution Information

- Execution identifier
- Execution status
- Execution timestamp
- Environment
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

### Incident Information

- Final risk classification
- Incident priority
- Recommended response action
- Jira incident key
- Jira creation HTTP status

The normalization process produces structured investigation records suitable for Splunk indexing and dashboard visualization.

## 9. Normalized Investigation Output

Output File: soar_investigations.json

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

## 10. Splunk HEC Integration

The normalized investigation records are submitted to Splunk Enterprise through the HTTP Event Collector interface.

| Parameter | Configuration |
|---|---|
| HEC Protocol | HTTPS |
| HEC Port | 8088 |
| Authentication | HEC Token |
| Target Index | soc_investigations |
| Event Source | shuffle_soar |
| Event Type | soar_investigation |
| Data Format | JSON |

HEC connectivity and event submission were successfully verified before the final investigation data ingestion.

## 11. SSL Certificate Verification

The local Splunk HEC endpoint uses HTTPS with a locally configured Splunk certificate.

During connectivity testing, certificate verification encountered a hostname mismatch when connecting through the local IP address.

The certificate fingerprint was verified against the local Splunk server certificate.

A certificate verification approach using the trusted CA certificate and the verified certificate fingerprint was successfully tested.

The HEC health endpoint returned HTTP status code 200.

Certificate verification implementation details are documented separately.

## 12. Duplicate Prevention

The investigation ingestion process uses a local state file to track previously ingested execution identifiers.

State File: ingested_executions.json

The duplicate prevention mechanism avoids repeated ingestion of investigation records that have already been recorded as successfully submitted.

### First Ingestion Run

| Parameter | Result |
|---|---|
| Input Records | 3 |
| Successfully Ingested | 3 |
| Failed Records | 0 |

### Second Ingestion Run

| Parameter | Result |
|---|---|
| Input Records | 3 |
| Previously Ingested Records Skipped | 3 |
| Newly Ingested Records | 0 |

Subsequent Splunk validation confirmed that the retained investigation dataset contained no duplicate investigation events.

## 13. Retained Investigation Baseline

| Jira Ticket | Source IP | Risk | Test Event |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | False |
| SOCIR-109 | 45.155.205.233 | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | True |

All three records were successfully normalized and ingested into Splunk Enterprise.

## 14. Splunk Investigation Verification

The following SPL query can be used to review the ingested investigation records:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table execution_id jira_ticket src_ip
        risk priority execution_status
        jira_status test_event
| sort jira_ticket
```

Duplicate investigation records can be checked using:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count by execution_id
| where count > 1
```

Expected Result: No duplicate execution records.

## 15. Dashboard Integration

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

The normalized investigation records support dashboard visualization of:

- Total investigations
- Jira tickets created
- Duplicate investigation events
- Risk classification distribution
- Investigation type distribution
- Email authentication results
- VirusTotal enrichment results
- AbuseIPDB enrichment results
- IOC and threat intelligence information
- Recommended response actions
- Jira incident creation outcomes

## 16. Integration Validation Results

| Validation Parameter | Result |
|---|---|
| Shuffle API Connectivity | PASSED |
| Execution Retrieval | PASSED |
| Investigation Data Normalization | PASSED |
| HEC Connectivity | PASSED |
| HEC Event Submission | PASSED |
| Final Investigation Ingestion | 3/3 SUCCESS |
| Duplicate Prevention Test | PASSED |
| Duplicate Stored Investigation Events | 0 |
| Dashboard Data Verification | PASSED |
| Investigation Baseline Validation | 8/8 PASSED |

## 17. Security Considerations

- Shuffle API keys and Splunk HEC tokens must remain confidential.
- Authentication credentials must not be hardcoded in publicly shared scripts.
- Credential files must be excluded from public repositories.
- HTTPS certificate verification should be maintained.
- Private certificate keys must not be published.
- Investigation JSON files must be reviewed for sensitive information.
- Python scripts and configuration files must be sanitized before GitHub publication.
- Local ingestion state files must be protected against unauthorized modification.

## 18. Integration Limitations

- The retained dataset consists of three selected investigation records.
- Python retrieval and ingestion were executed and validated through manual script runs.
- Continuous scheduled Python execution was not implemented.
- Live Jira incident lifecycle synchronization was not implemented.
- Duplicate prevention was validated using the local ingestion state file.
- Distributed ingestion and concurrent execution scenarios were not tested.
- Production-scale ingestion performance was not evaluated.
- Historical threat intelligence results do not represent current IP reputation assessments.

## 19. Conclusion

The Python integration successfully enabled completed Shuffle SOAR investigation records to be retrieved, normalized and ingested into Splunk Enterprise.

All three retained investigation records were successfully processed, and duplicate prevention was verified through a repeated ingestion run.

The integration provides centralized visibility into email security investigations, threat intelligence findings, risk classifications, recommended response actions and Jira incident creation outcomes.

Python Integration Validation Status: PASSED

Environment: SOC_LAB