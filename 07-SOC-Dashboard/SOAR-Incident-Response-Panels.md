# SOAR & Incident Response Dashboard Panels

## 1. Introduction

The SOAR & Incident Response tab of the SOC - Email Phishing Investigation Dashboard provides centralized visibility into automated investigation results, threat intelligence enrichment, risk classification, recommended response actions, Jira incident creation, and SOAR execution status.

The dashboard was developed using Splunk Enterprise Dashboard Studio as part of the SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response project.

It visualizes normalized investigation records retrieved from Shuffle SOAR through Python and ingested into Splunk Enterprise using the HTTP Event Collector (HEC).

## 2. Dashboard Configuration

| Component | Configuration |
|---|---|
| Dashboard Name | SOC - Email Phishing Investigation Dashboard |
| Dashboard Tab | SOAR & Incident Response |
| SIEM Platform | Splunk Enterprise |
| Visualization Framework | Dashboard Studio |
| SOAR Platform | Shuffle SOAR |
| Data Index | soc_investigations |
| Source | shuffle_soar |
| Sourcetype | _json |
| Event Type | soar_investigation |
| Environment | SOC_LAB |
| Query Language | SPL |
| Total Panels | 16 |
| Dashboard Theme | Dark |
| Validation Time Range | All time |

## 3. Investigation Data Flow

