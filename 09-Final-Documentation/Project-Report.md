# SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response

## 1. Executive Summary

This project demonstrates an end-to-end Security Operations Center (SOC) laboratory implementation for email security monitoring, automated investigation, threat intelligence enrichment, incident creation, and centralized security visualization.

The solution integrates Splunk Enterprise, Shuffle SOAR, VirusTotal, AbuseIPDB, Jira Cloud, and Python to automate repetitive SOC investigation activities and support analyst decision-making.

## 2. Project Objectives

- Monitor email security events using Splunk SIEM.
- Analyze SPF, DKIM, and DMARC authentication results.
- Automate investigation workflows using Shuffle SOAR.
- Extract and enrich source IP indicators.
- Classify investigation risk and incident priority.
- Automatically create structured Jira incident reports.
- Retrieve and normalize SOAR investigation results using Python.
- Securely ingest investigation records into Splunk.
- Prevent duplicate investigation ingestion.
- Visualize investigation results through a centralized SOC dashboard.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Splunk Enterprise | Security monitoring, detection and investigation |
| Shuffle SOAR | Security workflow orchestration and automation |
| VirusTotal | IP reputation enrichment |
| AbuseIPDB | IP abuse reputation analysis |
| Jira Cloud | Incident creation and tracking |
| Python | API integration, normalization and ingestion |
| Splunk HEC | Secure investigation data ingestion |
| Splunk Dashboard Studio | Security visualization |
| Visual Studio Code | Script development and documentation |
| Windows 11 | Laboratory operating environment |

## 4. System Architecture

The project implements two connected processing flows.

### Detection and Investigation Flow

Email Security Events → Splunk SIEM → Scheduled Detection Alert → Webhook → Shuffle SOAR → IOC Extraction → Threat Intelligence Enrichment → Risk Classification → Jira Incident Creation

### Investigation Data Integration Flow

Shuffle Execution API → Python Data Retrieval → Data Normalization → Duplicate Prevention → Splunk HEC → Investigation Index → SOC Dashboard

Python retrieves investigation results from the Shuffle execution API rather than directly from Jira.

## 5. Splunk SIEM Implementation

Splunk Enterprise was configured to monitor email header events stored in the `email_security` index.

The detection logic analyzes:

- Sender email address
- Email subject
- Source IP address
- Mail server
- Email timestamp
- SPF authentication
- DKIM authentication
- DMARC authentication

A scheduled alert named `SOC - Email Security Detection` was configured with a five-minute execution schedule, a fifteen-minute search window, and webhook integration with Shuffle SOAR.

Duplicate suppression was configured using sender, subject, source IP, and timestamp.

Authentication failures are treated as investigation indicators rather than definitive proof of phishing.

## 6. Shuffle SOAR Implementation

The automated investigation workflow contains five primary processing actions:

1. IOC_Extraction
2. AbuseIPDB_Enrichment
3. VirusTotal_Enrichment
4. Risk_Classification
5. Jira_Incident_Creation

The workflow processes email metadata, enriches source IP indicators, assigns investigation risk and priority, and creates structured Jira incidents.

## 7. Threat Intelligence Integration

### VirusTotal

VirusTotal provides IP reputation information, including malicious, suspicious, harmless, undetected, and timeout engine counts.

### AbuseIPDB

AbuseIPDB provides IP abuse confidence scores, historical report counts, ISP information, domain information, country information, and network usage classification.

Threat intelligence findings support investigation decisions but do not independently establish whether an email is malicious.

The collected results represent historical investigation snapshots.

## 8. Risk Classification

The workflow produced three investigation risk categories.

| Risk | Recommended Response |
|---|---|
| Low | Routine monitoring and documentation |
| Medium | Investigate related logs, validate indicators and monitor suspicious activity |
| High | Immediate investigation, SOC L2 escalation and consideration of blocking confirmed malicious indicators |

These responses represent investigation recommendations. Automated blocking and containment were not implemented.

## 9. Jira Incident Response Integration

Jira Cloud was integrated with Shuffle SOAR to automatically create incident reports in the SOCIR project.

Each automated incident report includes:

- Automated SOC investigation summary
- Email header analysis
- IOC and threat intelligence analysis
- Risk assessment and incident response recommendations

All three retained investigations successfully created Jira incidents with HTTP status 201.

