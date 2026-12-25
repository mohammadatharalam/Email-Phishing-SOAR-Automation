# SOC Dashboard Overview

## 1. Introduction

The SOC - Email Phishing Investigation Dashboard provides centralized visibility into email security monitoring, automated threat intelligence enrichment, risk classification, and incident documentation.

The dashboard was developed using Splunk Enterprise Dashboard Studio as part of the SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response project.

It combines email security events and normalized SOAR investigation records within a centralized monitoring interface.

## 2. Dashboard Objectives

- Monitor email security events and authentication results.
- Identify suspicious email activity and source IP addresses.
- Visualize automated SOAR investigation results.
- Monitor VirusTotal and AbuseIPDB threat intelligence findings.
- Review investigation risk classifications and recommended response actions.
- Track successful Jira incident creation.
- Provide visibility into SOAR execution status.
- Monitor investigation data integrity and duplicate events.

## 3. Dashboard Environment

| Component | Configuration |
|---|---|
| Dashboard Name | SOC - Email Phishing Investigation Dashboard |
| SIEM Platform | Splunk Enterprise |
| Dashboard Framework | Splunk Dashboard Studio |
| Query Language | Search Processing Language (SPL) |
| Operating System | Windows 11 |
| Environment | SOC_LAB |
| Dashboard Tabs | 2 |
| Total Panels | 23 |
| Dashboard Theme | Dark |

## 4. Integrated Technologies

| Technology | Dashboard Contribution |
|---|---|
| Splunk Enterprise | Security event collection, searching, and visualization |
| Shuffle SOAR | Automated investigation execution |
| VirusTotal | Source IP threat intelligence enrichment |
| AbuseIPDB | IP reputation and abuse intelligence |
| Jira Cloud | Incident creation and investigation documentation |
| Python | SOAR execution retrieval and data normalization |
| Splunk HEC | Normalized investigation data ingestion |
| Dashboard Studio | Centralized security monitoring interface |

## 5. Dashboard Data Sources

The dashboard uses two primary Splunk indexes.

| Index | Purpose |
|---|---|
| email_security | Email header and authentication event monitoring |
| soc_investigations | Normalized SOAR investigation results |

The email security monitoring data uses the following sourcetype:

```spl
index=email_security sourcetype=email_headers
```

The normalized investigation data uses the following search conditions:

```spl
index=soc_investigations source="shuffle_soar" event_type="soar_investigation"
```

The investigation search conditions separate normalized investigation records from HEC connectivity test events.

## 6. Dashboard Data Flow

```text
Email Security Events
        |
        v
Splunk Enterprise
        |
        +----> SOC Overview
        |
        v
Splunk Detection Alert
        |
        v
Webhook Integration
        |
        v
Shuffle SOAR Workflow
        |
        +----> VirusTotal Enrichment
        |
        +----> AbuseIPDB Enrichment
        |
        +----> Risk Classification
        |
        +----> Jira Incident Creation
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
Splunk HTTP Event Collector
        |
        v
soc_investigations Index
        |
        v
SOAR & Incident Response Dashboard
```

Python retrieves investigation execution results directly from the Shuffle API, including the Jira incident creation response captured within the workflow.

The integration does not retrieve live incident lifecycle information directly from Jira.

## 7. Dashboard Structure

The dashboard is organized into two tabs.

| Tab | Panels | Purpose |
|---|---:|---|
| SOC Overview | 7 | Email security monitoring and authentication analysis |
| SOAR & Incident Response | 16 | Investigation monitoring, threat intelligence, risk assessment, and incident creation |
| Total | 23 | Centralized security monitoring |

### 7.1 SOC Overview

The SOC Overview tab provides visibility into email security activity collected within Splunk Enterprise.

Its monitoring capabilities include:

- Email security event monitoring.
- Source IP visibility.
- Initial severity classification.
- Email authentication analysis.
- Email header information.
- Suspicious email activity review.

The initial severity classification is generated from email security detection logic and is distinct from the final SOAR investigation risk classification.

### 7.2 SOAR & Incident Response

The SOAR & Incident Response tab provides centralized visibility into normalized investigation results retrieved from Shuffle SOAR.

The tab contains the following 16 panels:

| No. | Panel |
|---:|---|
| 1 | Total Investigations |
| 2 | Jira Tickets Created |
| 3 | Duplicate Events |
| 4 | High Risk |
| 5 | Medium Risk |
| 6 | Low Risk |
| 7 | Risk Distribution |
| 8 | Investigation Type |
| 9 | VirusTotal Analysis |
| 10 | AbuseIPDB Analysis |
| 11 | Email Header Analysis |
| 12 | Email Authentication Analysis |
| 13 | IOC & Threat Intelligence |
| 14 | Risk Assessment & Recommended Actions |
| 15 | Jira Incident Tracking |
| 16 | Investigation Execution Details |