```text
Shuffle SOAR Workflow
          |
          +-- IOC Extraction
          +-- AbuseIPDB Enrichment
          +-- VirusTotal Enrichment
          +-- Risk Classification
          +-- Jira Incident Creation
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

Python retrieves investigation execution results directly from the Shuffle API.

The retrieved records include threat intelligence findings, risk classifications, recommended actions, and Jira incident creation responses captured within the SOAR workflow.

The integration does not directly retrieve live incident lifecycle information from Jira.

## 4. Dashboard Data Source

The dashboard uses normalized SOAR investigation records stored in the soc_investigations index.

The investigation base search is:

```spl
index=soc_investigations source="shuffle_soar" event_type="soar_investigation"
```

These search conditions exclude separate HEC connectivity test events.

The normalized investigation schema contains 32 fields covering:

- Investigation execution metadata.
- Email header information.
- Email authentication results.
- Source IP information.
- VirusTotal threat intelligence.
- AbuseIPDB threat intelligence.
- Risk classification and priority.
- Recommended response actions.
- Jira incident creation results.
- Investigation type and environment.

Individual panel searches may apply additional aggregation, filtering, sorting, deduplication, and field formatting.

## 5. Dashboard Panel Inventory

| No. | Panel Name | Visualization Type |
|---:|---|---|
| 1 | Total Investigations | Single Value |
| 2 | Jira Tickets Created | Single Value |
| 3 | Duplicate Events | Single Value |
| 4 | High Risk Investigations | Single Value |
| 5 | Medium Risk Investigations | Single Value |
| 6 | Low Risk Investigations | Single Value |
| 7 | Risk Distribution | Pie Chart |
| 8 | Investigation Type | Pie Chart |
| 9 | VirusTotal Analysis | Grouped Column Chart |
| 10 | AbuseIPDB Analysis | Grouped Column Chart |
| 11 | Email Header Analysis | Table |
| 12 | Email Authentication Analysis | Table |
| 13 | IOC & Threat Intelligence | Table |
| 14 | Risk Assessment & Recommended Actions | Table |
| 15 | Jira Incident Tracking | Table |
| 16 | Investigation Execution Details | Table |

## 6. Panel 1 - Total Investigations

### Purpose

Displays the total number of unique SOAR investigation executions, including simulated and non-test investigations.

### Visualization

Single Value visualization with a blue numeric indicator.

### Relevant Fields

- execution_id
- event_type
- test_event

### Validated Result

| Metric | Value |
|---|---:|
| Total Investigations | 3 |

### SOC Analyst Use Case

- Monitor investigation volume.
- Review completed investigation records.
- Obtain centralized visibility into SOAR investigation activity.
- Support investigation workload assessment.

The exact panel aggregation logic requires individual SPL verification.

## 7. Panel 2 - Jira Tickets Created

### Purpose

Displays the number of unique Jira incident tickets successfully created through automated SOAR investigations.

### Visualization

Single Value visualization with a purple numeric indicator.

### Relevant Fields

- jira_ticket
- jira_status

### Validated Result

| Metric | Value |
|---|---:|
| Jira Tickets Created | 3 |

### Investigation References

| Jira Ticket | HTTP Status |
|---|---:|
| SOCIR-108 | 201 |
| SOCIR-109 | 201 |
| SOCIR-110 | 201 |

### SOC Analyst Use Case

- Verify automated incident creation.
- Review investigation documentation coverage.
- Correlate SOAR investigation records with Jira tickets.
- Identify incident creation failures when present.

HTTP status 201 indicates successful resource creation. It does not establish that the incident has been resolved or closed.

## 8. Panel 3 - Duplicate Events

### Purpose

Monitors duplicate SOAR investigation events by comparing indexed investigation records with unique execution identifiers.

### Visualization

Single Value visualization with a green numeric indicator in the validated zero-duplicate state.

### Relevant Fields

- execution_id
- event_type

### Validated Results

| Metric | Value |
|---|---:|
| Total Investigation Events | 3 |
| Unique Execution IDs | 3 |
| Duplicate Events | 0 |

### SOC Analyst Use Case

- Monitor investigation data integrity.
- Identify repeated investigation ingestion.
- Support accurate dashboard metrics.
- Reduce unnecessary duplicate investigation review.

### Duplicate Prevention

The Python ingestion process maintains previously ingested execution IDs in a local state file.

Repeated processing of the retained investigation baseline resulted in three skipped records and zero new submissions.

The current ingestion configuration also includes a baseline safety guard that prevents submission of previously untracked execution IDs.

This validation does not establish production-grade exactly-once ingestion.

## 9. Panel 4 - High Risk Investigations

### Purpose

Displays investigations classified as High risk by Shuffle SOAR.

### Visualization

Single Value visualization with a red numeric indicator.

### Validated Result

| Metric | Value |
|---|---:|
| High Risk Investigations | 1 |
| Associated Jira Ticket | SOCIR-109 |
| Investigation Type | Simulated |

### SOC Analyst Use Case

- Prioritize high-risk investigation review.
- Validate associated threat intelligence findings.
- Review recommended escalation actions.
- Support escalation to SOC L2 when appropriate.

High risk represents the configured workflow classification and does not independently establish a confirmed security compromise.

## 10. Panel 5 - Medium Risk Investigations

### Purpose

Displays investigations classified as Medium risk by Shuffle SOAR.

### Visualization

Single Value visualization with an amber numeric indicator.

### Validated Result

| Metric | Value |
|---|---:|
| Medium Risk Investigations | 1 |
| Associated Jira Ticket | SOCIR-110 |
| Investigation Type | Simulated |

### SOC Analyst Use Case

- Review suspicious investigation findings.
- Correlate related security logs.
- Validate indicators of compromise.
- Monitor potentially suspicious activity.
- Determine whether further investigation is required.

## 11. Panel 6 - Low Risk Investigations

### Purpose

Displays investigations classified as Low risk by Shuffle SOAR.

### Visualization

Single Value visualization with a green numeric indicator.

### Validated Result

| Metric | Value |
|---|---:|
| Low Risk Investigations | 1 |
| Associated Jira Ticket | SOCIR-108 |
| Investigation Type | Non-test |

### SOC Analyst Use Case

- Review low-risk investigation findings.
- Perform routine security monitoring.
- Document investigation results.
- Identify changes in risk indicators when additional evidence becomes available.

A Low risk classification does not guarantee that an email or source IP is safe.

## 12. Panel 7 - Risk Distribution

### Purpose

Displays the distribution of unique SOAR investigations according to their final risk classifications.

### Visualization

Pie Chart.

### Validated Results

| Risk Classification | Investigation Count | Percentage | Color |
|---|---:|---:|---|
| High | 1 | 33.33% | Red |
| Medium | 1 | 33.33% | Amber |
| Low | 1 | 33.33% | Green |

Percentages are rounded to two decimal places.

### SOC Analyst Use Case

- Review the overall investigation risk distribution.
- Identify the proportion of higher-risk investigations.
- Support investigation prioritization.
- Provide a summarized view of SOAR risk classification results.

The distribution represents the retained lab investigation baseline rather than production threat statistics.

## 13. Panel 8 - Investigation Type

### Purpose

Displays the distribution of simulated and non-test SOAR investigations.

### Visualization

Pie Chart.

### Relevant Field

- test_event

### Investigation Type Mapping

| test_event | Investigation Type |
|---|---|
| True | Simulated |
| False | Non-test |

### Validated Results

| Investigation Type | Count | Percentage | Color |
|---|---:|---:|---|
| Simulated | 2 | 66.67% | Purple |
| Non-test | 1 | 33.33% | Blue |

### SOC Analyst Use Case

- Distinguish authorized lab testing from non-test investigation records.
- Prevent simulated investigations from being misinterpreted as confirmed security incidents.
- Support investigation reporting and validation.
- Maintain visibility into testing activity.

A non-test investigation is not necessarily a confirmed malicious incident.

## 14. Panel 9 - VirusTotal Analysis

### Purpose

Visualizes VirusTotal malicious, suspicious, and harmless engine results for investigated source IP addresses.

### Visualization

Grouped Column Chart.

### Relevant Fields

- src_ip
- vt_malicious
- vt_suspicious
- vt_harmless

### Validated Results

| Investigation Reference | Malicious | Suspicious | Harmless |
|---|---:|---:|---:|
| SOCIR-108 | 0 | 0 | 55 |
| SOCIR-109 | 16 | 0 | 43 |
| SOCIR-110 | 13 | 5 | 47 |

### Visualization Colors

| Analysis Result | Color |
|---|---|
| Malicious | Red |
| Suspicious | Amber |
| Harmless | Green |

### SOC Analyst Use Case

- Review source IP reputation.
- Identify malicious and suspicious engine classifications.
- Correlate threat intelligence with email authentication results.
- Support investigation risk assessment.
- Identify indicators requiring further validation.

### Interpretation

The displayed values represent historical VirusTotal IP analysis results captured during SOAR investigation execution.

They do not represent a new or continuously updated reputation scan.

The normalized investigation records also contain undetected and timeout fields, although these are not displayed in this chart.

VirusTotal results alone do not establish that an email is malicious.

## 15. Panel 10 - AbuseIPDB Analysis

### Purpose

Visualizes AbuseIPDB abuse confidence scores and reported abuse activity for investigated source IP addresses.

### Visualization

Grouped Column Chart.

### Relevant Fields

- src_ip
- abuse_score
- total_reports

### Validated Results

| Investigation Reference | Abuse Confidence Score | Total Reports |
|---|---:|---:|
| SOCIR-108 | 0 | 0 |
| SOCIR-109 | 0 | 0 |
| SOCIR-110 | 100 | 497 |

### Visualization Colors

| Metric | Color |
|---|---|
| Confidence Score | Red |
| Total Reports | Blue |

### SOC Analyst Use Case

- Review source IP abuse reputation.
- Identify indicators associated with reported abusive activity.
- Compare AbuseIPDB findings with VirusTotal results.
- Support IOC validation and investigation prioritization.

### Interpretation

An abuse confidence score of zero does not guarantee that an IP address is safe.

A score of 100 indicates a high abuse confidence result from AbuseIPDB but does not independently prove involvement in a specific phishing incident.

Abuse confidence scores and total report counts represent different metrics and should not be interpreted as equivalent units.

The displayed values represent historical enrichment results rather than current reputation information.

## 16. Panel 11 - Email Header Analysis

### Purpose

Displays sender information, email subject, email timestamp, and mail server details associated with SOAR investigations.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Sender Email | sender |
| Email Subject | subject |
| Email Timestamp | email_timestamp |
| Mail Server | mail_server |

### Validated Investigation Records

| Jira Ticket | Email Category | Mail Server |
|---|---|---|
| SOCIR-108 | Promotional loan email | Amazon SES |
| SOCIR-109 | Simulated password reset email | Unknown |
| SOCIR-110 | Simulated account verification email | Unknown |

Actual sender addresses and exact subject lines are omitted from this documentation to minimize unnecessary disclosure.

### SOC Analyst Use Case

- Review sender information.
- Identify potentially suspicious email subjects.
- Examine email timestamps.
- Review mail server information.
- Correlate email header details with investigation findings.
- Associate email records with Jira incidents.

The email timestamp represents the email-related timestamp recorded in the investigation data and is distinct from the SOAR execution time.

## 17. Panel 12 - Email Authentication Analysis

### Purpose

Displays SPF, DKIM, and DMARC authentication results alongside final SOAR risk classifications.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Sender Email | sender |
| Source IP | src_ip |
| SPF | spf |
| DKIM | dkim |
| DMARC | dmarc |
| Risk Classification | risk |

### Validated Results

| Jira Ticket | SPF | DKIM | DMARC | Final Risk |
|---|---|---|---|---|
| SOCIR-108 | PASS | PASS | PASS | Low |
| SOCIR-109 | FAIL | FAIL | FAIL | High |
| SOCIR-110 | PASS | FAIL | FAIL | Medium |

### Authentication Visualization

| Authentication Result | Color |
|---|---|
| PASS | Green |
| FAIL | Red |

### SOC Analyst Use Case

- Review email authentication results.
- Identify potential sender authentication issues.
- Correlate authentication results with threat intelligence.
- Review final SOAR investigation classifications.
- Support email spoofing and phishing investigation activities.

### Interpretation

The displayed final risk classification is generated by the configured Shuffle SOAR workflow.

It is distinct from the initial severity assigned by the Splunk detection rule.

The High and Medium risk records were generated through authorized simulated workflow testing.

The Medium risk scenario does not demonstrate that the Splunk detection rule would independently assign Medium initial severity to the same authentication values.

## 18. Panel 13 - IOC & Threat Intelligence

### Purpose

Displays source IP indicators and associated reputation intelligence collected through AbuseIPDB and VirusTotal.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Source IP | src_ip |
| Domain Name | domain |
| ISP | isp |
| Country | country |
| Usage Type | usage_type |
| Abuse Score | abuse_score |
| Total Reports | total_reports |
| VT Malicious | vt_malicious |
| VT Suspicious | vt_suspicious |
| VT Harmless | vt_harmless |

### Validated Threat Intelligence Summary

| Jira Ticket | Country | Abuse Score | Total Reports | VT Malicious | VT Suspicious | VT Harmless |
|---|---|---:|---:|---:|---:|---:|
| SOCIR-108 | US | 0 | 0 | 0 | 0 | 55 |
| SOCIR-109 | RU | 0 | 0 | 16 | 0 | 43 |
| SOCIR-110 | DE | 100 | 497 | 13 | 5 | 47 |

Actual source IP addresses, domain names, and ISP names are omitted from this documentation.

### SOC Analyst Use Case

- Review investigated indicators of compromise.
- Analyze source IP reputation.
- Compare findings from multiple threat intelligence providers.
- Review network ownership and usage information.
- Support IOC validation.
- Correlate threat intelligence with email security findings.

### Investigation Observation

SOCIR-109 contains a VirusTotal malicious engine count of 16 while AbuseIPDB reports an abuse confidence score of zero and zero reports.

This demonstrates that threat intelligence providers can return different findings for the same investigated indicator.

SOC analysts should evaluate multiple intelligence sources alongside contextual evidence rather than relying exclusively on one reputation score.

Country and network ownership information should not independently determine whether an indicator is malicious.

## 19. Panel 14 - Risk Assessment & Recommended Actions

### Purpose

Displays final investigation risk classifications, assigned priorities, investigation types, and recommended response actions.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Source IP | src_ip |
| Risk Classification | risk |
| Priority | priority |
| Investigation Type | test_event, formatted |
| Recommended Action | recommended_action |

### Validated Risk and Priority Mapping

| Jira Ticket | Risk | Priority | Investigation Type |
|---|---|---|---|
| SOCIR-109 | High | High | Simulated |
| SOCIR-110 | Medium | Medium | Simulated |
| SOCIR-108 | Low | Low | Non-test |

### High Risk Recommended Action

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

### Medium Risk Recommended Action

Investigate related logs, validate IOC and monitor suspicious activity.

### Low Risk Recommended Action

Perform routine monitoring and document investigation findings.

### SOC Analyst Use Case

- Review investigation risk and priority.
- Identify investigations requiring additional analysis.
- Review recommended escalation actions.
- Support incident response decision-making.
- Maintain consistent investigation documentation.

### Response Scope

The displayed actions are recommendations generated by the configured SOAR workflow.

Automatic IP blocking, email quarantine, containment, eradication, and recovery actions were not implemented as part of the validated project scope.

Recommended actions must not be interpreted as completed response actions.

## 20. Panel 15 - Jira Incident Tracking

### Purpose

Displays Jira incident creation results associated with SOAR investigations.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Investigation Time | execution_time, formatted |
| Source IP | src_ip |
| Risk Classification | risk |
| Priority | priority |
| Investigation Type | test_event, formatted |
| HTTP Status | jira_status |
| Ticket Creation Status | Derived creation status |

### Validated Results

| Jira Ticket | Risk | Priority | HTTP Status | Ticket Creation Status |
|---|---|---|---:|---|
| SOCIR-108 | Low | Low | 201 | Created Successfully |
| SOCIR-109 | High | High | 201 | Created Successfully |
| SOCIR-110 | Medium | Medium | 201 | Created Successfully |

### Jira Integration

| Component | Configuration |
|---|---|
| Platform | Jira Cloud |
| Project Key | SOCIR |
| Issue Type | Bug |
| SOAR Action | Jira_Incident_Creation |
| Authentication | API Token |

### SOC Analyst Use Case

- Verify successful automated incident creation.
- Correlate investigation findings with Jira tickets.
- Review incident risk and priority.
- Support investigation documentation and escalation.
- Identify incident creation failures when present.

### Scope Limitation

The dashboard displays Jira creation responses captured during SOAR workflow execution.

It does not continuously synchronize Jira assignees, resolution status, workflow transitions, or incident closure information.

A successful HTTP 201 response confirms incident creation rather than incident resolution.

## 21. Panel 16 - Investigation Execution Details

### Purpose

Displays Shuffle SOAR execution metadata to support investigation traceability and workflow monitoring.

### Visualization

Table.

### Displayed Columns

| Column | Relevant Field |
|---|---|
| Jira Ticket | jira_ticket |
| Execution ID | execution_id |
| Execution Time | execution_time |
| Environment | environment |
| Execution Status | execution_status |
| Investigation Type | test_event, formatted |

### Validated Results

| Jira Ticket | Environment | Execution Status | Investigation Type |
|---|---|---|---|
| SOCIR-108 | SOC_LAB | FINISHED | Non-test |
| SOCIR-109 | SOC_LAB | FINISHED | Simulated |
| SOCIR-110 | SOC_LAB | FINISHED | Simulated |

Actual execution identifiers are omitted from this documentation to reduce unnecessary disclosure.

### SOC Analyst Use Case

- Review SOAR execution status.
- Trace investigations to their workflow execution identifiers.
- Correlate execution metadata with Jira incidents.
- Distinguish simulated and non-test investigations.
- Support investigation auditing and troubleshooting.
- Identify incomplete or failed executions when present in the available data.

### Execution Scope

The FINISHED status represents the retained Shuffle workflow execution status.

It does not independently establish that a security incident has been resolved.

The current normalization process retains approved FINISHED investigations. Failed and incomplete executions are not included in the validated investigation baseline.

Consequently, this dashboard is not a comprehensive monitor of every failed or incomplete Shuffle execution.

## 22. Consolidated Investigation Baseline

| Metric | Validated Result |
|---|---:|
| Total Investigation Events | 3 |
| Unique Execution IDs | 3 |
| Unique Jira Tickets | 3 |
| Unique Source IPs | 3 |
| Duplicate Events | 0 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Simulated Investigations | 2 |
| Non-Test Investigations | 1 |
| Successful Jira Creations | 3 |
| Finished SOAR Executions | 3 |

### Investigation Summary

| Jira Ticket | Risk | Priority | Test Event | Jira HTTP Status | Execution Status |
|---|---|---|---|---:|---|
| SOCIR-108 | Low | Low | False | 201 | FINISHED |
| SOCIR-109 | High | High | True | 201 | FINISHED |
| SOCIR-110 | Medium | Medium | True | 201 | FINISHED |

## 23. Investigation Data Integrity Verification

The following SPL search was used to verify the retained investigation baseline:

```spl
index=soc_investigations source="shuffle_soar" event_type="soar_investigation"
| stats count AS Total_Events
        dc(execution_id) AS Unique_Executions
        dc(jira_ticket) AS Unique_Jira_Tickets
        dc(src_ip) AS Unique_Source_IPs
