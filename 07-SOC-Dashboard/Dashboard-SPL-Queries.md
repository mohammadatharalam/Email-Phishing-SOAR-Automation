# Dashboard SPL Queries

**Project:** SOAR EDE — Automated Email Phishing Detection, Investigation & Incident Response  
**Validation date:** 21 December 2026

## 1. Scope and configuration

This document records the 23 configured searches directly from `dashboard_current_backup.json`. The dashboard has two tabs, with seven SOC Overview panels and sixteen SOAR & Incident Response panels. Searches inherit the global time token. Nineteen searches explicitly refresh every 300 seconds; four have no explicit refresh setting. Baseline results below refer to All time, not necessarily the default time range. SOAR searches are restricted to SOCIR-108, SOCIR-109 and SOCIR-110. No dashboard configuration was changed.


## 2. SOC Overview


### 1. Total Emails

- Data source: `Total_Emails`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts unique email records using the four-field key.
- Baseline output: 2.

```spl
index=email_security sourcetype=email_headers
| dedup sender subject src_ip timestamp
| stats count AS total_emails
```


### 2. Unique Source IPs

- Data source: `Unique_Source_IPs`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct source IPs.
- Baseline output: 2.

```spl
index=email_security sourcetype=email_headers
| stats dc(src_ip) AS unique_ips
```


### 3. Email Severity Distribution

- Data source: `Email_Severity_Distribution`
- Visualization: `splunk.pie`
- Explicit refresh: 300 seconds
- Purpose: Groups deduplicated emails by normalized severity.
- Baseline output: LOW 1; UNKNOWN 1.

```spl
index=email_security sourcetype=email_headers
| dedup sender subject src_ip timestamp
| eval severity=coalesce(severity,"Unknown")
| eval severity=upper(severity)
| stats count AS emails BY severity
```


### 4. Top 10 Source IPs

- Data source: `Top_Source_IPs`
- Visualization: `splunk.column`
- Explicit refresh: Not configured
- Purpose: Ranks source IPs by deduplicated email count.
- Baseline output: 2 IPs, 1 each.

```spl
index=email_security sourcetype=email_headers
| dedup sender subject src_ip timestamp
| stats count AS email_count by src_ip
| sort - email_count
| head 10
```


### 5. Email Authentication Analysis

- Data source: `Email_Authentication_Analysis1`
- Visualization: `splunk.column`
- Explicit refresh: Not configured
- Purpose: Counts authentication outcomes across raw events, not unique emails.
- Baseline output: SPF PASS 5; DKIM and DMARC each PASS 2, UNKNOWN 3.

```spl
index=email_security sourcetype=email_headers
| eval SPF=upper(coalesce(spf,"unknown")), DKIM=upper(coalesce(dkim,"unknown")), DMARC=upper(coalesce(dmarc,"unknown"))
| table SPF DKIM DMARC
| untable event Authentication Status
| chart count over Authentication by Status
| fillnull value=0
```


### 6. Email Activity Over Time

- Data source: `Email_Activity_Over_Time`
- Visualization: `splunk.line`
- Explicit refresh: Not configured
- Purpose: Counts raw events in hourly buckets.
- Baseline output: 5 raw events across the all-time range.

```spl
index=email_security sourcetype=email_headers
| timechart span=1h count AS email_count
```


### 7. Recent Email Investigations

- Data source: `Recent_Email_Investigations`
- Visualization: `splunk.table`
- Explicit refresh: Not configured
- Purpose: Shows up to 20 latest deduplicated email records.
- Baseline output: 2 rows.

```spl
index=email_security sourcetype=email_headers
| sort 0 - _time
| dedup sender subject src_ip timestamp
| eval spf=upper(coalesce(spf,"UNKNOWN"))
| eval dkim=upper(coalesce(dkim,"UNKNOWN"))
| eval dmarc=upper(coalesce(dmarc,"UNKNOWN"))
| eval severity=upper(coalesce(severity,"UNKNOWN"))
| eval Time=strftime(_time,"%d-%m-%Y %H:%M:%S")
| table Time sender subject src_ip spf dkim dmarc severity
| rename sender AS Sender subject AS Subject src_ip AS "Source IP" spf AS SPF dkim AS DKIM dmarc AS DMARC severity AS "Initial Severity"
| head 20
```


## 3. SOAR & Incident Response


### 8. Total Investigations

- Data source: `SOAR_Total_Investigations`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct execution IDs.
- Baseline output: 3.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| stats dc(execution_id) AS total_investigations
```


### 9. Jira Tickets Created

- Data source: `SOAR_Jira_Tickets_Created`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct tickets with HTTP 201.
- Baseline output: 3.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
jira_status=201
| stats dc(jira_ticket) AS total_jira_tickets
```


