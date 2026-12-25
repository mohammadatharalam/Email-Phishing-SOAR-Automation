# Email Security Detection Rules

## 1. Overview

This document describes the implemented Splunk detection search, initial severity classification, scheduled alert configuration, duplicate suppression and webhook-based SOAR integration.

## 2. Detection Rule Information

| Parameter | Value |
|---|---|
| Detection Name | SOC - Email Security Detection |
| Description | Automated email header analysis and IOC investigation |
| SIEM Platform | Splunk Enterprise |
| Index | email_security |
| Sourcetype | email_headers |
| Detection Category | Email Security Monitoring |
| Alert Type | Scheduled |
| Response Integration | Shuffle SOAR |

## 3. Implemented Detection SPL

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

## 4. Detection Logic

### 4.1 Email Security Event Retrieval

The detection search retrieves email header events from the email_security index using the email_headers sourcetype.

### 4.2 Duplicate Event Removal

The dedup command removes repeated search results based on the following combination of fields:

- Sender email address
- Email subject
- Source IP address
- Email timestamp

This reduces repeated processing of identical email records within an individual search execution.

### 4.3 Initial Severity Classification

The eval and case functions assign initial severity based on email authentication results.

| Evaluation Order | Detection Condition | Severity |
|---|---|---|
| 1 | DMARC authentication failure | High |
| 2 | SPF or DKIM authentication failure | Medium |
| 3 | SPF, DKIM or DMARC result explicitly marked unknown | Unknown |
| 4 | No preceding condition matches | Low |

The conditions are evaluated sequentially, and the first matching condition determines the initial severity.

This classification represents preliminary email security assessment rather than a confirmed phishing verdict.

### 4.4 Investigation Field Selection

The following fields are included in the detection search results:

- timestamp
- sender
- subject
- src_ip
- mail_server
- spf
- dkim
- dmarc
- severity
- description

These fields provide the investigation context required by the Shuffle SOAR workflow.

## 5. Scheduled Alert Configuration

| Parameter | Configuration |
|---|---|
| Alert Name | SOC - Email Security Detection |
| Alert Type | Scheduled |
| Schedule Type | Cron Schedule |
| Cron Expression | */5 * * * * |
| Execution Frequency | Every 5 minutes |
| Search Time Range | Last 15 minutes |
| Alert Expiration | 24 hours |
| Trigger Condition | Number of results is greater than 0 |
| Trigger Frequency | For each result |

The alert executes every five minutes and evaluates email security events from the previous fifteen minutes.

The detection search does not exclude Low or Unknown severity results. All returned results are eligible for automated investigation, subject to the configured alert suppression settings.

## 6. Alert Throttling Configuration

| Parameter | Configuration |
|---|---|
| Throttling | Enabled |
| Suppression Fields | sender,subject,src_ip,timestamp |
| Suppression Duration | 24 hours |

Alert throttling suppresses repeated alert actions for matching field combinations during the configured suppression period.

This is particularly useful because the fifteen-minute search window overlaps with the five-minute execution schedule.

The implementation uses two duplicate reduction mechanisms at the detection stage:

- SPL-based deduplication within a search execution.
- Alert throttling across scheduled search executions.

Python-based execution ID deduplication provides an additional control during investigation data ingestion.

## 7. Webhook Alert Action

| Parameter | Configuration |
|---|---|
| Alert Action | Webhook |
| Destination | Shuffle SOAR Cloud |
| HTTP Method | POST |
| Payload Format | JSON |
| Transport Protocol | HTTPS |

The configured webhook forwards eligible detection results to Shuffle SOAR for automated investigation.

The webhook endpoint is intentionally omitted from public documentation to protect the workflow from unauthorized triggering.

## 8. Initial Severity vs Final Risk Classification

Splunk assigns initial severity based on email authentication results.

Shuffle SOAR performs additional investigation using VirusTotal and AbuseIPDB and applies its configured final risk classification logic.

The initial severity and final risk classification are separate assessment stages.

The final investigation results are recorded in Jira Cloud and returned to Splunk through Python-based integration.

## 9. Detection Workflow

1. Retrieve email security events.
2. Remove duplicate search results.
3. Evaluate SPF, DKIM and DMARC results.
4. Assign initial severity.
5. Select investigation fields.
6. Evaluate scheduled alert trigger conditions.
7. Apply alert throttling.
8. Forward eligible results to Shuffle SOAR.
9. Perform automated threat intelligence enrichment.
10. Generate final risk classification and incident ticket.

## 10. Configuration Verification

The following settings were verified through the Splunk Enterprise interface:

- Detection SPL configuration
- Scheduled alert configuration
- Five-minute execution frequency
- Fifteen-minute search window
- Result-based trigger conditions
- Per-result alert triggering
- Twenty-four-hour alert throttling
- Webhook alert action

During the configuration review on December 20, 2026, the search completed with zero events in the selected fifteen-minute time range.

This confirms that the search executed, but no matching events were available during that particular search window.

## 11. Detection Limitations

- Email authentication failures do not independently confirm phishing.
- Successful email authentication does not guarantee that an email is safe.
- Explicit unknown values are classified separately, but missing or unexpected authentication values may fall through to the default Low severity.
- Alert throttling reduces repeated alert actions but does not guarantee permanent duplicate prevention.
- Final incident assessment requires threat intelligence correlation and analyst validation.

## 12. Conclusion

The implemented detection rule demonstrates scheduled email security monitoring, authentication-based initial severity classification, duplicate reduction, alert throttling and webhook-based SOAR integration.

The configuration supports automated investigation while preserving the distinction between preliminary detection and final risk assessment.