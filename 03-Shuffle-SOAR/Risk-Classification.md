# Automated Risk Classification and Incident Response

## 1. Overview

The Risk_Classification action in Shuffle SOAR generates investigation risk assessments and recommended response actions for email security events.

The risk classification stage follows IOC extraction and threat intelligence enrichment using VirusTotal and AbuseIPDB.

## 2. Configuration Details

| Parameter | Configuration |
|---|---|
| Workflow | SOC_Phishing_Email_Investigation |
| Action Name | Risk_Classification |
| Platform | Shuffle SOAR Cloud |
| Risk Categories | Low, Medium and High |
| Incident Management | Jira Cloud |
| Investigation Environment | SOC_LAB |

## 3. Risk Assessment Context

The investigation workflow collects the following security information before risk classification:

### Email Authentication

- SPF authentication result
- DKIM authentication result
- DMARC authentication result
- Initial detection severity

### AbuseIPDB Intelligence

- Abuse confidence score
- Total abuse reports
- Source IP reputation
- Infrastructure information

### VirusTotal Intelligence

- Malicious engine results
- Suspicious engine results
- Harmless engine results

These fields provide investigation context. The exact decision conditions and thresholds must be verified against the configured Risk_Classification action before documenting the underlying algorithm.

## 4. Risk Classification Categories

| Risk Classification | Jira Priority | Response Approach |
|---|---|---|
| High | High | Immediate investigation and SOC L2 escalation |
| Medium | Medium | IOC validation and suspicious activity monitoring |
| Low | Low | Routine monitoring and documentation |

## 5. Recommended Response Actions

### 5.1 Low Risk

Recommended Action:

Perform routine monitoring and document investigation findings.

### 5.2 Medium Risk

Recommended Action:

Investigate related logs, validate IOC and monitor suspicious activity.

### 5.3 High Risk

Recommended Action:

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

These actions represent automated response recommendations rather than automatically executed containment activities.

## 6. Validated Investigation Results

| Parameter | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| Source IP | 76.223.180.104 | 45.155.205.233 | 185.220.101.1 |
| Initial Severity | Low | High | Medium |
| SPF | Pass | Fail | Pass |
| DKIM | Pass | Fail | Fail |
| DMARC | Pass | Fail | Fail |
| Abuse Confidence Score | 0 | 0 | 100 |
| Total Abuse Reports | 0 | 0 | 497 |
| VirusTotal Malicious | 0 | 16 | 13 |
| VirusTotal Suspicious | 0 | 0 | 5 |
| VirusTotal Harmless | 55 | 43 | 47 |
| Final Risk | Low | High | Medium |
| Jira Priority | Low | High | Medium |
| Test Event | False | True | True |
| Execution Status | FINISHED | FINISHED | FINISHED |

## 7. Risk Classification Distribution

| Risk Category | Investigation Count | Percentage |
|---|---|---|
| High | 1 | 33.33% |
| Medium | 1 | 33.33% |
| Low | 1 | 33.33% |
| Total | 3 | 100% |

Percentages are rounded.

## 8. Initial Severity vs Final Risk

Splunk assigns preliminary severity based on email authentication results.

Shuffle SOAR subsequently generates the final risk classification through its configured risk assessment action.

These represent separate assessment stages.

Threat intelligence scores should not be interpreted as independent confirmation of phishing activity.

## 9. Risk Classification Validation

The following SPL query was used to validate the stored risk classification and incident priority against the retained investigation baseline:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| eval expected_risk=case(
    jira_ticket="SOCIR-108","Low",
    jira_ticket="SOCIR-109","High",
    jira_ticket="SOCIR-110","Medium",
    true(),"Unknown")
| eval validation_status=if(
    expected_risk!="Unknown" AND
    risk=expected_risk AND
    priority=expected_risk,
    "PASSED","FAILED")
| table jira_ticket src_ip risk priority expected_risk validation_status
| sort jira_ticket
```

### Validation Results

| Jira Ticket | Risk Validation | Recommended Action Validation |
|---|---|---|
| SOCIR-108 | PASSED | PASSED |
| SOCIR-109 | PASSED | PASSED |
| SOCIR-110 | PASSED | PASSED |

All three retained investigations successfully passed the baseline risk classification and recommended action validation checks.

## 10. Jira Incident Integration

The generated risk classification, incident priority and recommended response action are included in the structured Jira investigation report.

The retained Jira incidents are:

- SOCIR-108 — Low Risk
- SOCIR-109 — High Risk
- SOCIR-110 — Medium Risk

All three incident creation requests returned HTTP status code 201.

## 11. Splunk Dashboard Integration

Completed Shuffle investigation results are retrieved through the Shuffle API and normalized using Python.

Risk classification data is submitted to Splunk HEC and stored in the soc_investigations index.

The SOC dashboard provides visibility into:

- High risk investigations
- Medium risk investigations
- Low risk investigations
- Risk classification distribution
- Recommended response actions
- Jira incident creation results

## 12. Limitations

- Medium and High risk investigations were generated through authorized manual testing.
- Threat intelligence results represent historical investigation-time snapshots.
- Email authentication failures do not independently confirm phishing.
- Risk classification does not replace analyst investigation.
- Automated IP blocking and email quarantine are outside the implemented project scope.
- Baseline validation verifies stored classification results rather than independently testing every decision condition in the classification algorithm.

## 13. Conclusion

The implemented risk classification stage demonstrates automated security assessment, risk-based incident prioritization, recommended response generation and centralized SOC investigation monitoring.

All three retained investigation records successfully passed the configured baseline validation checks.