### 10. Duplicate Events

- Data source: `SOAR_Duplicate_Events`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Subtracts distinct execution IDs from raw count. Missing IDs can inflate this metric.
- Baseline output: 0.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| stats count AS total_events dc(execution_id) AS unique_executions
| eval duplicate_events=total_events-unique_executions
| table duplicate_events
```


### 11. High Risk Investigations

- Data source: `SOAR_High_Risk_Investigations`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct High risk executions.
- Baseline output: 1.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
risk="High"
| stats dc(execution_id) AS high_risk_investigations
```


### 12. Medium Risk Investigations

- Data source: `SOAR_Medium_Risk_Investigations`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct Medium risk executions.
- Baseline output: 1.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
risk="Medium"
| stats dc(execution_id) AS medium_risk_investigations
```


### 13. Low Risk Investigations

- Data source: `SOAR_Low_Risk_Investigations`
- Visualization: `splunk.singlevalue`
- Explicit refresh: 300 seconds
- Purpose: Counts distinct Low risk executions.
- Baseline output: 1.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
risk="Low"
| stats dc(execution_id) AS low_risk_investigations
```


### 14. Risk Distribution

- Data source: `SOAR_Risk_Distribution`
- Visualization: `splunk.pie`
- Explicit refresh: 300 seconds
- Purpose: Groups deduplicated executions by risk.
- Baseline output: 1 each; 33.33% each.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| stats count AS investigations BY risk
| eval risk_order=case(risk="High",1,risk="Medium",2,risk="Low",3,true(),4)
| sort 0 risk_order
| table risk investigations
```


### 15. Investigation Type

- Data source: `SOAR_Investigation_Type`
- Visualization: `splunk.pie`
- Explicit refresh: 300 seconds
- Purpose: Maps test flags to investigation types.
- Baseline output: 2 Simulated (66.67%); 1 Non-test (33.33%).

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| eval investigation_type=case(
    test_event="true","Simulated",
    test_event="false","Non-test",
    true(),"Unknown")
| stats count AS investigations BY investigation_type
| eval display_order=case(investigation_type="Simulated",1,investigation_type="Non-test",2,true(),3)
| sort 0 display_order
| table investigation_type investigations
```


### 16. VirusTotal Analysis

- Data source: `SOAR_VirusTotal_Analysis`
- Visualization: `splunk.column`
- Explicit refresh: 300 seconds
- Purpose: Converts historical engine counts to numbers for charting.
- Baseline output: Malicious/Suspicious/Harmless: 0/0/55; 16/0/43; 13/5/47.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| sort 0 jira_ticket
| eval Malicious=tonumber(vt_malicious),
       Suspicious=tonumber(vt_suspicious),
       Harmless=tonumber(vt_harmless)
| table src_ip Malicious Suspicious Harmless
| rename src_ip AS "Source IP"
```


### 17. AbuseIPDB Analysis

- Data source: `SOAR_AbuseIPDB_Analysis`
- Visualization: `splunk.column`
- Explicit refresh: 300 seconds
- Purpose: Displays historical confidence scores and report counts. These have different scales.
- Baseline output: Score/reports: 0/0; 0/0; 100/497.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| sort 0 jira_ticket
| eval "Confidence Score"=tonumber(abuse_score),
       "Total Reports"=tonumber(total_reports)
| table src_ip "Confidence Score" "Total Reports"
| rename src_ip AS "Source IP"
```


### 18. Email Header Analysis

- Data source: `SOAR_Email_Header_Analysis`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Displays stored sender, subject, email timestamp and mail server.
- Baseline output: 3 rows; Amazon SES, Unknown, Unknown.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| sort 0 jira_ticket
| table jira_ticket sender subject email_timestamp mail_server
| rename jira_ticket AS "Jira Ticket",
         sender AS "Sender Email",
         subject AS "Email Subject",
         email_timestamp AS "Email Timestamp",
         mail_server AS "Mail Server"
```


### 19. Email Authentication Analysis

- Data source: `SOAR_Email_Authentication_Analysis`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Normalizes stored authentication outcomes.
- Baseline output: PASS/PASS/PASS; FAIL/FAIL/FAIL; PASS/FAIL/FAIL.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| sort 0 jira_ticket
| eval SPF=upper(coalesce(spf,"Unknown")),
       DKIM=upper(coalesce(dkim,"Unknown")),
       DMARC=upper(coalesce(dmarc,"Unknown"))
| table jira_ticket sender src_ip SPF DKIM DMARC risk
| rename jira_ticket AS "Jira Ticket",
         sender AS "Sender Email",
         src_ip AS "Source IP",
         risk AS "Risk Classification"
```


