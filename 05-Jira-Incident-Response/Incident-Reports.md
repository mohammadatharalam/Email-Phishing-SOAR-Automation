# SOC Incident Investigation Reports

## 1. Overview

This document presents consolidated investigation reports for the three retained Jira incidents generated through the automated email security investigation workflow.

The investigation reports include email authentication results, source IP information, threat intelligence findings, risk classifications, incident priorities and recommended response actions.

## 2. Investigation Environment

| Parameter | Configuration |
|---|---|
| Environment | SOC_LAB |
| SIEM Platform | Splunk Enterprise |
| SOAR Platform | Shuffle SOAR Cloud |
| Workflow | SOC_Phishing_Email_Investigation |
| Threat Intelligence | VirusTotal and AbuseIPDB |
| Incident Management | Jira Cloud |
| Jira Project Key | SOCIR |
| Issue Type | Bug |
| Retained Incidents | 3 |

## 3. Incident Summary

| Jira Ticket | Source IP | Risk | Priority | Test Event |
|---|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | Low | False |
| SOCIR-109 | 45.155.205.233 | High | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | Medium | True |

---

## 4. Incident Report — SOCIR-108

### AUTOMATED SOC INVESTIGATION REPORT

| Parameter | Value |
|---|---|
| Incident ID | SOCIR-108 |
| Investigation Type | Non-test |
| Environment | SOC_LAB |
| Workflow Execution Status | FINISHED |
| Jira Creation Status | HTTP 201 |

### EMAIL HEADER ANALYSIS

| Parameter | Value |
|---|---|
| Sender | info@offers.moneyviewloans.in |
| Email Category | Loan promotional email |
| Source IP | 76.223.180.104 |
| Mail Server | Amazon SES |
| SPF | Pass |
| DKIM | Pass |
| DMARC | Pass |
| Initial Severity | Low |

### IOC AND THREAT INTELLIGENCE ANALYSIS

#### AbuseIPDB Results

| Parameter | Value |
|---|---|
| Abuse Confidence Score | 0 |
| Total Abuse Reports | 0 |
| ISP | Amazon Web Services Inc. |
| Domain | amazon.com |
| Country | US |
| Usage Type | Data Center/Web Hosting/Transit |

#### VirusTotal Results

| Parameter | Value |
|---|---|
| Malicious | 0 |
| Suspicious | 0 |
| Harmless | 55 |
| Undetected | 37 |
| Timeout | 0 |

### RISK ASSESSMENT AND INCIDENT RESPONSE

| Parameter | Value |
|---|---|
| Final Risk | Low |
| Incident Priority | Low |
| Test Event | False |

Investigation Findings:

- All three recorded email authentication checks passed.
- No malicious or suspicious VirusTotal engine detections were recorded.
- AbuseIPDB returned an abuse confidence score of zero.
- No abuse reports were returned.
- The infrastructure information was consistent with Amazon cloud-hosted email delivery infrastructure.

Recommended Action:

Perform routine monitoring and document investigation findings.

Investigation Assessment:

The available evidence contained no significant adverse reputation indicators in the recorded threat intelligence results. The workflow classified the investigation as Low risk.

These findings do not independently establish that the email is legitimate.

Workflow Validation: PASSED

---

## 5. Incident Report — SOCIR-109

### AUTOMATED SOC INVESTIGATION REPORT

| Parameter | Value |
|---|---|
| Incident ID | SOCIR-109 |
| Investigation Type | Simulated |
| Environment | SOC_LAB |
| Workflow Execution Status | FINISHED |
| Jira Creation Status | HTTP 201 |

### EMAIL HEADER ANALYSIS

| Parameter | Value |
|---|---|
| Sender | security-alert@example.com |
| Subject | Urgent Password Reset Required |
| Source IP | 45.155.205.233 |
| Mail Server | Unknown |
| SPF | Fail |
| DKIM | Fail |
| DMARC | Fail |
| Initial Severity | High |

### IOC AND THREAT INTELLIGENCE ANALYSIS

#### AbuseIPDB Results

| Parameter | Value |
|---|---|
| Abuse Confidence Score | 0 |
| Total Abuse Reports | 0 |
| ISP | Cloud Technologies LLC trading as Cloud.ru |
| Domain | cloud.ru |
| Country | RU |
| Usage Type | Data Center/Web Hosting/Transit |

#### VirusTotal Results

| Parameter | Value |
|---|---|
| Malicious | 16 |
| Suspicious | 0 |
| Harmless | 43 |

### RISK ASSESSMENT AND INCIDENT RESPONSE

| Parameter | Value |
|---|---|
| Final Risk | High |
| Incident Priority | High |
| Test Event | True |

Investigation Findings:

- The simulated email authentication results contained SPF, DKIM and DMARC failures.
- VirusTotal returned 16 malicious engine detections.
- AbuseIPDB returned an abuse confidence score of zero.
- The difference between the two intelligence sources highlights the importance of multi-source reputation analysis.

Recommended Action:

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

Investigation Assessment:

This investigation was generated through controlled manual workflow testing to validate High risk classification, incident prioritization and automated Jira incident creation.

The workflow successfully produced the expected High risk classification.

No actual SOC L2 escalation or IP blocking was performed.

