# Python-Based Splunk HEC Ingestion

## 1. Overview

Python-based Splunk HTTP Event Collector integration was implemented to ingest normalized Shuffle SOAR investigation records into Splunk Enterprise.

The integration enables centralized monitoring of completed email security investigations, threat intelligence enrichment results, risk classifications, recommended response actions and Jira incident creation outcomes.

## 2. Integration Objectives

- Establish connectivity with Splunk HTTP Event Collector.
- Verify authenticated event submission.
- Read normalized investigation records from a JSON file.
- Submit structured investigation events to Splunk Enterprise.
- Maintain a dedicated investigation index.
- Prevent repeated ingestion of previously processed executions.
- Validate investigation data integrity.
- Support centralized SOC dashboard visualization.

## 3. Integration Configuration

| Parameter | Configuration |
|---|---|
| SIEM Platform | Splunk Enterprise |
| Operating System | Windows 11 |
| Integration Language | Python |
| Ingestion Interface | HTTP Event Collector |
| Communication Protocol | HTTPS |
| HEC Port | 8088 |
| Authentication | HEC Token |
| Target Index | soc_investigations |
| Event Source | shuffle_soar |
| Event Type | soar_investigation |
| Data Format | JSON |
| Environment | SOC_LAB |

## 4. Python Scripts and Supporting Files

| File | Purpose |
|---|---|
| hec_test.py | Verify authenticated HEC event submission |
| shuffle_execution_fetch_updated.py | Retrieve and normalize retained investigation records |
| soar_investigations.json | Store normalized investigation data |
| splunk_investigation_ingestion.py | Process and submit investigation records to Splunk |
| ingested_executions.json | Track previously ingested execution identifiers |
| certificates/cacert.pem | Trusted CA certificate used during connectivity testing |

## 5. Splunk HEC Endpoints

### Health Check Endpoint

```text
https://127.0.0.1:8088/services/collector/health
```

The health endpoint was used to verify HEC service availability.

### Event Submission Endpoint

```text
https://127.0.0.1:8088/services/collector/event
```

The event submission endpoint receives structured investigation events.

The actual HEC authentication token is excluded from this documentation.

## 6. HEC Connectivity Testing

Before ingesting investigation records, connectivity with the local Splunk HEC service was verified.

| Validation Parameter | Result |
|---|---|
| HEC Service Availability | Successful |
| HTTPS Connectivity Test | Successful |
| HTTP Response Status | 200 |
| HEC Health Message | HEC is healthy |
| HEC Health Response Code | 17 |

The successful health response confirmed that the HEC service was available.

The health check alone does not establish successful authenticated event ingestion.

## 7. Authenticated Event Submission Test

Test Script: hec_test.py

A test event was submitted to verify authenticated HEC event ingestion.

| Validation Parameter | Result |
|---|---|
| HEC Token Authentication | Successful |
| Event Submission | Successful |
| HTTP Response Status | 200 |
| HEC Response Code | 0 |
| HEC Response Message | Success |
| Target Index | soc_investigations |
| Test Event Source | hec_connectivity_test |

The submitted connectivity test event was subsequently verified through Splunk Search.

### Connectivity Test Verification

```spl
index=soc_investigations source="hec_connectivity_test"
| table _time event_type environment message test_event
```

The connectivity test event is separate from the three retained investigation records.

## 8. Investigation Ingestion Architecture

```text
Shuffle SOAR Cloud
        |
        v
Shuffle API Retrieval
        |
        v
Python Data Normalization
        |
        v
soar_investigations.json
        |
        v
splunk_investigation_ingestion.py
        |
        +---- Check Previously Ingested Execution IDs
        |
        v
Authenticated HTTPS Event Submission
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

## 9. Investigation Input Data

Input File: soar_investigations.json

The normalized JSON file contains the final three retained investigation records.

| Jira Ticket | Source IP | Risk | Test Event |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | False |
| SOCIR-109 | 45.155.205.233 | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | True |

Each record contains execution metadata, email security information, threat intelligence findings, risk assessment information and Jira incident creation results.

## 10. HEC Event Structure

The following example illustrates the logical structure of a JSON event submitted to Splunk HEC.

```json
{
    "index": "soc_investigations",
    "source": "shuffle_soar",
    "event": {
        "event_type": "soar_investigation",
        "environment": "SOC_LAB",
        "test_event": false,
        "execution_status": "FINISHED",
        "src_ip": "76.223.180.104",
        "abuse_score": 0,
        "total_reports": 0,
        "vt_malicious": 0,
        "vt_suspicious": 0,
        "risk": "Low",
        "priority": "Low",
        "jira_ticket": "SOCIR-108",
        "jira_status": 201
    }
}
```

This is a simplified illustrative HEC payload containing selected investigation fields. It is not a verbatim copy of the complete request generated by the final Python script.

## 11. Investigation Ingestion Process

Main Script: splunk_investigation_ingestion.py

The logical ingestion process includes:

1. Read the normalized investigation JSON file.
2. Load previously ingested execution identifiers.
3. Identify investigation records that have not been processed.
4. Prepare structured HEC event data.
5. Submit new investigation records through authenticated HTTPS requests.
6. Evaluate event submission results.
7. Record successfully ingested execution identifiers.
8. Skip previously ingested investigation records.
9. Review the ingestion summary.
10. Verify stored investigation events through Splunk Search.

## 12. First Investigation Ingestion Run

The first final investigation ingestion run successfully processed all three retained investigation records.

| Parameter | Result |
|---|---|
| Target Index | soc_investigations |
| Input Records | 3 |
| Successfully Ingested | 3 |
| Failed Records | 0 |
| Observed Ingestion Success Rate | 100% |

### Individual Investigation Results

| Jira Ticket | Ingestion Result |
|---|---|
| SOCIR-108 | SUCCESS |
| SOCIR-109 | SUCCESS |
| SOCIR-110 | SUCCESS |

## 13. Second Investigation Ingestion Run

The ingestion script was executed again using the same normalized investigation dataset.

The duplicate prevention mechanism identified the previously ingested execution identifiers and skipped all three records.

| Parameter | Result |
|---|---|
| Input Records | 3 |
| Previously Ingested Records Skipped | 3 |
| Newly Ingested Records | 0 |
| Duplicate Prevention Test | PASSED |

## 14. Duplicate Prevention State File

State File: ingested_executions.json

The local state file maintains previously ingested execution identifiers.

This mechanism prevents repeated submission of investigation records already recorded as successfully ingested.

Duplicate prevention implementation and limitations are documented separately.

## 15. Splunk Investigation Verification

The following SPL query can be used to review the final retained investigation records:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table execution_id execution_status jira_ticket
        src_ip risk priority jira_status test_event
| sort jira_ticket
```