### 20. IOC & Threat Intelligence

- Data source: `SOAR_IOC_Threat_Intelligence`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Displays source IP, network metadata and enrichment values.
- Baseline output: 3 rows; countries US, RU, DE.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| sort 0 jira_ticket
| table jira_ticket src_ip domain isp country usage_type abuse_score total_reports vt_malicious vt_suspicious vt_harmless
| rename jira_ticket AS "Jira Ticket",
         src_ip AS "Source IP",
         domain AS "Domain Name",
         isp AS "ISP",
         country AS "Country",
         usage_type AS "Usage Type",
         abuse_score AS "Abuse Score",
         total_reports AS "Total Reports",
         vt_malicious AS "VT Malicious",
         vt_suspicious AS "VT Suspicious",
         vt_harmless AS "VT Harmless"
```


### 21. Risk Assessment & Recommended Actions

- Data source: `SOAR_Risk_Assessment_Actions`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Sorts risk and displays priority and recommended actions; Critical is supported in ordering but absent from baseline.
- Baseline output: High, Medium, Low; matching priorities.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| eval risk_order=case(
    risk="Critical",1,
    risk="High",2,
    risk="Medium",3,
    risk="Low",4,
    true(),5)
| eval investigation_type=case(
    test_event="true","Simulated",
    test_event="false","Non-test",
    true(),"Unknown")
| sort 0 risk_order jira_ticket
| table jira_ticket src_ip risk priority investigation_type recommended_action
| rename jira_ticket AS "Jira Ticket",
         src_ip AS "Source IP",
         risk AS "Risk Classification",
         priority AS "Priority",
         investigation_type AS "Investigation Type",
         recommended_action AS "Recommended Action"
```


### 22. Jira Incident Tracking

- Data source: `SOAR_Jira_Incident_Tracking`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Classifies stored HTTP status and formats Splunk event time.
- Baseline output: 3 Created Successfully; HTTP 201.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| eval creation_status=case(
    tonumber(jira_status)=201,"Created Successfully",
    isnull(jira_status),"Unknown",
    true(),"Review Required")
| eval investigation_type=case(
    test_event="true","Simulated",
    test_event="false","Non-test",
    true(),"Unknown")
| eval investigation_time=strftime(_time,"%Y-%m-%d %H:%M:%S")
| sort 0 jira_ticket
| table jira_ticket investigation_time src_ip risk priority investigation_type jira_status creation_status
| rename jira_ticket AS "Jira Ticket",
         investigation_time AS "Investigation Time",
         src_ip AS "Source IP",
         risk AS "Risk Classification",
         priority AS "Priority",
         investigation_type AS "Investigation Type",
         jira_status AS "HTTP Status",
         creation_status AS "Ticket Creation Status"
```


### 23. Investigation Execution Details

- Data source: `SOAR_Investigation_Execution_Details`
- Visualization: `splunk.table`
- Explicit refresh: 300 seconds
- Purpose: Displays execution metadata and formats _time into the output execution_time field.
- Baseline output: 3 FINISHED; SOC_LAB; 3 distinct IDs.

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| dedup execution_id
| eval investigation_type=case(
    test_event="true","Simulated",
    test_event="false","Non-test",
    true(),"Unknown")
| eval execution_time=strftime(_time,"%Y-%m-%d %H:%M:%S")
| sort 0 jira_ticket
| table jira_ticket execution_id execution_time environment execution_status investigation_type
| rename jira_ticket AS "Jira Ticket",
         execution_id AS "Execution ID",
         execution_time AS "Execution Time",
         environment AS "Environment",
         execution_status AS "Execution Status",
         investigation_type AS "Investigation Type"
```


## 4. Runtime validation and evidence

The following are consolidated read-only validation checks, not replacements for the configured searches above. The user executed them with All time selected and supplied screenshots. Evidence files were subsequently confirmed by PowerShell to exist, with all eleven filenames matching and nonzero sizes.

| Evidence file | Verified result |
|---|---|
| 01-Raw-vs-Unique-Email-Count.png | 5 raw events, 2 unique emails, difference 3 |
| 02-Authentication-Comparison.png | Raw and unique authentication counts reconciled |
| 03-Duplicate-Group-Verification.png | Groups of 3 and 2 events; 2 and 1 duplicates; no missing keys |
| 04-SOAR-Investigation-KPI-Validation.png | 3 investigations, 3 tickets, 0 duplicates, 1 each risk, 0 missing execution IDs |
| 05-Risk-and-Investigation-Type-Validation.png | 1 each risk; 2 simulated and 1 non-test |
| 06-Threat-Intelligence-Validation.png | 21 historical enrichment values matched |
| 07-Email-Header-and-Authentication-Validation.png | Header, authentication, severity and risk fields matched |
| 08-IOC-and-Network-Metadata-Validation.png | 30 network and enrichment field values matched |
| 09-Risk-Assessment-and-Recommended-Actions.png | Priorities, classifications and recommended actions matched |
| 10-Jira-Incident-Tracking-Validation.png | Three historical HTTP 201 responses |
| 11-Investigation-Execution-Details-Validation.png | Three distinct IDs, FINISHED, SOC_LAB; original and displayed timestamps present |