Workflow Validation: PASSED

---

## 6. Incident Report — SOCIR-110

### AUTOMATED SOC INVESTIGATION REPORT

| Parameter | Value |
|---|---|
| Incident ID | SOCIR-110 |
| Investigation Type | Simulated |
| Environment | SOC_LAB |
| Workflow Execution Status | FINISHED |
| Jira Creation Status | HTTP 201 |

### EMAIL HEADER ANALYSIS

| Parameter | Value |
|---|---|
| Sender | notification@example.com |
| Subject | Suspicious Account Verification Email |
| Source IP | 185.220.101.1 |
| Mail Server | Unknown |
| SPF | Pass |
| DKIM | Fail |
| DMARC | Fail |
| Initial Severity | Medium |

### IOC AND THREAT INTELLIGENCE ANALYSIS

#### AbuseIPDB Results

| Parameter | Value |
|---|---|
| Abuse Confidence Score | 100 |
| Total Abuse Reports | 497 |
| ISP | Artikel10 e.V. |
| Domain | artikel10.org |
| Country | DE |
| Usage Type | University/College/School |

#### VirusTotal Results

| Parameter | Value |
|---|---|
| Malicious | 13 |
| Suspicious | 5 |
| Harmless | 47 |

### RISK ASSESSMENT AND INCIDENT RESPONSE

| Parameter | Value |
|---|---|
| Final Risk | Medium |
| Incident Priority | Medium |
| Test Event | True |

Investigation Findings:

- The simulated SPF authentication result passed.
- The simulated DKIM and DMARC authentication results failed.
- VirusTotal returned 13 malicious and 5 suspicious engine detections.
- AbuseIPDB returned an abuse confidence score of 100.
- AbuseIPDB returned 497 abuse reports.

Recommended Action:

Investigate related logs, validate IOC and monitor suspicious activity.

Investigation Assessment:

This investigation was generated through controlled manual workflow testing to validate Medium risk classification, incident prioritization and automated Jira incident creation.

The recorded threat intelligence results contained significant adverse reputation indicators.

The workflow returned the expected Medium risk classification. The external abuse confidence score and final workflow risk classification represent separate assessment metrics.

Workflow Validation: PASSED

---

## 7. Consolidated Investigation Comparison

| Parameter | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| Initial Severity | Low | High | Medium |
| SPF | Pass | Fail | Pass |
| DKIM | Pass | Fail | Fail |
| DMARC | Pass | Fail | Fail |
| Abuse Confidence Score | 0 | 0 | 100 |
| Total Abuse Reports | 0 | 0 | 497 |
| VirusTotal Malicious | 0 | 16 | 13 |
| VirusTotal Suspicious | 0 | 0 | 5 |
| Final Risk | Low | High | Medium |
| Jira Priority | Low | High | Medium |
| Jira Creation Status | 201 | 201 | 201 |
| Execution Status | FINISHED | FINISHED | FINISHED |
| Test Event | False | True | True |
| Baseline Validation | PASSED | PASSED | PASSED |

## 8. Incident Response Recommendations

| Risk Level | Recommended Response |
|---|---|
| Low | Routine monitoring and investigation documentation |
| Medium | IOC validation, related log investigation and suspicious activity monitoring |
| High | Immediate investigation, SOC L2 escalation and consideration of authorized containment |

The generated recommendations are not automatically executed containment actions.

## 9. Splunk Incident Report Verification

The following SPL query can be used to review consolidated incident investigation results:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket sender subject src_ip
        spf dkim dmarc abuse_score total_reports
        vt_malicious vt_suspicious risk priority
        recommended_action jira_status
        execution_status test_event
| sort jira_ticket
```

## 10. Final Investigation Validation

| Validation Parameter | Result |
|---|---|
| Total Retained Investigation Reports | 3 |
| Successfully Created Jira Tickets | 3 |
| Unique Source IP Addresses | 3 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Simulated Investigations | 2 |
| Non-test Investigations | 1 |
| Risk and Priority Validation | PASSED |
| Email Authentication Data Validation | PASSED |
| Threat Intelligence Data Validation | PASSED |
| Recommended Action Validation | PASSED |
| Jira Creation Status Validation | PASSED |
| Duplicate Splunk Investigation Events | 0 |

## 11. Incident Documentation Limitations

- These reports are consolidated documentation based on retained investigation records, not verbatim Jira ticket exports.
- Medium and High risk investigations were generated through controlled manual testing.
- Threat intelligence results represent historical investigation-time snapshots.
- Successful workflow execution does not independently confirm malicious activity.
- HTTP 201 confirms successful Jira ticket creation, not incident resolution.
- Live Jira incident status synchronization was not implemented.
- Exact risk classification thresholds require separate configuration verification.
- Automated containment, IP blocking and email quarantine were not implemented.
- Sensitive email information and investigation evidence must be reviewed before public sharing.

## 12. Conclusion

The three retained investigation reports demonstrate automated email security investigation, source IP enrichment, multi-source threat intelligence analysis, risk classification, incident prioritization and structured Jira incident documentation.

All three retained investigations successfully passed the baseline validation checks and were ingested into Splunk without duplicate investigation events.

Final Investigation Baseline Validation: PASSED

Environment: SOC_LAB