These panels support investigation review, threat intelligence analysis, risk prioritization, and incident documentation.

## 8. Risk Classification Visualization

The dashboard uses consistent visual indicators to represent investigation risk levels.

| Risk Level | Color | Monitoring Purpose |
|---|---|---|
| High | Red | Prioritized investigation and escalation review |
| Medium | Amber | Further investigation and suspicious activity monitoring |
| Low | Green | Routine monitoring and investigation documentation |

The displayed risk classifications represent the outputs of the configured SOAR workflow.

Risk classification does not independently establish that an email is malicious or that a security compromise has occurred.

## 9. Investigation Baseline

The validated dashboard contains three retained investigation records.

| Jira Ticket | Risk | Priority | Test Event | Execution Status |
|---|---|---|---|---|
| SOCIR-108 | Low | Low | False | FINISHED |
| SOCIR-109 | High | High | True | FINISHED |
| SOCIR-110 | Medium | Medium | True | FINISHED |

SOCIR-108 represents a non-test investigation record.

SOCIR-109 and SOCIR-110 represent simulated investigation scenarios used to validate High and Medium risk classification.

The simulated investigations were generated through authorized lab testing.

## 10. Validated Dashboard Metrics

| Metric | Result |
|---|---:|
| Total Investigations | 3 |
| Unique Execution IDs | 3 |
| Unique Jira Tickets | 3 |
| Unique Source IPs | 3 |
| Jira Tickets Created | 3 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Duplicate Investigation Events | 0 |
| Simulated Investigations | 2 |
| Non-Test Investigations | 1 |
| Finished SOAR Executions | 3 |

### Risk Distribution

| Risk | Percentage |
|---|---:|
| High | 33.33% |
| Medium | 33.33% |
| Low | 33.33% |

### Investigation Type Distribution

| Investigation Type | Percentage |
|---|---:|
| Simulated Investigation | 66.67% |
| Non-Test Investigation | 33.33% |

These metrics represent the validated lab investigation baseline rather than production security monitoring statistics.

## 11. SOC Analyst Use Cases

The dashboard supports the following SOC Analyst L1 activities:

- Email security monitoring and initial triage.
- Reviewing SPF, DKIM, and DMARC authentication results.
- Source IP identification and reputation analysis.
- Reviewing VirusTotal and AbuseIPDB enrichment results.
- Investigation risk prioritization.
- Reviewing recommended incident response actions.
- Verifying Jira incident creation.
- Reviewing SOAR workflow execution status.
- Identifying duplicate investigation records.
- Supporting investigation documentation and escalation decisions.

## 12. Dashboard Validation

The dashboard was visually reviewed following Python integration and private directory migration.

The validation confirmed:

- Both dashboard tabs were available.
- All 23 dashboard panels were displayed.
- Three approved investigation records were preserved.
- High, Medium, and Low risk counts matched the investigation baseline.
- Three Jira incident creation responses were available.
- No duplicate investigation events were detected.
- All three retained SOAR executions had a FINISHED status.
- The dashboard remained functional after portable path configuration.

Individual panel SPL queries and metric definitions are documented separately.

## 13. Security and Data Integrity

- API credentials are maintained outside the project repository.
- Splunk HEC communication uses certificate and fingerprint verification.
- Normalized investigation records are validated before ingestion.
- Existing execution IDs are tracked to prevent duplicate submissions.
- HEC connectivity test events are excluded from investigation-specific searches.
- Sanitized investigation samples are maintained separately from live investigation data.
- Dashboard exports and screenshots require sensitive information review before public distribution.

## 14. Scope and Limitations

The dashboard represents a controlled SOC lab environment.

The following limitations apply:

- The investigation baseline contains three retained records.
- Two investigation records represent simulated scenarios.
- Threat intelligence values represent historical investigation results.
- IP reputation alone does not establish whether an email is malicious.
- Jira monitoring reflects incident creation results rather than live incident lifecycle synchronization.
- Recommended response actions do not represent automatically executed containment actions.
- Continuous scheduled Python execution has not been implemented.
- The current ingestion safety configuration prevents submission of previously untracked execution IDs.
- Production-scale performance and detection accuracy have not been validated.
- Visual dashboard validation does not replace individual SPL query verification.

## 15. Conclusion

The SOC - Email Phishing Investigation Dashboard provides a centralized interface for email security monitoring, SOAR investigation analysis, threat intelligence review, risk prioritization, and incident creation tracking.

The validated dashboard demonstrates the integration of Splunk Enterprise, Shuffle SOAR, VirusTotal, AbuseIPDB, Jira Cloud, and Python within a controlled SOC lab environment.

The dashboard supports practical SOC Analyst L1 investigation activities while maintaining visibility into investigation execution status and data integrity.