# Shuffle SOAR Workflow Configuration

## 1. Overview

This document describes the implemented Shuffle SOAR workflow configuration for automated email security investigation, IOC enrichment, risk classification and Jira incident creation.

## 2. Workflow Configuration Details

| Parameter | Configuration |
|---|---|
| Workflow Name | SOC_Phishing_Email_Investigation |
| Platform | Shuffle SOAR Cloud |
| Environment | SOC_LAB |
| SIEM Integration | Splunk Enterprise |
| Trigger Method | HTTPS Webhook |
| Manual Testing | Supported |
| Threat Intelligence | AbuseIPDB and VirusTotal |
| Incident Management | Jira Cloud |
| Data Exchange Format | JSON |

## 3. Workflow Action Sequence

| Sequence | Action Name | Purpose |
|---|---|---|
| 1 | IOC_Extraction | Extract email details and source IP |
| 2 | AbuseIPDB_Enrichment | Retrieve IP reputation and infrastructure details |
| 3 | VirusTotal_Enrichment | Retrieve security engine analysis results |
| 4 | Risk_Classification | Generate risk assessment and recommended response |
| 5 | Jira_Incident_Creation | Create a structured incident report in Jira |

## 4. Webhook Trigger Configuration

The Shuffle webhook endpoint was configured as a trigger action in the Splunk email security detection alert.

The integration receives investigation data through HTTPS POST requests containing JSON payloads.

Manual runtime arguments were also used to validate controlled investigation scenarios.

The actual webhook endpoint is excluded from public documentation.

## 5. IOC Extraction Configuration

Action Name: IOC_Extraction

Purpose:

Extract email security information and source IP indicators from the investigation input.

### Extracted Fields

| Field | Description |
|---|---|
| sender | Sender email address |
| subject | Email subject |
| timestamp | Original email timestamp |
| src_ip | Source IP address |
| mail_server | Email server information |
| spf | SPF authentication result |
| dkim | DKIM authentication result |
| dmarc | DMARC authentication result |
| severity | Initial detection severity |
| description | Investigation context |

The extracted source IP is used as the input for threat intelligence enrichment.

## 6. AbuseIPDB Configuration

Action Name: AbuseIPDB_Enrichment

Application: AbuseIPDB

Operation: Get check ip

Authentication: API Key

Input: Extracted source IP address

### Retrieved Information

| Field | Description |
|---|---|
| abuseConfidenceScore | IP abuse confidence score |
| totalReports | Number of abuse reports |
| domain | Associated domain |
| isp | Internet service provider |
| countryCode | Country code |
| usageType | Infrastructure usage category |

The retrieved information supports IP reputation analysis and infrastructure identification.

## 7. VirusTotal Configuration

Action Name: VirusTotal_Enrichment

Application: VirusTotal

Authentication: API Key

Input: Extracted source IP address

### Retrieved Information

| Field | Description |
|---|---|
| malicious | Engines reporting malicious activity |
| suspicious | Engines reporting suspicious activity |
| harmless | Engines reporting harmless results |
| undetected | Engines without a detection |
| timeout | Engines returning timeout results |

VirusTotal enrichment provides additional reputation information for SOC investigation and risk assessment.

## 8. Risk Classification Configuration

Action Name: Risk_Classification

The configured risk classification action generates investigation risk levels and recommended response actions.

### Supported Risk Categories

| Risk Level | Incident Priority |
|---|---|
| High | High |
| Medium | Medium |
| Low | Low |

The existing risk classification configuration is retained without modification.

Detailed risk classification results and recommended response actions are documented separately in Risk-Classification.md.

## 9. Jira Incident Creation Configuration

Action Name: Jira_Incident_Creation

| Parameter | Configuration |
|---|---|
| Platform | Jira Cloud |
| Project Key | SOCIR |
| Issue Type | Bug |
| Authentication | API Token |
| Incident Creation | Automated |
| Report Format | Structured SOC Investigation Report |

### Incident Report Sections

- AUTOMATED SOC INVESTIGATION REPORT
- EMAIL HEADER ANALYSIS
- IOC AND THREAT INTELLIGENCE ANALYSIS
- RISK ASSESSMENT AND INCIDENT RESPONSE

The existing Jira incident creation configuration and report format are retained without modification.

Successful Jira incident creation returned HTTP status code 201.

## 10. Workflow Data Flow

```text
Investigation Input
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
        |
        v
Completed Shuffle Execution
```

Completed execution records are retrieved separately using the Shuffle API and Python integration scripts.

## 11. Workflow Execution Validation

| Action | Observed Result |
|---|---|
| IOC Extraction | SUCCESS |
| AbuseIPDB Enrichment | SUCCESS |
| VirusTotal Enrichment | SUCCESS |
| Risk Classification | SUCCESS |
| Jira Incident Creation | SUCCESS |
| Workflow Execution | FINISHED |

### Retained Investigation Records

| Jira Ticket | Source IP | Risk | Investigation Type |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | Non-test |
| SOCIR-109 | 45.155.205.233 | High | Simulated |
| SOCIR-110 | 185.220.101.1 | Medium | Simulated |

All three retained investigation executions were successfully completed and associated with Jira incident tickets.

## 12. Security Considerations

- API keys and authentication tokens must remain confidential.
- Webhook URLs must not be published in GitHub repositories.
- Sensitive authentication information must be redacted from screenshots.
- Exported workflow configurations must be reviewed for embedded credentials.
- HTTPS certificate verification should be maintained.
- Threat intelligence findings must be validated before containment.
- Simulated investigations must be clearly identified.

## 13. Configuration Limitations

- Workflow execution depends on external API availability.
- Threat intelligence services may impose API rate limits.
- Threat intelligence results represent investigation-time snapshots.
- Jira incident creation does not confirm that an email is malicious.
- Recommended response actions are not automatically executed.
- Automated IP blocking and email quarantine are outside the implemented scope.

## 14. Conclusion

The configured Shuffle SOAR workflow successfully integrates email security investigation, IOC extraction, threat intelligence enrichment, risk classification and automated Jira incident creation.

The completed workflow executions provide structured investigation data for subsequent Python-based ingestion and centralized SOC monitoring in Splunk Enterprise.