All three incidents were observed in Done status during the final Jira review. Automatic incident closure and live Jira lifecycle synchronization were not implemented.

## 10. Python Integration

Python scripts were developed for secure API connectivity, investigation retrieval, normalization, and Splunk ingestion.

| Script | Purpose |
|---|---|
| hec_test.py | Splunk HEC connectivity testing |
| shuffle_api_test.py | Shuffle API connectivity testing |
| shuffle_execution_fetch_updated.py | Investigation retrieval and normalization |
| splunk_investigation_ingestion.py | Investigation ingestion and duplicate prevention |

The integration uses structured JSON records and execution IDs to maintain investigation traceability.

The final laboratory configuration is restricted to the three approved investigation records. Its migration safety guard prevents ingestion of previously untracked execution IDs.

Continuous scheduled Python execution was not implemented.

## 11. Security Controls

The project incorporates the following security measures:

- External private credential storage
- Windows PowerShell CLIXML credential protection
- Environment-variable-based private directory configuration
- TLS certificate validation and certificate fingerprint verification for Splunk HEC
- Execution ID-based duplicate prevention
- Sanitized sample investigation data
- Configured Git ignore rules for sensitive files
- Separation of private and selected public evidence

The credential protection mechanism is Windows-specific. Final repository publication requires a separate security review.

## 12. SOC Dashboard

A centralized dashboard named `SOC - Email Phishing Investigation Dashboard` was developed using Splunk Dashboard Studio.

The dashboard contains two tabs.

| Dashboard Tab | Panels |
|---|---:|
| SOC Overview | 7 |
| SOAR & Incident Response | 16 |
| Total | 23 |

The dashboard provides email activity monitoring, authentication analysis, investigation risk distribution, threat intelligence analysis, incident creation tracking, and execution traceability.

The email overview contains five raw email events representing two unique email records. The investigation dashboard contains three unique retained investigation records.

## 13. Final Investigation Results

| Jira Ticket | Risk | Investigation Type | Jira Creation | Final Observed Status |
|---|---|---|---|---|
| SOCIR-108 | Low | Non-test | Successful | Done |
| SOCIR-109 | High | Simulated | Successful | Done |
| SOCIR-110 | Medium | Simulated | Successful | Done |

## 14. Final Validation Summary

| Validation Metric | Result |
|---|---:|
| Total retained investigations | 3 |
| Unique execution IDs | 3 |
| Unique source IPs | 3 |
| Jira incidents created | 3 |
| Duplicate investigation records | 0 |
| High-risk investigations | 1 |
| Medium-risk investigations | 1 |
| Low-risk investigations | 1 |
| Simulated investigations | 2 |
| Non-test investigations | 1 |
| Dashboard panels | 23 |

The final retained investigation records were validated against the expected laboratory baseline.

## 15. Project Limitations

- The implementation represents a controlled SOC laboratory environment.
- Two investigations were manually simulated.
- The non-test investigation is not evidence of a confirmed phishing attack.
- Threat intelligence results are historical snapshots.
- Email authentication failures alone do not confirm phishing.
- Attachment, file hash, and URL scanning were not implemented.
- Continuous Python ingestion scheduling was not implemented.
- Automated containment, eradication, and remediation were not implemented.
- Jira lifecycle status is not synchronized automatically with Splunk.
- The final ingestion configuration is restricted to the approved investigation baseline.
- Production-scale performance and detection accuracy were not evaluated.

## 16. Skills Demonstrated

- SOC Level 1 investigation fundamentals
- SIEM configuration and security monitoring
- Splunk Search Processing Language (SPL)
- Email authentication analysis
- IOC extraction and investigation
- Threat intelligence enrichment
- SOAR workflow automation
- REST API integration
- Python data normalization
- Secure data ingestion
- Incident documentation and tracking
- Security dashboard development
- Investigation validation and evidence management

## 17. Conclusion

The project demonstrates the integration of SIEM, SOAR, threat intelligence, incident management, and Python-based data processing within a controlled SOC environment.

The implemented solution automates investigation enrichment and incident creation while providing centralized visibility into investigation results through Splunk.

The final laboratory baseline contains three unique investigations, three successfully created Jira incidents, and zero duplicate investigation records.

This project provides practical experience relevant to SOC Analyst Level 1 responsibilities, including security monitoring, alert investigation, threat intelligence analysis, incident documentation, and security automation.