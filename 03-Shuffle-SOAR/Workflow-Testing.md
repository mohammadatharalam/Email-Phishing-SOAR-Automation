# Shuffle SOAR Workflow Testing and Validation

## 1. Overview

Workflow testing was performed to validate the implemented email security investigation and incident response automation in Shuffle SOAR.

The testing focused on IOC extraction, threat intelligence enrichment, risk classification, recommended response generation, Jira incident creation and Splunk investigation data ingestion.

## 2. Testing Environment

| Parameter | Configuration |
|---|---|
| Environment | SOC_LAB |
| SOAR Platform | Shuffle SOAR Cloud |
| Workflow | SOC_Phishing_Email_Investigation |
| SIEM Platform | Splunk Enterprise |
| Threat Intelligence | VirusTotal and AbuseIPDB |
| Incident Management | Jira Cloud |
| Data Integration | Python and Splunk HEC |
| Retained Investigation Records | 3 |

## 3. Testing Objectives

- Validate investigation input processing.
- Verify email header and IOC extraction.
- Validate AbuseIPDB and VirusTotal enrichment.
- Verify Low, Medium and High risk classification results.
- Validate incident priority and recommended response actions.
- Verify automated Jira incident creation.
- Validate Python-based investigation data retrieval.
- Verify Splunk ingestion and duplicate prevention.
- Validate investigation dashboard accuracy.

## 4. Test Case Summary

| Test Case | Jira Ticket | Expected Risk | Actual Risk | Test Event | Result |
|---|---|---|---|---|---|
| TC-01 | SOCIR-108 | Low | Low | False | PASSED |
| TC-02 | SOCIR-109 | High | High | True | PASSED |
| TC-03 | SOCIR-110 | Medium | Medium | True | PASSED |

The Medium and High risk scenarios were generated through controlled manual workflow executions.

## 5. Test Case 01 — Low Risk Investigation

### Investigation Details

| Parameter | Value |
|---|---|
| Jira Ticket | SOCIR-108 |
| Source IP | 76.223.180.104 |
| Mail Server | Amazon SES |
| SPF | Pass |
| DKIM | Pass |
| DMARC | Pass |
| Initial Severity | Low |
| AbuseIPDB Score | 0 |
| Total Abuse Reports | 0 |
| VirusTotal Malicious | 0 |
| VirusTotal Suspicious | 0 |
| Final Risk | Low |
| Jira Priority | Low |
| Test Event | False |

### Recommended Response

Perform routine monitoring and document investigation findings.

### Observed Results

- IOC extraction completed successfully.
- Threat intelligence enrichment completed successfully.
- Risk classification returned Low.
- Jira incident creation returned HTTP 201.
- Shuffle execution status was FINISHED.
- Investigation data was successfully ingested into Splunk.

Final Test Result: PASSED

## 6. Test Case 02 — High Risk Investigation

### Investigation Details

| Parameter | Value |
|---|---|
| Jira Ticket | SOCIR-109 |
| Source IP | 45.155.205.233 |
| Sender | security-alert@example.com |
| Subject | Urgent Password Reset Required |
| SPF | Fail |
| DKIM | Fail |
| DMARC | Fail |
| Initial Severity | High |
| AbuseIPDB Score | 0 |
| Total Abuse Reports | 0 |
| VirusTotal Malicious | 16 |
| VirusTotal Suspicious | 0 |
| Final Risk | High |
| Jira Priority | High |
| Test Event | True |

### Recommended Response

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

### Observed Results

- Manual workflow execution completed successfully.
- IOC extraction completed successfully.
- Threat intelligence enrichment completed successfully.
- Risk classification returned High.
- Jira incident creation returned HTTP 201.
- Shuffle execution status was FINISHED.
- Investigation data was successfully ingested into Splunk.

Final Test Result: PASSED

## 7. Test Case 03 — Medium Risk Investigation

### Investigation Details

| Parameter | Value |
|---|---|
| Jira Ticket | SOCIR-110 |
| Source IP | 185.220.101.1 |
| Sender | notification@example.com |
| Subject | Suspicious Account Verification Email |
| SPF | Pass |
| DKIM | Fail |
| DMARC | Fail |
| Initial Severity | Medium |
| AbuseIPDB Score | 100 |
| Total Abuse Reports | 497 |
| VirusTotal Malicious | 13 |
| VirusTotal Suspicious | 5 |
| Final Risk | Medium |
| Jira Priority | Medium |
| Test Event | True |

