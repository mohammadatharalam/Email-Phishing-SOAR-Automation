# Splunk HTTP Event Collector (HEC) Configuration

## 1. Overview

Splunk HTTP Event Collector (HEC) was configured to ingest normalized investigation data retrieved from Shuffle SOAR using Python.

This integration enables centralized monitoring of email investigations, threat intelligence findings, risk classifications, recommended response actions and Jira incident creation results.

## 2. Configuration Details

| Parameter | Configuration |
|---|---|
| SIEM Platform | Splunk Enterprise |
| Operating System | Windows 11 |
| Data Collection Method | HTTP Event Collector |
| Communication Protocol | HTTPS |
| HEC Port | 8088 |
| Authentication | HEC Token |
| Target Index | soc_investigations |
| Event Source | shuffle_soar |
| Event Type | soar_investigation |
| Data Format | JSON |
| Integration Language | Python |
| Environment | SOC_LAB |

## 3. HEC Endpoints

Health Check Endpoint:

```text
https://127.0.0.1:8088/services/collector/health
```

Event Ingestion Endpoint:

```text
https://127.0.0.1:8088/services/collector/event
```

The actual HEC authentication token is excluded from this documentation.

## 4. Integration Architecture

```text
Shuffle SOAR Cloud
        |
        v
Shuffle Execution API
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
Duplicate Execution Check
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

## 5. Python Integration Files

| File | Purpose |
|---|---|
| hec_test.py | Tests HEC connectivity and event submission |
| shuffle_execution_fetch_updated.py | Retrieves and normalizes selected Shuffle investigation executions |
| soar_investigations.json | Stores normalized investigation records |
| splunk_investigation_ingestion.py | Submits normalized investigation records to Splunk HEC |
| ingested_executions.json | Tracks previously ingested execution IDs |

## 6. HTTPS Certificate Verification

During initial connectivity testing, HTTPS certificate validation failed because the default Splunk server certificate did not match the loopback IP address.

The certificate identity was verified by comparing the SHA-256 fingerprint of the Splunk server certificate with the certificate presented by the HEC endpoint.

Certificate-based verification and fingerprint validation were used during connectivity testing.

For production deployments, a trusted certificate with appropriate Subject Alternative Names should be configured.

## 7. HEC Connectivity Validation

The HEC health endpoint returned the following successful response:

```json
{
  "text": "HEC is healthy",
  "code": 17
}
```

HTTP Status Code: 200

The test event submission returned:

```json
{
  "text": "Success",
  "code": 0
}
```

HTTP Status Code: 200

The submitted test event was subsequently verified through Splunk Search.

## 8. Investigation Data Ingestion

Three selected investigation records were normalized and successfully ingested into the soc_investigations index.

| Jira Ticket | Risk Classification | Investigation Type |
|---|---|---|
| SOCIR-108 | Low | Non-test |
| SOCIR-109 | High | Simulated |
| SOCIR-110 | Medium | Simulated |

Historical investigation records associated with deleted Jira tickets were excluded from the retained project dataset.

## 9. Duplicate Prevention

The ingestion script maintains a local execution tracking file named ingested_executions.json.

Before submitting an investigation record, the script checks whether its execution ID has already been ingested.

First Ingestion Execution:

- Total Records: 3
- Successfully Ingested: 3

Second Ingestion Execution:

- Total Records: 3
- Duplicate Records Skipped: 3
- New Records Ingested: 0

This mechanism prevents repeated ingestion of previously tracked execution IDs during normal script reruns.

## 10. Splunk Data Verification

The following SPL query was used to verify investigation ingestion:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS total_events
        dc(execution_id) AS unique_executions
        dc(jira_ticket) AS unique_jira_tickets
        dc(src_ip) AS unique_source_ips
| eval duplicate_events=total_events-unique_executions
```

## 11. Final Validation Results

| Validation Parameter | Result |
|---|---|
| Total Investigation Events | 3 |
| Unique Execution IDs | 3 |
| Unique Jira Tickets | 3 |
| Unique Source IPs | 3 |
| Duplicate Events | 0 |
| Missing Execution IDs | 0 |
| Missing Jira Tickets | 0 |
| Missing Source IPs | 0 |
| Overall Validation | PASSED |

## 12. Security Considerations

- HEC authentication tokens must remain confidential.
- API credentials must not be committed to public repositories.
- Private keys and sensitive certificate material must be excluded from GitHub.
- HTTPS certificate verification should be maintained.
- Sensitive information must be redacted from evidence screenshots.
- HEC tokens should be restricted to the required target index.
- Simulated investigation records must remain distinguishable from non-test records.

## 13. Integration Limitations

- Investigation retrieval and ingestion depend on Python script execution.
- External API availability may affect investigation retrieval.
- Local duplicate tracking depends on the integrity of the execution state file.
- HEC submission success should be verified through indexed search results.
- The retained investigation dataset is limited to three selected Jira incidents.
- Continuous scheduled Python ingestion has not been established by the documented validation.

## 14. Conclusion

The Splunk HEC integration successfully enabled the ingestion of normalized Shuffle SOAR investigation records into Splunk Enterprise.

All three retained investigations were validated successfully, with zero duplicate events and no missing execution IDs, Jira tickets or source IPs.

The integration provides centralized visibility into automated email investigations, threat intelligence enrichment, risk assessment and Jira incident creation through the SOC dashboard.