# Splunk Enterprise Configuration

## 1. Overview

Splunk Enterprise was implemented as the primary SIEM platform for email security monitoring, alert generation, SOAR integration, investigation data ingestion and centralized security visualization.

## 2. Deployment Environment

| Parameter | Configuration |
|---|---|
| Operating System | Windows 11 |
| SIEM Platform | Splunk Enterprise |
| Splunk Version | 10.6.1.1 |
| Deployment Type | Local SOC Lab |
| Splunk Web | http://127.0.0.1:8000 |
| HEC Port | 8088 |
| SOAR Platform | Shuffle SOAR Cloud |
| Incident Management | Jira Cloud |

## 3. Splunk Implementation

Splunk Enterprise was configured to support the following security operations:

- Email security event monitoring
- Search Processing Language (SPL) queries
- Security detection and alert generation
- Webhook-based SOAR integration
- Structured investigation data ingestion
- Investigation data validation
- SOC dashboard visualization

## 4. Investigation Index Configuration

A dedicated Splunk index was used to store normalized SOAR investigation results.

| Parameter | Value |
|---|---|
| Index Name | soc_investigations |
| Source | shuffle_soar |
| Event Type | soar_investigation |
| Data Format | JSON |
| Ingestion Method | HTTP Event Collector |
| Environment | SOC_LAB |

The dedicated index separates completed SOAR investigation records from other security monitoring data.

## 5. Investigation Data Flow

1. Splunk monitors email security events.
2. A configured alert triggers the Shuffle SOAR webhook.
3. Shuffle performs automated investigation and threat intelligence enrichment.
4. Jira incident tickets are created automatically.
5. Python retrieves completed execution results from the Shuffle API.
6. Investigation data is normalized and checked for duplicates.
7. Normalized JSON events are submitted to Splunk HEC.
8. Investigation results are displayed in Splunk Dashboard Studio.

## 6. Indexed Investigation Fields

### Email Header Fields

- sender
- subject
- email_timestamp
- mail_server
- spf
- dkim
- dmarc

### Threat Intelligence Fields

- src_ip
- domain
- isp
- country
- usage_type
- abuse_score
- total_reports
- vt_malicious
- vt_suspicious
- vt_harmless

### Investigation and Incident Fields

- execution_id
- execution_status
- execution_time
- environment
- test_event
- risk
- priority
- recommended_action
- jira_ticket
- jira_status

## 7. Investigation Data Verification

The following SPL query was used to retrieve indexed SOAR investigation records:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip risk priority execution_status
| sort jira_ticket
```

### Validated Results

| Jira Ticket | Source IP | Risk | Priority | Execution Status |
|---|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | Low | FINISHED |
| SOCIR-109 | 45.155.205.233 | High | High | FINISHED |
| SOCIR-110 | 185.220.101.1 | Medium | Medium | FINISHED |

## 8. Data Integrity Verification

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS total_events
        dc(execution_id) AS unique_executions
        dc(jira_ticket) AS unique_jira_tickets
        dc(src_ip) AS unique_source_ips
        count(eval(isnull(execution_id))) AS missing_execution_ids
| eval duplicate_events=total_events-unique_executions-missing_execution_ids
```

### Validation Results

| Metric | Result |
|---|---|
| Total Events | 3 |
| Unique Executions | 3 |
| Unique Jira Tickets | 3 |
| Unique Source IPs | 3 |
| Missing Execution IDs | 0 |
| Duplicate Events | 0 |

## 9. SOC Dashboard

**Dashboard Name:** SOC - Email Phishing Investigation Dashboard

The dashboard contains two tabs:

- SOC Overview
- SOAR & Incident Response

The dashboard provides visibility into investigation metrics, risk classifications, threat intelligence results, email authentication results, recommended response actions and Jira ticket creation results.

## 10. Security Considerations

- Token-based HEC authentication
- HTTPS-based HEC communication
- Certificate and fingerprint verification for the Python HEC integration
- Dedicated investigation index
- Duplicate ingestion prevention
- Separation of simulated and non-test investigations
- API tokens and credentials must be excluded from public repositories

## 11. Implementation Outcome

Splunk Enterprise successfully received and displayed three validated SOAR investigation records with three unique Jira incident tickets and zero duplicate events.

The implementation demonstrates practical SIEM monitoring, SOAR integration, structured data ingestion, SPL-based validation and centralized SOC investigation monitoring.