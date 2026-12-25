# SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response

![Splunk](https://img.shields.io/badge/SIEM-Splunk-000000)
![Shuffle](https://img.shields.io/badge/SOAR-Shuffle-FF5733)
![Python](https://img.shields.io/badge/Python-Integration-3776AB)
![Jira](https://img.shields.io/badge/Incident_Management-Jira-0052CC)
![Security](https://img.shields.io/badge/Domain-Cybersecurity-15803D)
![Environment](https://img.shields.io/badge/Environment-SOC_Lab-blue)

## 1. Project Overview

An integrated Security Operations Center (SOC) laboratory project demonstrating automated email security monitoring, phishing investigation, threat intelligence enrichment, risk classification, incident creation, and centralized security visualization.

The project integrates Splunk Enterprise, Shuffle SOAR, VirusTotal, AbuseIPDB, Jira Cloud, and Python to automate repetitive security investigation activities and support SOC Analyst Level 1 responsibilities.

## 2. Project Highlights

| Metric | Result |
|---|---:|
| Validated investigations | 3 |
| Jira incidents successfully created | 3 |
| Unique investigation execution IDs | 3 |
| Duplicate investigation records | 0 |
| Risk categories | 3 |
| Automated SOAR processing actions | 5 |
| SOC dashboard tabs | 2 |
| SOC dashboard panels | 23 |

## 3. Project Objectives

- Monitor email security events using Splunk SIEM.
- Analyze SPF, DKIM, and DMARC authentication results.
- Automate security investigation workflows.
- Extract and enrich source IP indicators.
- Classify investigation risk and priority.
- Automatically generate structured Jira incident reports.
- Retrieve and normalize SOAR investigation results using Python.
- Securely ingest investigation data into Splunk.
- Prevent duplicate investigation ingestion.
- Provide centralized security monitoring and investigation visibility.

## 4. System Architecture

```mermaid
flowchart TD
    A[Email Security Events] --> B[Splunk Enterprise SIEM]
    B --> C[Scheduled Detection Alert]
    C -->|Webhook| D[Shuffle SOAR]
    D --> E[IOC Extraction]
    E --> F[AbuseIPDB Enrichment]
    F --> G[VirusTotal Enrichment]
    G --> H[Risk Classification]
    H --> I[Jira Incident Creation]
    D -->|Execution API| J[Python Data Retrieval]
    J --> K[Data Normalization]
    K --> L[Duplicate Prevention]
    L --> M[Splunk HEC]
    M --> N[SOC Investigation Index]
    N --> O[SOC Dashboard]
    B --> O
```

The architecture represents the logical investigation and data integration flow. Python retrieves investigation results from the Shuffle execution API, not directly from Jira.

## 5. Tools and Technologies

| Tool | Category | Purpose |
|---|---|---|
| Splunk Enterprise | SIEM | Security monitoring and detection |
| Shuffle SOAR | SOAR | Investigation workflow automation |
| VirusTotal | Threat Intelligence | IP reputation enrichment |
| AbuseIPDB | Threat Intelligence | IP abuse reputation analysis |
| Jira Cloud | Incident Management | Automated incident creation |
| Python | Programming | API integration and normalization |
| Splunk HEC | Data Integration | Secure investigation ingestion |
| Splunk Dashboard Studio | Visualization | Centralized SOC dashboard |
| Visual Studio Code | Development | Scripting and documentation |
| Windows 11 | Operating System | Laboratory environment |

## 6. Email Security Detection

Splunk monitors email header events stored in the `email_security` index.

The detection logic evaluates email authentication results and assigns an initial investigation severity.

```spl
index=email_security sourcetype=email_headers
| dedup sender subject src_ip timestamp
| eval severity=case(
    dmarc="fail", "high",
    spf="fail" OR dkim="fail", "medium",
    spf="unknown" OR dkim="unknown" OR dmarc="unknown", "unknown",
    true(), "low")
| table timestamp sender subject src_ip mail_server spf dkim dmarc severity description
```

### Detection Configuration

| Parameter | Configuration |
|---|---|
| Alert Name | SOC - Email Security Detection |
| Alert Type | Scheduled |
| Execution Frequency | Every 5 minutes |
| Search Window | Last 15 minutes |
| Trigger Action | Webhook |
| Duplicate Suppression | Enabled |
| Suppression Duration | 24 hours |

The detection rule identifies email events for investigation. Authentication failures do not independently confirm phishing, and unexpected or missing authentication values may fall into the default low-severity category.

## 7. Automated SOAR Investigation

The Shuffle SOAR workflow implements five primary processing actions:

1. IOC_Extraction
2. AbuseIPDB_Enrichment
3. VirusTotal_Enrichment
4. Risk_Classification
5. Jira_Incident_Creation

The workflow extracts source IP indicators, retrieves threat intelligence, assigns investigation risk and priority, and generates structured Jira incident reports.

![SOAR Workflow](10-Public-Evidence/01-SOAR-Workflow.png)

## 8. Threat Intelligence Enrichment

### VirusTotal

The VirusTotal integration retrieves IP reputation information, including:

- Malicious engine count
- Suspicious engine count
- Harmless engine count
- Undetected engine count
- Timeout engine count

![VirusTotal Enrichment](10-Public-Evidence/02-VirusTotal-Enrichment.png)

### AbuseIPDB

The AbuseIPDB integration retrieves:

- Abuse confidence score
- Total historical reports
- ISP information
- Domain information
- Country information
- Network usage classification

![AbuseIPDB Enrichment](10-Public-Evidence/03-AbuseIPDB-Enrichment.png)

Threat intelligence results represent historical investigation snapshots and support analyst decision-making rather than independently establishing malicious activity.

## 9. Risk Classification and Response

| Risk | Priority | Recommended Action |
|---|---|---|
| High | High | Immediate investigation and SOC L2 escalation |
| Medium | Medium | Investigate related logs, validate indicators and monitor suspicious activity |
| Low | Low | Routine monitoring and investigation documentation |

Response recommendations were generated automatically. Automated blocking, containment, and remediation were not implemented.

## 10. Jira Incident Management

Shuffle SOAR automatically creates Jira incidents containing:

- Automated SOC investigation summary
- Email header analysis
- IOC and threat intelligence analysis
- Risk assessment
- Incident priority
- Recommended response actions

### Retained Investigation Results

| Jira Ticket | Risk | Investigation Type | Creation Result | Final Observed Status |
|---|---|---|---|---|
| SOCIR-108 | Low | Non-test | HTTP 201 | Done |
| SOCIR-109 | High | Simulated | HTTP 201 | Done |
| SOCIR-110 | Medium | Simulated | HTTP 201 | Done |

![Jira Incident List](10-Public-Evidence/05-Jira-Incident-List.png)

![Jira Investigation Report](10-Public-Evidence/06-Jira-Incident-Report.png)

All three retained incidents were successfully created. Their Done status was observed during the final Jira review; automatic incident closure was not implemented.

The selected investigation report screenshot provides partial report visibility.

## 11. Python Integration

Python was used to retrieve SOAR execution results, normalize investigation data, and securely ingest records into Splunk.

| Script | Purpose |
|---|---|
| hec_test.py | Splunk HEC connectivity testing |
| shuffle_api_test.py | Shuffle API connectivity testing |
| shuffle_execution_fetch_updated.py | Investigation retrieval and normalization |
| splunk_investigation_ingestion.py | Investigation ingestion and duplicate prevention |

### Integration Features

- REST API connectivity
- Structured JSON normalization
- Execution ID-based duplicate prevention
- External credential directory configuration
- Windows CLIXML credential retrieval
- TLS certificate and fingerprint verification for Splunk HEC
- Investigation baseline validation

The final laboratory ingestion configuration is restricted to three approved investigation records. A migration safety guard prevents ingestion of previously untracked execution IDs.

Continuous scheduled Python ingestion was not implemented.

## 12. SOC Dashboard

A centralized dashboard named **SOC - Email Phishing Investigation Dashboard** was developed using Splunk Dashboard Studio.

### Tab 1 – SOC Overview

Seven panels provide visibility into:

- Total emails
- Unique source IPs
- Email severity distribution
- Top source IPs
- Email authentication analysis
- Email activity over time
- Recent email investigations

### Tab 2 – SOAR & Incident Response

Sixteen panels provide visibility into:

- Investigation KPIs
- High, medium, and low-risk investigations
- Risk distribution
- Simulated and non-test investigations
- VirusTotal analysis
- AbuseIPDB analysis
- Email header and authentication analysis
- IOC and threat intelligence
- Recommended response actions
- Jira incident creation tracking
- Investigation execution details

The dashboard contains 23 panels across two tabs.

The email overview contains five raw email events representing two unique email records. The investigation dashboard contains three unique retained investigation records.

## 13. Testing and Validation

| Validation | Result |
|---|---|
| Splunk HEC connectivity | PASS |
| Shuffle API connectivity | PASS |
| SOAR workflow execution | PASS |
| VirusTotal integration | PASS |
| AbuseIPDB integration | PASS |
| Jira incident creation | PASS |
| Python normalization | PASS |
| Investigation ingestion | PASS |
| Duplicate prevention | PASS |
| Investigation data integrity | PASS |
| Dashboard data validation | PASS |

![Final Data Integrity](10-Public-Evidence/08-Final-Data-Integrity.png)

The final investigation baseline was validated with three unique investigations, three successfully created Jira incidents, and zero duplicate investigation records.

These results demonstrate functional laboratory integration rather than production detection accuracy.

## 14. Security Controls

The project incorporates the following security controls:

- External private credential storage
- Windows CLIXML credential protection
- Environment-variable-based private directory configuration
- TLS certificate verification
- Certificate fingerprint verification
- Execution ID-based duplicate prevention
- Sanitized sample investigation data
- Git ignore rules for sensitive files
- Separation of private and public evidence

API credentials, authentication tokens, private certificates, live investigation data, and live ingestion state are not intended for public distribution.

## 15. Repository Structure

```text
Email-Phishing-SOAR-Automation/
├── 01-Architecture/
├── 02-Splunk-SIEM/
├── 03-Shuffle-SOAR/
├── 04-Threat-Intelligence/
├── 05-Jira-Incident-Response/
├── 06-Python-Integration/
├── 07-SOC-Dashboard/
├── 09-Final-Documentation/
├── 10-Public-Evidence/
├── .gitignore
└── README.md
```

Private evidence, credentials, live investigation records, and unreviewed exports are excluded from the intended public repository.

## 16. Documentation

| Documentation | Description |
|---|---|
| [Architecture](01-Architecture/) | System design and technologies |
| [Splunk SIEM](02-Splunk-SIEM/) | Detection and integration configuration |
| [Shuffle SOAR](03-Shuffle-SOAR/) | Automated investigation workflow |
| [Threat Intelligence](04-Threat-Intelligence/) | VirusTotal and AbuseIPDB integration |
| [Jira Incident Response](05-Jira-Incident-Response/) | Incident creation and response process |
| [Python Integration](06-Python-Integration/) | API integration and data processing |
| [SOC Dashboard](07-SOC-Dashboard/) | Dashboard configuration and SPL queries |
| [Project Report](09-Final-Documentation/Project-Report.md) | Complete project implementation report |
| [Testing and Validation](09-Final-Documentation/Testing-and-Validation.md) | Laboratory testing results |
| [Project Conclusion](09-Final-Documentation/Project-Conclusion.md) | Outcomes, skills and limitations |
| [Public Evidence](10-Public-Evidence/) | Selected implementation and validation screenshots |

## 17. Skills Demonstrated

### SOC and Cybersecurity

- Security monitoring
- Alert triage
- Email phishing investigation fundamentals
- Email authentication analysis
- IOC analysis
- Threat intelligence enrichment
- Risk assessment
- Incident documentation
- Escalation recommendations

### Technical Skills

- Splunk SIEM and SPL
- SOAR workflow automation
- REST API integration
- Python scripting
- JSON data processing
- Secure HEC ingestion
- TLS certificate verification
- Jira incident management
- Dashboard development
- Technical documentation

## 18. Project Limitations

- Implemented within a controlled SOC laboratory.
- Two investigations were manually simulated.
- The non-test investigation does not establish confirmed phishing.
- Threat intelligence results represent historical snapshots.
- Attachment, URL, and file hash scanning were not implemented.
- Continuous scheduled Python ingestion was not implemented.
- The final ingestion configuration is restricted to the approved baseline.
- Automated containment and remediation were not implemented.
- Live Jira lifecycle synchronization was not implemented.
- Production-scale performance and detection accuracy were not evaluated.
- Independent deployment and dashboard restoration were not tested.

## 19. Future Enhancements

- Automated mailbox ingestion
- URL and attachment analysis
- Continuous scheduled investigation retrieval
- Dynamic ingestion of new investigations
- Live Jira lifecycle synchronization
- Analyst-approved containment workflows
- Advanced detection and correlation
- Production-scale testing

## 20. Conclusion

This project demonstrates the practical integration of SIEM, SOAR, threat intelligence, incident management, and Python-based investigation processing.

It provides hands-on experience relevant to SOC Analyst Level 1 responsibilities, including security monitoring, alert investigation, threat intelligence analysis, incident documentation, and security automation.

## 21. Author

**Mohammad Athar Alam**

Aspiring SOC Analyst | Cybersecurity Enthusiast

[GitHub Profile](https://github.com/mohammadatharalam)

---

*This project was developed for cybersecurity education, practical SOC laboratory experience, and professional portfolio development.*