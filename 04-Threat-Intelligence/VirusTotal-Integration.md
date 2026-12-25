# VirusTotal Threat Intelligence Integration

## 1. Overview

VirusTotal was integrated with Shuffle SOAR Cloud to perform automated source IP reputation analysis during email security investigations.

The integration provides threat intelligence information that supports IOC investigation, risk assessment and SOC incident triage.

## 2. Integration Configuration

| Parameter | Configuration |
|---|---|
| Threat Intelligence Platform | VirusTotal |
| SOAR Platform | Shuffle SOAR Cloud |
| Workflow | SOC_Phishing_Email_Investigation |
| Action Name | VirusTotal_Enrichment |
| Authentication | API Key |
| Integration Type | Automated API Integration |
| IOC Type | Source IP Address |
| Environment | SOC_LAB |
| Incident Management | Jira Cloud |
| SIEM Platform | Splunk Enterprise |

## 3. Integration Objectives

- Automate source IP reputation analysis.
- Retrieve security engine analysis results.
- Identify malicious and suspicious IP reputation indicators.
- Provide threat intelligence context for risk assessment.
- Include enrichment results in Jira investigation reports.
- Centralize threat intelligence visibility in Splunk.

## 4. Integration Workflow

```text
Email Security Investigation
        |
        v
IOC_Extraction
        |
        v
AbuseIPDB_Enrichment
        |
        v
VirusTotal_Enrichment
        |
        v
Risk_Classification
        |
        v
Jira_Incident_Creation
```

Completed Shuffle execution records are subsequently retrieved through the Shuffle API, normalized using Python and ingested into Splunk HEC.

## 5. VirusTotal Authentication

VirusTotal API authentication was configured within Shuffle SOAR using an API key.

The configured authentication enables the workflow to retrieve reputation information for the source IP address extracted during IOC processing.

The actual API key is excluded from this documentation for security purposes.

## 6. Threat Intelligence Fields

| Field | Description |
|---|---|
| malicious | Number of security engines reporting malicious results |
| suspicious | Number of security engines reporting suspicious results |
| harmless | Number of security engines reporting harmless results |
| undetected | Number of engines without a detection or classification |
| timeout | Number of engines returning timeout results |

These results provide reputation context and should not be treated as independent proof of phishing activity.

## 7. Normalized Splunk Fields

The Python normalization process converts VirusTotal enrichment results into structured investigation fields.

| VirusTotal Field | Normalized Field |
|---|---|
| malicious | vt_malicious |
| suspicious | vt_suspicious |
| harmless | vt_harmless |
| undetected | vt_undetected |
| timeout | vt_timeout |

The normalized fields are stored in the soc_investigations Splunk index.

## 8. Validated Investigation Results

| Parameter | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| Source IP | 76.223.180.104 | 45.155.205.233 | 185.220.101.1 |
| Malicious | 0 | 16 | 13 |
| Suspicious | 0 | 0 | 5 |
| Harmless | 55 | 43 | 47 |
| Final Risk | Low | High | Medium |
| Test Event | False | True | True |
| Enrichment Status | SUCCESS | SUCCESS | SUCCESS |

## 9. Investigation Findings

### 9.1 SOCIR-108 — Low Risk

- Source IP: 76.223.180.104
- Mail Server: Amazon SES
- Malicious Results: 0
- Suspicious Results: 0
- Harmless Results: 55
- Final Risk Classification: Low

The recorded VirusTotal results contained no malicious or suspicious engine detections.

This does not independently establish that the email or source IP is safe.

### 9.2 SOCIR-109 — High Risk

- Source IP: 45.155.205.233
- Malicious Results: 16
- Suspicious Results: 0
- Harmless Results: 43
- Final Risk Classification: High
- Investigation Type: Simulated

The recorded VirusTotal results contained multiple malicious engine detections, providing reputation context for further investigation.

### 9.3 SOCIR-110 — Medium Risk

- Source IP: 185.220.101.1
- Malicious Results: 13
- Suspicious Results: 5
- Harmless Results: 47
- Final Risk Classification: Medium
- Investigation Type: Simulated

The recorded VirusTotal results contained malicious and suspicious engine detections.

Additional IOC validation and related log investigation were recommended.

## 10. Splunk Investigation Search

The following SPL query can be used to review normalized VirusTotal investigation results:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip vt_malicious vt_suspicious
        vt_harmless vt_undetected vt_timeout risk test_event
| sort jira_ticket
```

## 11. Dashboard Integration

VirusTotal enrichment results are displayed in the SOC - Email Phishing Investigation Dashboard.

Dashboard Tab: SOAR & Incident Response

Relevant Panels:

- VirusTotal Analysis
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions

These panels provide centralized visibility into source IP reputation and associated investigation results.

## 12. Jira Incident Integration

VirusTotal enrichment findings are included in the IOC AND THREAT INTELLIGENCE ANALYSIS section of the automated Jira investigation report.

The retained Jira incidents containing VirusTotal enrichment information are:

- SOCIR-108
- SOCIR-109
- SOCIR-110

All three Jira incident creation requests returned HTTP status code 201.

## 13. Integration Validation

| Validation Parameter | Result |
|---|---|
| VirusTotal Authentication | Successful |
| Automated IP Enrichment | Successful |
| Retained Enrichment Records | 3 |
| Successful Enrichment Actions | 3 |
| Python Data Normalization | PASSED |
| Splunk Data Ingestion | PASSED |
| Threat Intelligence Baseline Validation | PASSED |

## 14. Security Considerations

- VirusTotal API keys must remain confidential.
- Authentication credentials must not be committed to GitHub.
- Sensitive configuration details must be redacted from screenshots.
- Threat intelligence results must be interpreted alongside other investigation evidence.
- IP blocking should require analyst validation and authorization.
- Sensitive organizational data should not be submitted to external threat intelligence services without authorization.

## 15. Integration Limitations

- VirusTotal results represent investigation-time reputation snapshots.
- External API availability and rate limits may affect enrichment.
- Zero malicious detections do not guarantee that an IOC is safe.
- Malicious detections do not independently confirm that an email is phishing.
- The retained dataset consists of three selected investigations.
- File hash, URL and attachment scanning were not implemented as part of this integration.
- Automated IP blocking was not implemented.

## 16. Conclusion

The VirusTotal integration successfully enabled automated source IP reputation enrichment within the Shuffle SOAR investigation workflow.

All three retained investigation records contained successfully retrieved VirusTotal enrichment results.

Integration with Jira Cloud, Python and Splunk Enterprise provides structured threat intelligence visibility to support SOC analyst investigation and incident triage.

Integration Validation Status: PASSED