# Tools and Technologies

## 1. Overview

This document describes the tools and technologies practically implemented in the SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response project.

## 2. Technology Stack

| Tool | Category | Implementation |
|---|---|---|
| Splunk Enterprise | SIEM | Local deployment |
| Shuffle SOAR | SOAR | Cloud-based workflow |
| VirusTotal | Threat Intelligence | API integration |
| AbuseIPDB | Threat Intelligence | API integration |
| Jira Cloud | Incident Management | Automated ticket creation |
| Python | Programming and Automation | Local scripts |
| Splunk HEC | Data Ingestion | HTTP Event Collector |
| Splunk Dashboard Studio | Visualization | SOC investigation dashboard |
| Visual Studio Code | Development Environment | Script development and documentation |
| Windows 11 | Operating System | Local SOC lab environment |

## 3. Splunk Enterprise

**Purpose:** Security information and event management.

**Implementation:**

- Email security event monitoring
- SPL-based detection searches
- Security alert configuration
- Webhook integration with Shuffle SOAR
- Investigation data indexing
- Search-based data validation

## 4. Shuffle SOAR

**Purpose:** Security orchestration, automation and response.

**Implementation:**

- Webhook-based workflow execution
- IOC extraction
- Automated threat intelligence enrichment
- Risk classification
- Recommended response action generation
- Automated Jira incident creation
- Workflow execution monitoring

## 5. VirusTotal

**Purpose:** IP reputation and threat intelligence analysis.

**Implementation:**

- Source IP reputation checks
- Malicious engine result extraction
- Suspicious engine result extraction
- Harmless engine result extraction
- API-based enrichment through Shuffle SOAR

## 6. AbuseIPDB

**Purpose:** IP abuse reputation and infrastructure intelligence.

**Implementation:**

- Abuse confidence score retrieval
- Total abuse report extraction
- Domain name identification
- ISP identification
- Country code extraction
- Infrastructure usage type identification

## 7. Jira Cloud

**Purpose:** Security incident management and documentation.

**Implementation:**

- Automated incident ticket creation
- Risk-based incident priority
- Structured investigation reports
- Email header analysis documentation
- IOC and threat intelligence documentation
- Recommended response action documentation

Validated incident tickets:

- SOCIR-108 — Low Risk
- SOCIR-109 — High Risk (Simulated)
- SOCIR-110 — Medium Risk (Simulated)

## 8. Python

**Purpose:** API integration, data processing and automation.

**Implementation:**

- Shuffle API connectivity testing
- SOAR execution data retrieval
- Investigation field extraction
- JSON normalization
- Selected incident filtering
- Duplicate ingestion prevention
- Splunk HEC connectivity testing
- Investigation data ingestion

## 9. Splunk HTTP Event Collector (HEC)

**Purpose:** Receiving structured investigation data from Python.

**Implementation:**

- Token-based authentication
- HTTPS connectivity
- Certificate and fingerprint verification
- JSON event submission
- Dedicated investigation index

**Target Index:** `soc_investigations`

**Event Source:** `shuffle_soar`

**Event Type:** `soar_investigation`

## 10. Splunk Dashboard Studio

**Purpose:** Centralized security investigation visualization.

**Implementation:**

- SOC Overview and SOAR & Incident Response tabs
- Investigation count monitoring
- Risk classification visualization
- Duplicate event monitoring
- Threat intelligence visualization
- Email header and authentication analysis
- Recommended response action monitoring
- Jira ticket creation tracking
- Conditional color formatting

## 11. Visual Studio Code

**Purpose:** Local development and project documentation.

**Implementation:**

- Python script development
- JSON file inspection
- Code troubleshooting
- Markdown documentation
- Project file organization

## 12. Windows 11

**Purpose:** Local SOC lab operating environment.

**Implementation:**

- Splunk Enterprise deployment
- Python script execution
- Local project file management
- PowerShell-based testing

## 13. Conclusion

The implemented technology stack demonstrates practical integration of SIEM, SOAR, threat intelligence, incident management, Python automation and security visualization within a controlled SOC lab environment.