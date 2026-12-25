# Project Architecture

## 1. Project Overview

**Project Name:** SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response

**Environment:** SOC Lab

This project demonstrates an integrated Security Information and Event Management (SIEM) and Security Orchestration, Automation and Response (SOAR) solution for email security monitoring, automated threat intelligence enrichment, risk classification, incident creation, and centralized investigation monitoring.

## 2. Architecture Objectives

- Monitor email security events using Splunk Enterprise.
- Trigger automated investigations through webhook-based integration.
- Extract Indicators of Compromise (IOCs).
- Enrich source IP addresses using VirusTotal and AbuseIPDB.
- Automate risk classification and recommended response actions.
- Create incident tickets in Jira Cloud.
- Retrieve and normalize SOAR investigation results using Python.
- Prevent duplicate investigation data ingestion.
- Visualize investigation results through a centralized SOC dashboard.

## 3. Architecture Components

| Component | Technology | Purpose |
|---|---|---|
| SIEM | Splunk Enterprise | Security monitoring, detection and alerting |
| SOAR | Shuffle SOAR | Automated investigation and orchestration |
| Threat Intelligence | VirusTotal | IP reputation and security engine analysis |
| Threat Intelligence | AbuseIPDB | IP abuse confidence and reported activity |
| Incident Management | Jira Cloud | Automated incident ticket creation |
| Integration | Python | API retrieval, normalization and ingestion |
| Data Collection | Splunk HEC | Secure investigation data ingestion |
| Visualization | Splunk Dashboard Studio | Centralized SOC investigation monitoring |

## 4. End-to-End Workflow

### Phase 1: Security Monitoring and Detection

Email security data is monitored in Splunk Enterprise. Configured detection searches identify events requiring investigation and trigger a webhook to Shuffle SOAR.

### Phase 2: Automated Investigation

Shuffle SOAR processes the received event and extracts relevant investigation information, including:

- Sender email address
- Email subject
- Email timestamp
- Mail server
- Source IP address
- SPF, DKIM and DMARC results

### Phase 3: Threat Intelligence Enrichment

The extracted source IP address is investigated using VirusTotal and AbuseIPDB.

Enrichment includes:

- IP reputation
- Malicious, suspicious and harmless engine results
- Abuse confidence score
- Total abuse reports
- Domain name
- Internet Service Provider (ISP)
- Country code
- Infrastructure usage type

### Phase 4: Risk Classification

Shuffle SOAR applies configured risk classification logic and generates recommended response actions.

| Risk Level | Recommended Response |
|---|---|
| High | Immediate investigation, IOC validation and SOC L2 escalation |
| Medium | Related log investigation, IOC validation and suspicious activity monitoring |
| Low | Routine monitoring and investigation documentation |

### Phase 5: Automated Incident Creation

Shuffle SOAR creates incident tickets in Jira Cloud containing:

- Email header analysis
- IOC and threat intelligence analysis
- Risk classification
- Incident priority
- Recommended response action

### Phase 6: Python-Based Integration

Python scripts retrieve completed investigation executions directly from the Shuffle API.

The integration performs:

- Execution data retrieval
- Investigation field extraction
- JSON data normalization
- Selected incident filtering
- Duplicate ingestion prevention
- Investigation data submission to Splunk HEC

The normalized investigation data is stored in the Splunk index:

`index=soc_investigations`

### Phase 7: SOC Dashboard Visualization

Splunk Dashboard Studio provides centralized visibility into:

- Total investigations
- Jira tickets created
- Duplicate events
- High, Medium and Low risk investigations
- Risk distribution
- Investigation type
- VirusTotal analysis
- AbuseIPDB analysis
- Email header analysis
- Email authentication analysis
- IOC and threat intelligence
- Risk assessment and recommended actions
- Jira incident tracking

## 5. Architecture Diagram

![Project Architecture](Architecture-Diagram.png)

## 6. Validated Investigation Results

| Jira Ticket | Risk Classification | Investigation Type | Ticket Creation |
|---|---|---|---|
| SOCIR-108 | Low | Non-test | Successful |
| SOCIR-109 | High | Simulated | Successful |
| SOCIR-110 | Medium | Simulated | Successful |

### Validation Summary

| Validation Metric | Result |
|---|---|
| Total investigations | 3 |
| Unique execution IDs | 3 |
| Unique source IP addresses | 3 |
| Jira tickets created | 3 |
| Duplicate events | 0 |
| Missing execution IDs | 0 |
| Missing Jira tickets | 0 |
| Missing source IP addresses | 0 |
| Completed SOAR executions | 3 |

All three investigation records successfully passed the configured baseline validation checks.

## 7. Security Controls

- API token-based authentication
- TLS certificate and fingerprint verification for local Splunk HEC integration
- Dedicated Splunk investigation index
- Execution ID-based duplicate ingestion prevention
- Separation of simulated and non-test investigations
- Credential protection requirements for repository publication

## 8. Project Scope and Limitations

This project was implemented in a controlled SOC lab environment.

The High and Medium risk investigations were generated through authorized simulation. The Non-test investigation represents an investigated email event and does not independently establish a confirmed phishing attack.

The solution automates investigation, enrichment, risk assessment and incident creation. Recommended containment actions require analyst validation and are not automatically executed.

Jira tracking reflects recorded ticket creation results rather than live incident lifecycle synchronization.

## 9. Conclusion

The architecture demonstrates the integration of SIEM, SOAR, threat intelligence, incident management and Python-based data processing into a centralized SOC investigation workflow.

The implementation provides practical experience in security monitoring, automated investigation, IOC analysis, incident documentation, data validation and SOC dashboard development.