Expected Results:

- Three retained investigation events.
- Three unique execution identifiers.
- Three unique Jira incident identifiers.
- One Low risk investigation.
- One Medium risk investigation.
- One High risk investigation.
- Two simulated investigations.
- One non-test investigation.

## 16. Investigation Data Integrity Validation

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS total_records
        dc(execution_id) AS unique_executions
        dc(src_ip) AS unique_source_ips
        dc(jira_ticket) AS unique_jira_tickets
| eval duplicate_records=total_records-unique_executions
```

### Validated Results

| Field | Result |
|---|---|
| total_records | 3 |
| unique_executions | 3 |
| unique_source_ips | 3 |
| unique_jira_tickets | 3 |
| duplicate_records | 0 |

## 17. Duplicate Investigation Verification

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS event_count by execution_id
| where event_count > 1
```

Expected Result: No matching duplicate execution records.

The retained investigation baseline successfully passed duplicate event validation.

## 18. HTTPS Certificate Verification

The local Splunk HEC endpoint uses HTTPS.

During initial connectivity testing, Python encountered a certificate hostname mismatch when connecting through the local IP address.

The local Splunk server certificate fingerprint was verified, and a connectivity testing approach using a trusted CA certificate and the verified certificate fingerprint was successfully established.

Detailed certificate troubleshooting and verification procedures are documented in SSL-Certificate-Verification.md.

The exact certificate verification configuration used by each final Python script requires source-code verification.

## 19. Dashboard Integration

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

The ingested investigation records support the following dashboard panels:

- Total Investigations
- Jira Tickets Created
- Duplicate Events
- High Risk Investigations
- Medium Risk Investigations
- Low Risk Investigations
- Risk Distribution
- Investigation Type
- VirusTotal Analysis
- AbuseIPDB Analysis
- SOAR_Email_Header_Analysis
- Email Authentication Analysis
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions
- Jira Incident Tracking

## 20. HEC Ingestion Validation Results

| Validation Parameter | Result |
|---|---|
| HEC Service Availability | PASSED |
| HEC Health Check | PASSED |
| Authenticated Test Event Submission | PASSED |
| Test Event Search Verification | PASSED |
| Normalized Investigation Input | 3 Records |
| First Investigation Ingestion | 3/3 SUCCESS |
| Second Investigation Ingestion | 3/3 SKIPPED |
| Unique Execution ID Validation | PASSED |
| Unique Jira Ticket Validation | PASSED |
| Duplicate Stored Investigation Events | 0 |
| Dashboard Data Verification | PASSED |
| Investigation Baseline Validation | 8/8 PASSED |

## 21. Security Considerations

- HEC authentication tokens must remain confidential.
- Authentication headers must not be exposed in public documentation.
- HTTPS certificate verification should be maintained.
- Private certificate keys must not be published.
- HEC token permissions should be restricted to required indexes.
- Normalized investigation data must be reviewed before public sharing.
- Local ingestion state files must be protected against unauthorized modification.
- Python scripts must be sanitized before GitHub publication.
- Credential files must be excluded from public repositories.

## 22. Integration Limitations

- The retained dataset consists of three selected investigation records.
- Python ingestion was executed through manual script runs.
- Continuous scheduled ingestion was not implemented.
- Duplicate prevention was validated using a local state file.
- Concurrent ingestion and distributed processing were not tested.
- HEC indexer acknowledgment functionality was not validated.
- HTTP 200 and HEC response code 0 indicate successful request acceptance; stored event verification was performed separately through Splunk Search.
- Exact request timeout, retry behavior and error handling require final source-code verification.
- Production-scale ingestion performance was not evaluated.
- Live Jira incident lifecycle synchronization was not implemented.

## 23. Conclusion

The Python-based Splunk HEC integration successfully enabled normalized Shuffle SOAR investigation records to be ingested into Splunk Enterprise.

All three retained investigation records were successfully submitted and verified through Splunk Search.

A repeated ingestion run skipped all three previously processed records, and subsequent validation confirmed zero duplicate investigation events in the retained dataset.

The integration supports centralized SOC monitoring, threat intelligence visualization, investigation risk assessment and Jira incident creation visibility.

Splunk HEC Ingestion Validation Status: PASSED

Environment: SOC_LAB