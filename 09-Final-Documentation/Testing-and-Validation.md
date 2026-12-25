# Testing and Validation Report

## 1. Testing Objective

The objective of testing was to validate the functionality, integration, security configuration, data integrity, and investigation traceability of the SOAR EDE project within a controlled SOC laboratory environment.

## 2. Integration Testing

| Test | Expected Result | Observed Result | Status |
|---|---|---|---|
| Splunk HEC connectivity | Successful connection | HTTP 200 | PASS |
| HEC health check | Healthy collector | HEC is healthy | PASS |
| Shuffle API connectivity | Successful API response | HTTP 200 | PASS |
| Shuffle workflow retrieval | Configured workflow available | One workflow retrieved | PASS |
| Webhook integration | Successful workflow execution | Workflow executed successfully | PASS |
| VirusTotal enrichment | Successful IP enrichment | Successful API response | PASS |
| AbuseIPDB enrichment | Successful IP enrichment | Successful API response | PASS |
| Jira incident creation | HTTP 201 | HTTP 201 for three incidents | PASS |
| Python normalization | Three approved records | Three records normalized | PASS |
| Splunk ingestion | Successful record ingestion | Three records ingested | PASS |
| Duplicate prevention | Previously ingested records skipped | Three records skipped | PASS |

## 3. SOAR Workflow Validation

The following workflow actions were successfully validated:

| Workflow Action | Execution Result |
|---|---|
| IOC_Extraction | SUCCESS |
| AbuseIPDB_Enrichment | SUCCESS |
| VirusTotal_Enrichment | SUCCESS |
| Risk_Classification | SUCCESS |
| Jira_Incident_Creation | SUCCESS |

The three retained investigations were associated with completed SOAR executions.

## 4. Investigation Test Cases

### Test Case 01 – Low-Risk Investigation

| Parameter | Result |
|---|---|
| Jira Ticket | SOCIR-108 |
| Investigation Type | Non-test |
| SPF | PASS |
| DKIM | PASS |
| DMARC | PASS |
| Risk Classification | Low |
| Priority | Low |
| Jira Creation Status | HTTP 201 |
| Result | PASS |

The investigation produced a routine monitoring and documentation recommendation.

### Test Case 02 – High-Risk Investigation

| Parameter | Result |
|---|---|
| Jira Ticket | SOCIR-109 |
| Investigation Type | Simulated |
| SPF | FAIL |
| DKIM | FAIL |
| DMARC | FAIL |
| Risk Classification | High |
| Priority | High |
| Jira Creation Status | HTTP 201 |
| Result | PASS |

The investigation produced an immediate investigation and SOC L2 escalation recommendation.

### Test Case 03 – Medium-Risk Investigation

| Parameter | Result |
|---|---|
| Jira Ticket | SOCIR-110 |
| Investigation Type | Simulated |
| SPF | PASS |
| DKIM | FAIL |
| DMARC | FAIL |
| Risk Classification | Medium |
| Priority | Medium |
| Jira Creation Status | HTTP 201 |
| Result | PASS |

The investigation produced a recommendation to investigate related logs, validate indicators, and monitor suspicious activity.

The medium-risk result was obtained through a manually supplied SOAR test input. It does not establish that the Splunk detection rule independently classified the same email as medium risk.

## 5. Threat Intelligence Validation

| Metric | Low Risk | High Risk | Medium Risk |
|---|---:|---:|---:|
| VirusTotal Malicious | 0 | 16 | 13 |
| VirusTotal Suspicious | 0 | 0 | 5 |
| VirusTotal Harmless | 55 | 43 | 47 |
| VirusTotal Undetected | 37 | 33 | 27 |
| VirusTotal Timeout | 0 | 0 | 0 |
| AbuseIPDB Confidence Score | 0 | 0 | 100 |
| AbuseIPDB Total Reports | 0 | 0 | 497 |

The normalized threat intelligence values were validated against the retained investigation results.

These values represent historical snapshots. A zero abuse confidence score does not establish that an IP address is safe, and a high score does not independently confirm phishing.

## 6. Investigation Data Integrity