### Recommended Response

Investigate related logs, validate IOC and monitor suspicious activity.

### Observed Results

- Manual workflow execution completed successfully.
- IOC extraction completed successfully.
- Threat intelligence enrichment completed successfully.
- Risk classification returned Medium.
- Jira incident creation returned HTTP 201.
- Shuffle execution status was FINISHED.
- Investigation data was successfully ingested into Splunk.

Final Test Result: PASSED

## 8. Workflow Action Validation

| Workflow Action | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| IOC_Extraction | SUCCESS | SUCCESS | SUCCESS |
| AbuseIPDB_Enrichment | SUCCESS | SUCCESS | SUCCESS |
| VirusTotal_Enrichment | SUCCESS | SUCCESS | SUCCESS |
| Risk_Classification | SUCCESS | SUCCESS | SUCCESS |
| Jira_Incident_Creation | SUCCESS | SUCCESS | SUCCESS |
| Execution Status | FINISHED | FINISHED | FINISHED |

## 9. Python Integration Testing

Completed Shuffle execution records were retrieved using the Shuffle API and normalized using Python.

### Data Normalization Results

| Parameter | Result |
|---|---|
| Total Retained Records | 3 |
| Unique Execution IDs | 3 |
| Unique Source IPs | 3 |
| Normalization Status | SUCCESS |
| Output File | soar_investigations.json |

## 10. Splunk Ingestion and Duplicate Prevention Testing

### First Ingestion Execution

| Parameter | Result |
|---|---|
| Total Records | 3 |
| Successfully Ingested | 3 |
| Failed Records | 0 |

### Second Ingestion Execution

| Parameter | Result |
|---|---|
| Total Records | 3 |
| Duplicate Records Skipped | 3 |
| New Records Ingested | 0 |

The local execution tracking mechanism successfully prevented duplicate ingestion during the tested script rerun.

## 11. Final Validation Checklist

| Validation ID | Validation Category | Result |
|---|---|---|
| VAL-01 | Baseline Data Integrity | PASSED |
| VAL-02 | Risk Classification and Priority | PASSED |
| VAL-03 | Test Event Identification | PASSED |
| VAL-04 | Email Header and Authentication Data | PASSED |
| VAL-05 | IOC and Threat Intelligence Data | PASSED |
| VAL-06 | Jira Incident Creation | PASSED |
| VAL-07 | Recommended Response Actions | PASSED |
| VAL-08 | Execution Status and Record Uniqueness | PASSED |

All eight baseline validation checks were successfully completed.

## 12. Final Testing Results

| Metric | Result |
|---|---|
| Retained Investigation Scenarios | 3 |
| Passed Investigation Scenarios | 3 |
| Failed Investigation Scenarios | 0 |
| Completed Shuffle Executions | 3 |
| Jira Tickets Created | 3 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Simulated Investigations | 2 |
| Non-test Investigations | 1 |
| Duplicate Splunk Events | 0 |
| Baseline Validation Checks Passed | 8/8 |

## 13. Testing Evidence

Supporting evidence includes:

- Shuffle workflow configuration screenshots.
- Completed workflow execution results.
- Threat intelligence enrichment results.
- Jira incident creation evidence.
- Python normalization and ingestion outputs.
- Splunk investigation validation results.
- SOC dashboard screenshots.

Sensitive credentials and webhook endpoints must be redacted before publishing evidence.

## 14. Testing Limitations

- Testing was performed within a controlled SOC lab environment.
- Only three selected investigation records were retained for final validation.
- Medium and High risk scenarios were manually initiated.
- Manual workflow testing does not independently validate scheduled Splunk webhook triggering.
- Threat intelligence results represent investigation-time snapshots.
- Baseline validation does not establish real-world phishing detection accuracy.
- External API failure handling and production-scale performance were not comprehensively tested.
- Automated containment and email quarantine were not implemented.
- Jira incident creation was validated, but live incident lifecycle synchronization was not implemented.

## 15. Conclusion

The implemented Shuffle SOAR workflow successfully demonstrated automated email security investigation, IOC enrichment, risk classification, recommended response generation and Jira incident creation.

All three retained investigation scenarios and eight baseline validation checks passed successfully.

Python integration and Splunk HEC ingestion provided centralized investigation visibility with zero duplicate events in the validated dataset.

Final Workflow Testing Status: PASSED

Environment: SOC_LAB