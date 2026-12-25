# IOC Analysis and Threat Intelligence Correlation

## 1. Overview

Indicator of Compromise (IOC) analysis was implemented as part of the automated email security investigation workflow.

The project combines email authentication information, source IP reputation, infrastructure details and threat intelligence enrichment to support SOC investigation, risk assessment and incident triage.

## 2. Investigation Tools

| Tool | Purpose |
|---|---|
| Splunk Enterprise | Email security detection and investigation monitoring |
| Shuffle SOAR | Automated IOC extraction and enrichment |
| VirusTotal | Source IP reputation and security engine analysis |
| AbuseIPDB | IP abuse reputation and infrastructure analysis |
| Jira Cloud | Incident creation and investigation documentation |
| Python | Investigation data retrieval and normalization |
| Splunk HEC | Centralized investigation data ingestion |

## 3. IOC Analysis Scope

The primary indicator investigated in this project is the source IP address associated with an email security event.

Additional investigation context includes:

- Sender email address
- Email subject
- Email timestamp
- Mail server
- SPF authentication result
- DKIM authentication result
- DMARC authentication result
- Initial detection severity
- IP reputation information
- Associated infrastructure details

The presence of an extracted indicator does not independently establish malicious activity.

## 4. Investigation Methodology

```text
Email Security Event
        |
        v
Email Authentication Analysis
        |
        v
Source IP Extraction
        |
        v
AbuseIPDB Enrichment
        |
        v
VirusTotal Enrichment
        |
        v
Risk Classification
        |
        v
Recommended Response
        |
        v
Jira Incident Creation
```

Completed investigation execution records are subsequently retrieved through the Shuffle API, normalized using Python and submitted to Splunk HEC.

## 5. Email Authentication Analysis

| Authentication Mechanism | Purpose |
|---|---|
| SPF | Verifies whether the sending server is authorized for the relevant sender domain |
| DKIM | Verifies the email's cryptographic signature and signed content integrity |
| DMARC | Evaluates SPF or DKIM authentication and alignment with the visible From domain |

Email authentication results provide important investigation context.

Authentication failures may indicate spoofing, misconfiguration or unauthorized sending activity. However, authentication failures alone do not confirm phishing, and successful authentication does not guarantee that an email is legitimate.

## 6. Threat Intelligence Correlation

The investigation workflow retrieves information from two threat intelligence platforms.

### VirusTotal

- Malicious engine results
- Suspicious engine results
- Harmless engine results
- Undetected engine results
- Timeout engine results

### AbuseIPDB

- Abuse confidence score
- Total abuse reports
- Internet service provider
- Associated domain
- Country code
- Infrastructure usage type

Reviewing multiple intelligence sources provides additional investigation context and helps analysts identify differences between reputation assessments.

## 7. Consolidated IOC Investigation Results

| Parameter | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| Source IP | 76.223.180.104 | 45.155.205.233 | 185.220.101.1 |
| SPF | Pass | Fail | Pass |
| DKIM | Pass | Fail | Fail |
| DMARC | Pass | Fail | Fail |
| Abuse Confidence Score | 0 | 0 | 100 |
| Total Abuse Reports | 0 | 0 | 497 |
| VirusTotal Malicious | 0 | 16 | 13 |
| VirusTotal Suspicious | 0 | 0 | 5 |
| VirusTotal Harmless | 55 | 43 | 47 |
| Domain | amazon.com | cloud.ru | artikel10.org |
| Country | US | RU | DE |
| Initial Severity | Low | High | Medium |
| Final Risk | Low | High | Medium |
| Jira Priority | Low | High | Medium |
| Test Event | False | True | True |

## 8. Individual IOC Investigation Findings

### 8.1 SOCIR-108 — Low Risk Investigation

Source IP: 76.223.180.104

Investigation Type: Non-test

Observed Findings:

- SPF, DKIM and DMARC authentication results passed.
- VirusTotal returned zero malicious and suspicious engine detections.
- AbuseIPDB returned an abuse confidence score of zero.
- No abuse reports were returned.
- Infrastructure information was consistent with Amazon cloud-hosted email delivery infrastructure.

Investigation Assessment:

The available evidence contained no significant adverse reputation indicators in the recorded threat intelligence results.

The workflow classified the investigation as Low risk.

Recommended Response:

Perform routine monitoring and document investigation findings.

### 8.2 SOCIR-109 — High Risk Investigation

Source IP: 45.155.205.233

Investigation Type: Simulated

Observed Findings:

- SPF, DKIM and DMARC authentication results failed.
- VirusTotal returned 16 malicious engine detections.
- AbuseIPDB returned an abuse confidence score of zero.
- No abuse reports were returned.
- Infrastructure information identified a cloud-hosting provider.

Investigation Assessment:

