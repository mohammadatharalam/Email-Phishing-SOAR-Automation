# Shuffle SOAR Workflow Overview

## 1. Introduction

Shuffle SOAR Cloud was implemented as the security orchestration and automation platform for the Email Phishing Detection, Investigation and Incident Response project.

The workflow integrates Splunk Enterprise, VirusTotal, AbuseIPDB and Jira Cloud to automate email security investigation, threat intelligence enrichment, risk classification and incident creation.

## 2. Workflow Details

| Parameter | Configuration |
|---|---|
| Workflow Name | SOC_Phishing_Email_Investigation |
| SOAR Platform | Shuffle SOAR Cloud |
| SIEM Platform | Splunk Enterprise |
| Integration Method | HTTPS Webhook |
| Threat Intelligence Sources | VirusTotal and AbuseIPDB |
| Incident Management | Jira Cloud |
| Investigation Environment | SOC_LAB |
| Risk Categories | Low, Medium and High |

## 3. Workflow Objectives

- Automate email security investigations.
- Extract source IP indicators and email header information.
- Enrich indicators using external threat intelligence services.
- Classify investigations according to the configured risk logic.
- Generate recommended incident response actions.
- Automatically create Jira incident tickets.
- Enable centralized investigation monitoring through Splunk.

## 4. Workflow Architecture

```text
Splunk Enterprise
        |
        v
Webhook Trigger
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

Completed Shuffle execution records are subsequently retrieved through the Shuffle API, normalized using Python and submitted to Splunk HEC for dashboard visualization.

## 5. Workflow Components

### 5.1 Webhook Trigger

Receives email security investigation data from the configured Splunk detection alert.

Controlled manual workflow executions were also performed to validate Medium and High risk investigation scenarios.

### 5.2 IOC Extraction

Extracts investigation information, including:

- Sender email address
- Email subject
- Email timestamp
- Source IP address
- Mail server
- SPF authentication result
- DKIM authentication result
- DMARC authentication result
- Initial detection severity

### 5.3 AbuseIPDB Enrichment

Retrieves source IP reputation and infrastructure information, including:

- Abuse confidence score
- Total abuse reports
- Domain name
- Internet service provider
- Country code
- Usage type

### 5.4 VirusTotal Enrichment

Retrieves source IP reputation information, including:

- Malicious engine count
- Suspicious engine count
- Harmless engine count
- Undetected engine count
- Timeout engine count

### 5.5 Risk Classification

Applies the configured Shuffle risk classification logic to generate investigation risk, incident priority and recommended response actions.

The retained investigation dataset contains Low, Medium and High risk classifications.

### 5.6 Jira Incident Creation

Automatically creates Jira incident tickets containing structured investigation reports.

Each report contains the following sections:

- Automated SOC Investigation Report
- Email Header Analysis
- IOC and Threat Intelligence Analysis
- Risk Assessment and Incident Response

## 6. Integration with Splunk

Python scripts retrieve completed investigation execution records from the Shuffle API.

The retrieved data is normalized into JSON format and submitted to Splunk HTTP Event Collector.

The SOC dashboard provides centralized visibility into investigation results, threat intelligence findings, risk classifications and Jira ticket creation outcomes.

## 7. Validated Investigation Records

| Jira Ticket | Risk | Investigation Type | Execution Status |
|---|---|---|---|
| SOCIR-108 | Low | Non-test | FINISHED |
| SOCIR-109 | High | Simulated | FINISHED |
| SOCIR-110 | Medium | Simulated | FINISHED |

All three retained investigation records were successfully processed and associated with Jira incident tickets.

## 8. Validation Summary

| Validation Parameter | Result |
|---|---|
| Total Retained Investigations | 3 |
| Completed Executions | 3 |
| Jira Tickets Created | 3 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Simulated Investigations | 2 |
| Non-test Investigations | 1 |
| Duplicate Splunk Investigation Events | 0 |

## 9. Security Considerations

- API keys and authentication tokens must remain confidential.
- Webhook URLs must not be exposed publicly.
- Sensitive configuration information must be redacted from screenshots.
- Simulated investigations must remain distinguishable from non-test investigations.
- Threat intelligence findings require analyst interpretation.
- Recommended containment actions require validation before implementation.

## 10. Project Scope and Limitations

- The workflow operates within a controlled SOC lab environment.
- The retained investigation dataset consists of three selected investigation records.
- Medium and High risk scenarios were generated through controlled manual workflow testing.
- Threat intelligence results represent the information available during the original investigations.
- Automated Jira incident creation is implemented, but automated IP blocking and email quarantine are outside the implemented project scope.
- Continuous mailbox monitoring is not implemented.

## 11. Conclusion

The Shuffle SOAR workflow successfully demonstrates automated email security investigation, IOC enrichment, risk classification and Jira incident creation.

Integration with Python and Splunk provides centralized investigation visibility and supports SOC analyst triage, investigation and incident response activities.