Evidence directory: `../08-Evidence-Screenshots/Dashboard-SPL-Validation/` (private local evidence).

### 4.1 Raw versus unique email validation SPL

```spl
index=email_security sourcetype=email_headers
| eventstats count AS Raw_Email_Events
| dedup sender subject src_ip timestamp
| stats max(Raw_Email_Events) AS Raw_Email_Events count AS Unique_Email_Records
| eval Duplicate_Email_Events=Raw_Email_Events-Unique_Email_Records
```

| Metric | Raw | Unique |
|---|---:|---:|
| Emails | 5 | 2 |
| SPF PASS | 5 | 2 |
| SPF UNKNOWN | 0 | 0 |
| DKIM PASS | 2 | 1 |
| DKIM UNKNOWN | 3 | 1 |
| DMARC PASS | 2 | 1 |
| DMARC UNKNOWN | 3 | 1 |

The educational email has three records and the promotional email has two. All four deduplication keys are present. The authentication chart and hourly activity search count raw events; the total email panel deduplicates them. The original cause of repeated ingestion was not established. This is separate from the SOAR baseline, which has zero duplicate executions.

### 4.2 Consolidated SOAR KPI validation SPL

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
jira_ticket IN ("SOCIR-108","SOCIR-109","SOCIR-110")
| stats count AS Total_Events
        dc(execution_id) AS Total_Investigations
        dc(eval(if(jira_status=201,jira_ticket,null()))) AS Jira_Tickets_Created
        dc(eval(if(risk="High",execution_id,null()))) AS High_Risk
        dc(eval(if(risk="Medium",execution_id,null()))) AS Medium_Risk
        dc(eval(if(risk="Low",execution_id,null()))) AS Low_Risk
        count(eval(isnull(execution_id) OR execution_id="")) AS Missing_Execution_IDs
| eval Duplicate_Events=Total_Events-Total_Investigations
| table Total_Investigations Jira_Tickets_Created Duplicate_Events High_Risk Medium_Risk Low_Risk Missing_Execution_IDs
```

### 4.3 Approved investigation baseline

| Ticket | Risk / priority | Type | SPF/DKIM/DMARC | Abuse score/reports | VT malicious/suspicious/harmless/undetected/timeout | Jira HTTP |
|---|---|---|---|---|---|---|
| SOCIR-108 | Low | Non-test | PASS/PASS/PASS | 0/0 | 0/0/55/37/0 | 201 |
| SOCIR-109 | High | Simulated | FAIL/FAIL/FAIL | 0/0 | 16/0/43/33/0 | 201 |
| SOCIR-110 | Medium | Simulated | PASS/FAIL/FAIL | 100/497 | 13/5/47/27/0 | 201 |

## 5. Limitations and security

- The 23 configured searches were reviewed from JSON. Consolidated runtime checks validate baseline data and metrics; they are not separate fresh executions of every configured search.
- Hardcoded ticket filters exclude future investigations. Refreshing searches does not itself retrieve new Shuffle executions or synchronize Jira lifecycle status.
- HTTP 201 represents historical ticket creation, not current ticket status. FINISHED does not independently prove every action succeeded or that an incident was resolved.
- The displayed investigation and execution timestamps derive from Splunk `_time`; the original execution timestamp is stored separately as epoch seconds. Validation queries used a different date format from the configured SOAR tables.
- Medium and High cases were manually simulated; results do not establish independent detection accuracy. Threat intelligence is historical, not a fresh reputation lookup. Recommended actions are not evidence of executed containment.
- Raw evidence may contain sender addresses, IPs, execution IDs and other lab identifiers. Keep private originals excluded from Git and review sanitized copies before publication. No credentials or actual sender/IP/execution values are reproduced in this document.
- Evidence count and size verification does not independently establish file integrity or publication safety. Final repository security review and architecture diagram correction verification remain pending.

## 6. Conclusion

All 23 configured SPL sources were mapped and reviewed. Consolidated runtime checks matched the retained baseline and reconciled the raw-versus-unique email counts. The dashboard is a controlled lab monitoring and investigation demonstration, not a production incident response or continuous ingestion system.
