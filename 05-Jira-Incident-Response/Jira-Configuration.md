# Jira Cloud Incident Management Configuration

## 1. Overview

Jira Cloud was integrated with Shuffle SOAR to automate incident ticket creation following email security investigation, IOC enrichment and risk classification.

The integration provides structured incident documentation to support SOC analyst investigation, incident prioritization and escalation.

## 2. Configuration Details

| Parameter | Configuration |
|---|---|
| Incident Management Platform | Jira Cloud |
| Project Key | SOCIR |
| Issue Type | Bug |
| SOAR Platform | Shuffle SOAR Cloud |
| Workflow | SOC_Phishing_Email_Investigation |
| Action Name | Jira_Incident_Creation |
| Authentication | API Token |
| Integration Type | Automated API Integration |
| Request Format | JSON |
| Incident Creation | Automated |
| Environment | SOC_LAB |
| Successful Creation Status | HTTP 201 |

## 3. Integration Objectives

- Automate incident ticket creation.
- Document email security investigation findings.
- Include IOC and threat intelligence enrichment results.
- Assign incident priority according to workflow risk classification.
- Include recommended incident response actions.
- Maintain structured investigation reports.
- Provide centralized incident creation visibility through Splunk.

## 4. Integration Architecture

```text
Splunk Enterprise
        |
        v
Shuffle SOAR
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
Jira Cloud - SOCIR Project
```

Completed Shuffle execution records containing Jira creation results are separately retrieved through the Shuffle API, normalized using Python and ingested into Splunk HEC.

## 5. Jira Authentication Configuration

Jira API token authentication was configured within Shuffle SOAR to enable automated incident creation.

The configured authentication allows the Jira incident creation action to submit investigation information to the SOCIR project.

The actual API token, account authentication details and Jira instance URL are excluded from public documentation.

## 6. Incident Creation Configuration

Action Name: Jira_Incident_Creation

The configured action creates Jira incident tickets after the investigation workflow completes IOC extraction, threat intelligence enrichment and risk classification.

### Incident Information

| Field | Purpose |
|---|---|
| Project Key | Identifies the SOCIR project |
| Issue Type | Creates the configured Bug issue |
| Summary | Provides the incident title |
| Description | Contains the structured investigation report |
| Priority | Represents the generated incident priority |

The existing Jira incident creation configuration and report format are retained without modification.

## 7. Incident Priority Mapping

| Shuffle Risk Classification | Jira Priority |
|---|---|
| High | High |
| Medium | Medium |
| Low | Low |

Incident priority supports investigation prioritization but does not independently confirm malicious activity.

## 8. Structured Investigation Report

The automated Jira incident description contains the following investigation sections:

### AUTOMATED SOC INVESTIGATION REPORT

Provides general investigation context and incident information.

### EMAIL HEADER ANALYSIS

Contains email security information, including:

- Sender email address
- Email subject
- Email timestamp
- Source IP address
- Mail server
- SPF authentication result
- DKIM authentication result
- DMARC authentication result
- Initial detection severity

### IOC AND THREAT INTELLIGENCE ANALYSIS

Contains threat intelligence findings, including:

- Source IP reputation
- AbuseIPDB confidence score
- Total abuse reports
- Internet service provider
- Associated domain
- Country information
- Infrastructure usage type
- VirusTotal malicious and suspicious results
- VirusTotal harmless results

### RISK ASSESSMENT AND INCIDENT RESPONSE

Contains the generated investigation risk classification, incident priority and recommended response action.

## 9. Retained Jira Incidents

| Jira Ticket | Risk | Priority | Investigation Type | Creation Status |
|---|---|---|---|---|
| SOCIR-108 | Low | Low | Non-test | HTTP 201 |
| SOCIR-109 | High | High | Simulated | HTTP 201 |
| SOCIR-110 | Medium | Medium | Simulated | HTTP 201 |

Only these three investigation tickets are retained as the final project baseline.

Historical Jira tickets created during earlier workflow development and configuration testing were excluded from the final retained dataset.

## 10. Incident Creation Validation

Successful Jira incident creation returned HTTP status code 201.

| Validation Parameter | Result |
|---|---|
| Retained Investigation Executions | 3 |
| Successfully Created Jira Tickets | 3 |
| Failed Creation Requests in Retained Dataset | 0 |
| Unique Jira Ticket IDs | 3 |
| Jira Priority Validation | PASSED |
| Recommended Action Validation | PASSED |
| Jira Creation Status Validation | PASSED |

The observed ticket creation success rate for the retained dataset was 100%.

## 11. Python and Splunk Integration

Jira incident creation results are retrieved as part of completed Shuffle workflow execution records.

The Python normalization process extracts relevant incident information and submits the normalized investigation records to Splunk HEC.

### Normalized Incident Fields

| Field | Description |
|---|---|
| jira_ticket | Created Jira incident key |
| jira_status | HTTP status returned during incident creation |
| risk | Final investigation risk classification |
| priority | Generated incident priority |
| recommended_action | Recommended incident response |
| execution_id | Unique Shuffle execution identifier |
| execution_status | Shuffle workflow execution status |
| test_event | Identifies simulated investigation records |

Target Splunk Index: soc_investigations

Event Source: shuffle_soar

Event Type: soar_investigation

## 12. Splunk Incident Verification

The following SPL query can be used to review Jira incident creation results:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip risk priority jira_status
        recommended_action execution_status test_event
| sort jira_ticket
```

## 13. Dashboard Integration

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

Relevant Panels:

- Jira Tickets Created
- Jira Incident Tracking
- Risk Assessment & Recommended Actions
- High Risk Investigations
- Medium Risk Investigations
- Low Risk Investigations

These panels provide centralized visibility into incident creation outcomes, investigation priorities and recommended response actions.

The dashboard reflects stored Jira creation results rather than continuously synchronized Jira issue lifecycle information.

## 14. Security Considerations

- Jira API tokens must remain confidential.
- Authentication credentials must not be committed to GitHub.
- Sensitive Jira configuration details must be redacted from screenshots.
- Incident reports must be reviewed before public sharing.
- Jira integration permissions should follow the principle of least privilege.
- Simulated investigation records must remain distinguishable from non-test records.
- Incident containment actions require appropriate analyst authorization.

## 15. Integration Limitations

- Jira incident creation depends on API availability and valid authentication.
- The retained dataset consists of three selected investigation tickets.
- Medium and High risk investigations were generated through controlled manual testing.
- HTTP 201 confirms successful ticket creation, not incident resolution.
- Live Jira issue lifecycle synchronization was not implemented.
- Automated incident closure and assignment were not validated.
- Automated IP blocking and email quarantine were not implemented.
- Production-scale incident creation performance was not tested.

## 16. Conclusion

The Jira Cloud integration successfully enabled automated incident ticket creation following Shuffle SOAR email security investigation and threat intelligence enrichment.

All three retained investigations were associated with successfully created Jira tickets containing structured investigation information, risk classifications and recommended response actions.

Integration with Python and Splunk Enterprise provides centralized visibility into incident creation outcomes and supports SOC Level 1 investigation and incident triage activities.

Integration Validation Status: PASSED

Environment: SOC_LAB