| eval Duplicate_Events=Total_Events-Unique_Executions
```

### Verified Output

| Total_Events | Unique_Executions | Unique_Jira_Tickets | Unique_Source_IPs | Duplicate_Events |
|---:|---:|---:|---:|---:|
| 3 | 3 | 3 | 3 | 0 |

The following search was used to verify individual investigation records:

```spl
index=soc_investigations source="shuffle_soar" event_type="soar_investigation"
| stats count AS Event_Count by jira_ticket risk test_event
| sort jira_ticket
```

### Verified Output

| jira_ticket | risk | test_event | Event_Count |
|---|---|---|---:|
| SOCIR-108 | Low | false | 1 |
| SOCIR-109 | High | true | 1 |
| SOCIR-110 | Medium | true | 1 |

These searches were previously executed during investigation baseline and portable configuration validation.

They are documented as verification searches and should not be assumed to be the exact configured SPL for every dashboard panel.

## 24. Dashboard Validation Summary

| Validation Item | Result |
|---|---|
| SOAR & Incident Response Tab Available | Yes |
| Total Panels Displayed | 16 |
| Single Value Panels | 6 |
| Pie Charts | 2 |
| Grouped Column Charts | 2 |
| Tables | 6 |
| Investigation Baseline Preserved | Yes |
| Risk Distribution Verified | Yes |
| Investigation Type Distribution Verified | Yes |
| Threat Intelligence Results Displayed | Yes |
| Email Authentication Results Displayed | Yes |
| Recommended Actions Displayed | Yes |
| Jira Incident Creation Results Displayed | Yes |
| SOAR Execution Details Displayed | Yes |
| Duplicate Investigation Events | 0 |
| Visual Panel Verification | PASS |
| Individual Panel SPL Audit | Pending |

The visual verification was performed using page 2 of the SOC - Email Phishing Investigation Dashboard 4.pdf export.

All 16 SOAR & Incident Response panels were visible.

## 25. SOC Analyst L1 Investigation Capabilities

The dashboard supports the following practical SOC Analyst L1 activities:

- Automated investigation result monitoring.
- Email header analysis.
- Email authentication review.
- Source IP identification.
- IOC analysis.
- Threat intelligence correlation.
- Investigation risk prioritization.
- Incident creation verification.
- Recommended response action review.
- Escalation decision support.
- SOAR execution traceability.
- Investigation data integrity monitoring.
- Simulated investigation identification.

## 26. Security and Privacy Considerations

- API credentials are maintained outside the project directory.
- Splunk HEC communication uses certificate and fingerprint verification.
- Live investigation records are maintained separately from sanitized documentation samples.
- Existing execution identifiers are tracked to prevent duplicate submissions.
- Sender addresses, source IP addresses, and execution identifiers are omitted from this document.
- Historical threat intelligence findings are retained for investigation documentation.
- Dashboard screenshots and PDF exports require sensitive information review before public distribution.
- API tokens, private credentials, and webhook endpoints must not be exposed in public documentation.

## 27. Scope and Limitations

- The dashboard operates within a controlled SOC lab environment.
- The retained investigation baseline contains three records.
- Two records represent authorized simulated investigations.
- Threat intelligence findings represent historical investigation results.
- IP reputation alone does not establish whether an email is malicious.
- Final risk classification is generated by the configured SOAR workflow.
- Jira monitoring represents incident creation rather than live incident lifecycle synchronization.
- FINISHED execution status does not establish incident resolution.
- Failed and incomplete SOAR executions are not included in the retained baseline.
- Recommended response actions do not represent automatically executed containment.
- Continuous scheduled Python retrieval and ingestion have not been implemented.
- The current ingestion safety configuration prevents previously untracked execution IDs from being submitted.
- Production-scale performance and detection accuracy have not been validated.
- Individual dashboard panel SPL searches require separate verification.
- Visual dashboard validation does not establish the correctness of every underlying search calculation.

## 28. Conclusion

The SOAR & Incident Response dashboard provides centralized visibility into automated email security investigations, threat intelligence enrichment, risk assessment, recommended response actions, Jira incident creation, and SOAR execution metadata.

Its 16 visualization panels demonstrate the integration of Splunk Enterprise, Shuffle SOAR, VirusTotal, AbuseIPDB, Jira Cloud, and Python within a controlled SOC lab environment.

The validated investigation baseline contains three unique investigation records, three successfully created Jira tickets, three FINISHED SOAR executions, and zero duplicate investigation events.

The dashboard supports practical SOC Analyst L1 investigation and monitoring activities while maintaining visibility into investigation traceability and data integrity.