| Validation Metric | Expected | Observed | Status |
|---|---:|---:|---|
| Investigation records | 3 | 3 | PASS |
| Unique execution IDs | 3 | 3 | PASS |
| Unique source IPs | 3 | 3 | PASS |
| Unique Jira tickets | 3 | 3 | PASS |
| Duplicate investigation records | 0 | 0 | PASS |
| Missing required fields | 0 | 0 | PASS |
| Low-risk investigations | 1 | 1 | PASS |
| Medium-risk investigations | 1 | 1 | PASS |
| High-risk investigations | 1 | 1 | PASS |
| Simulated investigations | 2 | 2 | PASS |
| Non-test investigations | 1 | 1 | PASS |

## 7. Duplicate Prevention Testing

The initial ingestion successfully submitted three investigation records.

A subsequent execution identified all three execution IDs as previously ingested and skipped them.

| Metric | Initial Ingestion | Subsequent Execution |
|---|---:|---:|
| Records processed | 3 | 3 |
| Records successfully submitted | 3 | 0 |
| Duplicate records skipped | 0 | 3 |
| Failed records | 0 | 0 |

The final Splunk investigation index contained three unique retained investigation records and zero duplicates.

The final migration safety guard restricts processing to previously tracked baseline execution IDs. Ingestion of new investigation records requires configuration changes.

## 8. Python Security and Configuration Validation

| Validation | Result |
|---|---|
| Python script compilation | PASS |
| External private directory configuration | PASS |
| Environment variable configuration | PASS |
| Windows CLIXML credential retrieval | PASS |
| Splunk HEC certificate verification | PASS |
| Certificate fingerprint verification | PASS |
| Shuffle API connectivity | PASS |
| Investigation normalization | PASS |
| Ingestion state integrity | PASS |
| Duplicate prevention after migration | PASS |
| Python dependency consistency | PASS |

The migration validation preserved the existing investigation baseline without submitting additional investigation records.

Fresh installation in an independent environment was not tested.

## 9. Dashboard Validation

The SOC dashboard contains 23 panels across two tabs.

| Dashboard Component | Panels |
|---|---:|
| SOC Overview | 7 |
| SOAR & Incident Response | 16 |
| Total | 23 |

The following dashboard validation activities were completed:

- Raw versus unique email event count reconciliation
- Email authentication comparison
- Duplicate email group verification
- Investigation KPI validation
- Risk and investigation type validation
- Threat intelligence validation
- Email header and authentication validation
- IOC and network metadata validation
- Recommended action validation
- Jira incident creation tracking validation
- Investigation execution traceability validation

The email security index contained five raw email events representing two unique email records.

The investigation index contained three unique retained investigation records.

Dashboard configuration backup syntax, visualization references, data source references, and recorded export integrity were also validated.

Dashboard restoration into an independent environment was not performed.

## 10. Jira Incident Status Validation

| Jira Ticket | Priority | Creation Result | Final Observed Status |
|---|---|---|---|
| SOCIR-108 | Low | HTTP 201 | Done |
| SOCIR-109 | High | HTTP 201 | Done |
| SOCIR-110 | Medium | HTTP 201 | Done |

All three incidents were successfully created and were observed in Done status during the final Jira review.

Automatic incident closure was not established. Splunk tracks incident creation results rather than live Jira lifecycle status.

## 11. Evidence Inventory

| Evidence Category | Available Files |
|---|---:|
| Private evidence files | 43 |
| Selected public evidence candidates | 9 |
| Evidence index | Available |

The evidence inventory includes implementation screenshots, investigation validation results, Python integration evidence, and dashboard exports.

Selected public screenshots were manually prepared for publication. Final visual security review remains required. The dashboard PDF is not approved for publication until its sanitization is confirmed.

## 12. Testing Limitations

- Testing was conducted within a controlled SOC laboratory.
- Two retained investigations were manually simulated.
- The non-test investigation does not establish confirmed phishing.
- Validation demonstrates expected laboratory results rather than production detection accuracy.
- False-positive and false-negative rates were not measured.
- Production-scale performance was not evaluated.
- Continuous scheduled Python ingestion was not tested.
- Concurrent ingestion and exactly-once delivery were not established.
- Automated containment and remediation were not implemented.
- Live Jira lifecycle synchronization was not implemented.
- Final repository publication security verification remains pending.

## 13. Final Testing Conclusion

The implemented SIEM, SOAR, threat intelligence, Jira, Python, and dashboard components successfully met the defined laboratory validation objectives.

The final retained investigation baseline consists of three unique investigation records, three successfully created Jira incidents, and zero duplicate investigation records.

The testing results demonstrate functional integration and investigation traceability within the defined laboratory scope.