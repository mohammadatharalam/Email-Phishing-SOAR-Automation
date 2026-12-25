# AbuseIPDB Threat Intelligence Integration

## 1. Overview

AbuseIPDB was integrated with Shuffle SOAR Cloud to automate source IP reputation analysis during email security investigations.

The integration retrieves IP abuse confidence scores, historical abuse reports and infrastructure information to support SOC investigation, IOC validation and incident triage.

## 2. Integration Configuration

| Parameter | Configuration |
|---|---|
| Threat Intelligence Platform | AbuseIPDB |
| SOAR Platform | Shuffle SOAR Cloud |
| Workflow | SOC_Phishing_Email_Investigation |
| Action Name | AbuseIPDB_Enrichment |
| Application | AbuseIPDB |
| Operation | Get check ip |
| Authentication | API Key |
| IOC Type | Source IP Address |
| Integration Type | Automated API Integration |
| Environment | SOC_LAB |
| Incident Management | Jira Cloud |
| SIEM Platform | Splunk Enterprise |

## 3. Integration Objectives

- Automate source IP reputation checks.
- Retrieve abuse confidence scores and historical abuse reports.
- Identify associated infrastructure information.
- Provide additional context for risk assessment.
- Include threat intelligence findings in Jira investigation reports.
- Centralize investigation results in Splunk Enterprise.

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

## 5. AbuseIPDB Authentication

AbuseIPDB API authentication was configured within Shuffle SOAR using an API key.

The Get check ip operation receives the source IP address extracted during IOC processing and retrieves the associated reputation and infrastructure information.

The actual API key is excluded from this documentation.

## 6. Threat Intelligence Fields

| Field | Description |
|---|---|
| abuseConfidenceScore | Confidence score associated with reported IP abuse |
| totalReports | Total abuse reports returned by the API |
| isp | Internet service provider |
| domain | Associated domain |
| countryCode | Country code associated with the IP |
| usageType | Infrastructure usage category |

The abuse confidence score ranges from 0 to 100.

A higher score indicates greater confidence that the IP has been associated with reported abusive activity.

A score of zero does not independently establish that an IP address is safe.

## 7. Normalized Splunk Fields

The Python normalization process converts AbuseIPDB enrichment results into structured investigation fields.

| AbuseIPDB Field | Normalized Field |
|---|---|
| abuseConfidenceScore | abuse_score |
| totalReports | total_reports |
| isp | isp |
| domain | domain |
| countryCode | country |
| usageType | usage_type |

The normalized investigation records are stored in the soc_investigations Splunk index.

## 8. Validated Investigation Results

| Parameter | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| Source IP | 76.223.180.104 | 45.155.205.233 | 185.220.101.1 |
| Abuse Confidence Score | 0 | 0 | 100 |
| Total Abuse Reports | 0 | 0 | 497 |
| Domain | amazon.com | cloud.ru | artikel10.org |
| Country Code | US | RU | DE |
| Final Risk | Low | High | Medium |
| Test Event | False | True | True |
| Enrichment Status | SUCCESS | SUCCESS | SUCCESS |

## 9. Investigation Findings

### 9.1 SOCIR-108 — Low Risk

| Parameter | Value |
|---|---|
| Source IP | 76.223.180.104 |
| Abuse Confidence Score | 0 |
| Total Reports | 0 |
| ISP | Amazon Web Services Inc. |
| Domain | amazon.com |
| Country | US |
| Usage Type | Data Center/Web Hosting/Transit |
| Final Risk | Low |

The recorded AbuseIPDB results contained no abuse reports and an abuse confidence score of zero.

The infrastructure information was consistent with cloud-hosted email delivery infrastructure.

Recommended Action:

Perform routine monitoring and document investigation findings.

### 9.2 SOCIR-109 — High Risk

| Parameter | Value |
|---|---|
| Source IP | 45.155.205.233 |
| Abuse Confidence Score | 0 |
| Total Reports | 0 |
| ISP | Cloud Technologies LLC trading as Cloud.ru |
| Domain | cloud.ru |
| Country | RU |
| Usage Type | Data Center/Web Hosting/Transit |
| Final Risk | High |
| Investigation Type | Simulated |

Although AbuseIPDB returned a score of zero, VirusTotal returned 16 malicious engine detections.

The investigation demonstrates the importance of reviewing multiple threat intelligence sources and email authentication results rather than relying on a single reputation score.

Recommended Action:

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

### 9.3 SOCIR-110 — Medium Risk

| Parameter | Value |
|---|---|
| Source IP | 185.220.101.1 |
| Abuse Confidence Score | 100 |
| Total Reports | 497 |
| ISP | Artikel10 e.V. |
| Domain | artikel10.org |
| Country | DE |
| Usage Type | University/College/School |
| Final Risk | Medium |
| Investigation Type | Simulated |

The recorded AbuseIPDB results contained the maximum abuse confidence score and 497 abuse reports.

These findings provide additional reputation context for IOC validation and related log investigation.

Recommended Action:

Investigate related logs, validate IOC and monitor suspicious activity.

## 10. Splunk Investigation Search

The following SPL query can be used to review normalized AbuseIPDB investigation results:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip abuse_score total_reports
        isp domain country usage_type risk test_event
| sort jira_ticket
```

## 11. Dashboard Integration

AbuseIPDB enrichment results are displayed in the SOC - Email Phishing Investigation Dashboard.

Dashboard Tab: SOAR & Incident Response

Relevant Panels:

- AbuseIPDB Analysis
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions

These panels provide centralized visibility into abuse confidence scores, historical abuse reports, infrastructure information and associated investigation results.

## 12. Jira Incident Integration

AbuseIPDB enrichment findings are included in the IOC AND THREAT INTELLIGENCE ANALYSIS section of the automated Jira investigation report.

The retained Jira incidents are:

- SOCIR-108
- SOCIR-109
- SOCIR-110

All three Jira incident creation requests returned HTTP status code 201.

## 13. Integration Validation

| Validation Parameter | Result |
|---|---|
| AbuseIPDB Authentication | Successful |
| Automated IP Reputation Checks | Successful |
| Retained Enrichment Records | 3 |
| Successful Enrichment Actions | 3 |
| Python Data Normalization | PASSED |
| Splunk Data Ingestion | PASSED |
| Threat Intelligence Baseline Validation | PASSED |

## 14. Security Considerations

- AbuseIPDB API keys must remain confidential.
- Authentication credentials must not be committed to public repositories.
- Sensitive configuration information must be redacted from screenshots.
- IP reputation results must be correlated with other investigation evidence.
- Country and ISP information must not be treated as independent evidence of malicious activity.
- IP blocking requires analyst validation and authorization.

## 15. Integration Limitations

- AbuseIPDB results represent historical investigation-time snapshots.
- External API availability and rate limits may affect enrichment.
- Abuse reports may contain incomplete or inaccurate information.
- A zero abuse confidence score does not guarantee that an IP is safe.
- A high abuse confidence score does not independently confirm phishing activity.
- Abuse confidence scores and final investigation risk classifications represent separate metrics.
- The exact risk classification decision thresholds require separate configuration verification.
- The retained dataset consists of three selected investigation records.
- Automated IP blocking and abuse report submission were not implemented.

## 16. Conclusion

The AbuseIPDB integration successfully enabled automated source IP reputation enrichment within the Shuffle SOAR investigation workflow.

All three retained investigation records contained successfully retrieved AbuseIPDB enrichment results.

Integration with VirusTotal, Jira Cloud, Python and Splunk Enterprise provides structured threat intelligence visibility to support SOC analyst investigation and incident triage.

Integration Validation Status: PASSED