The simulated authentication failures and recorded VirusTotal detections provide context for further investigation.

The difference between VirusTotal and AbuseIPDB results demonstrates why analysts should not rely exclusively on a single threat intelligence source.

The workflow classified the investigation as High risk.

Recommended Response:

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

### 8.3 SOCIR-110 — Medium Risk Investigation

Source IP: 185.220.101.1

Investigation Type: Simulated

Observed Findings:

- SPF authentication passed.
- DKIM and DMARC authentication failed.
- VirusTotal returned 13 malicious and 5 suspicious engine detections.
- AbuseIPDB returned an abuse confidence score of 100.
- AbuseIPDB returned 497 abuse reports.

Investigation Assessment:

The recorded threat intelligence results indicate significant adverse IP reputation information requiring further investigation.

The workflow classified the investigation as Medium risk.

The difference between the high abuse confidence score and the Medium final risk classification highlights the distinction between external reputation scores and the configured workflow risk output.

Recommended Response:

Investigate related logs, validate IOC and monitor suspicious activity.

## 9. IOC Investigation Search in Splunk

The following SPL query can be used to review consolidated IOC investigation results:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip sender subject mail_server
        spf dkim dmarc abuse_score total_reports
        vt_malicious vt_suspicious vt_harmless
        isp domain country usage_type
        initial_severity risk priority recommended_action test_event
| sort jira_ticket
```

## 10. Dashboard Integration

IOC investigation findings are displayed in the SOC - Email Phishing Investigation Dashboard.

Dashboard Tab: SOAR & Incident Response

Relevant Panels:

- SOAR_Email_Header_Analysis
- Email Authentication Analysis
- VirusTotal Analysis
- AbuseIPDB Analysis
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions
- Jira Incident Tracking

These panels provide centralized visibility into email security information, source IP reputation, investigation risk and incident creation results.

## 11. SOC Analyst Investigation Approach

The following investigation approach represents recommended analyst practices supported by the implemented project:

1. Review the original email security event.
2. Examine sender and email authentication information.
3. Identify the source IP address.
4. Review VirusTotal reputation results.
5. Review AbuseIPDB reputation results.
6. Compare findings across intelligence sources.
7. Review associated infrastructure information.
8. Assess the generated risk classification.
9. Validate recommended response actions.
10. Document findings and escalate when required.

Containment decisions require additional analyst validation and appropriate authorization.

## 12. Investigation Validation Results

| Validation Parameter | Result |
|---|---|
| Total Retained Investigations | 3 |
| Unique Source IP Addresses | 3 |
| Successful VirusTotal Enrichments | 3 |
| Successful AbuseIPDB Enrichments | 3 |
| Email Authentication Data Validation | PASSED |
| Threat Intelligence Data Validation | PASSED |
| Risk Classification Baseline Validation | PASSED |
| Recommended Action Validation | PASSED |
| Jira Tickets Created | 3 |
| Duplicate Splunk Investigation Events | 0 |

## 13. Key Investigation Lessons

- Multiple threat intelligence sources should be reviewed during IOC investigations.
- A zero abuse confidence score does not guarantee that an IP is safe.
- Successful email authentication does not guarantee email legitimacy.
- Authentication failures do not independently confirm phishing.
- Shared cloud infrastructure may host both legitimate and abusive activity.
- Country, domain and ISP information should not be treated as independent evidence of malicious activity.
- External reputation scores and internal risk classifications are separate metrics.
- Automated recommendations require analyst validation before containment.

## 14. Security Considerations

- API keys and authentication tokens must remain confidential.
- Sensitive email information must be protected.
- Investigation evidence must be reviewed and sanitized before public sharing.
- Simulated investigations must remain distinguishable from non-test investigations.
- IP blocking must require appropriate authorization.
- Historical reputation results must not be represented as current threat intelligence findings.

## 15. Investigation Limitations

- The retained dataset consists of three selected investigation records.
- Medium and High risk scenarios were generated through controlled manual testing.
- Threat intelligence results represent investigation-time snapshots.
- The exact risk classification decision thresholds require separate configuration verification.
- Baseline validation confirms stored investigation results rather than real-world detection accuracy.
- URL analysis, file hash analysis and attachment malware scanning were not implemented.
- Automated IP blocking and email quarantine were not implemented.

## 16. Conclusion

The implemented IOC investigation workflow successfully demonstrates automated source IP extraction, email authentication analysis, multi-source threat intelligence enrichment, risk classification and incident documentation.

Integration with Shuffle SOAR, VirusTotal, AbuseIPDB, Jira Cloud, Python and Splunk Enterprise provides centralized investigation visibility and supports SOC Level 1 investigation and incident triage activities.

All three retained investigation records successfully passed the baseline IOC and threat intelligence validation checks.

Investigation Validation Status: PASSED

Environment: SOC_LAB