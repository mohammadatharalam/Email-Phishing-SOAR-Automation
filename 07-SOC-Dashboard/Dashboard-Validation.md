# SOC Dashboard Validation

## 1. Purpose and scope

This document records the validation of the SOC - Email Phishing Investigation Dashboard implemented in Splunk Dashboard Studio for the email phishing investigation and SOAR automation lab. Validation covers the saved dashboard configuration, consolidated SPL checks, historical investigation records, and evidence inventory. It does not establish production detection accuracy or continuous ingestion.

## 2. Validation environment

- Platform: Splunk Enterprise and Dashboard Studio on Windows 11.
- Investigation workflow: Shuffle SOAR, VirusTotal, AbuseIPDB and Jira Cloud.
- Integration: Python retrieval and normalization of Shuffle execution results, followed by Splunk HEC ingestion.
- Email data: `index=email_security sourcetype=email_headers`.
- Investigation data: `index=soc_investigations source="shuffle_soar" event_type="soar_investigation"`.
- Validation time range: All Time for the historical lab baseline. The saved dashboard default is `-24h@h,now`.
- Approved baseline: SOCIR-108, SOCIR-109 and SOCIR-110.

## 3. Dashboard structure and configuration

| Check | Observed result | Status |
|---|---|---|
| Dashboard tabs | 2 | PASS |
| SOC Overview panels | 7 | PASS |
| SOAR & Incident Response panels | 16 | PASS |
| Visualizations | 23 | PASS |
| Search data sources | 23 | PASS |
| Global time range inputs | 1 | PASS |
| Panel background | #1E293B across 23 panels | PASS |
| Explicit interval refresh | 19 sources, 300 seconds | PASS |
| Sources without explicit refresh | 4 | Verified |

The visualization inventory contains eight single values, seven tables, four column charts, three pie charts and one line chart. Configuration was inspected through the exported JSON. Refresh settings do not schedule Python ingestion.

## 4. SOC Overview validation

| Metric | Observed value | Status |
|---|---:|---|
| Raw email events | 5 | PASS |
| Unique email records | 2 | PASS |
| Duplicate email events | 3 | PASS |
| Unique source IPs | 2 | PASS |
| Unique LOW severity emails | 1 | PASS |
| Unique UNKNOWN severity emails | 1 | PASS |

Email deduplication uses sender, subject, source IP and timestamp. Two duplicate groups were observed, containing three and two raw events respectively. Neither group had a missing deduplication key. The original cause of repeated ingestion was not investigated.

### Authentication reconciliation

| Authentication result | Raw events | Unique emails |
|---|---:|---:|
| SPF PASS | 5 | 2 |
| SPF UNKNOWN | 0 | 0 |
| DKIM PASS | 2 | 1 |
| DKIM UNKNOWN | 3 | 1 |
| DMARC PASS | 2 | 1 |
| DMARC UNKNOWN | 3 | 1 |

The authentication chart and activity chart operate on raw events, whereas Total Emails and several other overview panels use deduplicated records. The different counts are therefore consistent with their respective query logic. This reconciliation does not remove duplicate events from the index.

## 5. SOAR investigation integrity

| Check | Observed result | Status |
|---|---:|---|
| Investigation events | 3 | PASS |
| Unique execution IDs | 3 | PASS |
| Unique Jira tickets | 3 | PASS |
| Unique source IPs | 3 | PASS |
| Duplicate investigation events | 0 | PASS |
| Missing execution IDs | 0 | PASS |
| High risk | 1 | PASS |
| Medium risk | 1 | PASS |
| Low risk | 1 | PASS |
| Simulated investigations | 2 | PASS |
| Non-test investigations | 1 | PASS |

| Jira ticket | Risk | Priority | Investigation type |
|---|---|---|---|
| SOCIR-108 | Low | Low | Non-test |
| SOCIR-109 | High | High | Simulated |
| SOCIR-110 | Medium | Medium | Simulated |

Each risk category represents one third of the baseline (33.33% rounded). Simulated investigations represent 66.67%, and non-test investigations represent 33.33%. Non-test is a lab record flag, not proof of a confirmed malicious email. The SOAR searches are restricted to the three approved tickets.

## 6. Threat intelligence and email authentication

The following historical enrichment values were reconciled with the retained investigation records. They are not fresh reputation lookups.

| Jira ticket | Abuse score | Total reports | VT malicious | VT suspicious | VT harmless | VT undetected | VT timeout |
|---|---:|---:|---:|---:|---:|---:|---:|
| SOCIR-108 | 0 | 0 | 0 | 0 | 55 | 37 | 0 |
| SOCIR-109 | 0 | 0 | 16 | 0 | 43 | 33 | 0 |
| SOCIR-110 | 100 | 497 | 13 | 5 | 47 | 27 | 0 |

| Jira ticket | SPF | DKIM | DMARC | Initial severity | Final risk |
|---|---|---|---|---|---|
| SOCIR-108 | PASS | PASS | PASS | Low | Low |
| SOCIR-109 | FAIL | FAIL | FAIL | High | High |
| SOCIR-110 | PASS | FAIL | FAIL | Medium | Medium |

Email header fields, source IP, domain, ISP, country and usage type were also compared with the retained records. Actual email addresses, IP addresses and execution identifiers are omitted here to minimize disclosure. The medium and high cases were manually simulated in Shuffle; they do not establish that the scheduled Splunk alert assigned those initial severities. Reputation scores and authentication results are indicators, not proof of phishing or safety.

## 7. Jira and workflow execution validation

| Jira ticket | HTTP creation status | Environment | Execution status |
|---|---:|---|---|
| SOCIR-108 | 201 | SOC_LAB | FINISHED |
| SOCIR-109 | 201 | SOC_LAB | FINISHED |
| SOCIR-110 | 201 | SOC_LAB | FINISHED |

All three retained Jira creation responses were successful. Risk, priority, investigation type and recommended action were reconciled against the normalized data. The low-risk recommendation was routine monitoring and documentation; medium-risk recommendations included related-log investigation and IOC validation; high-risk recommendations included escalation and consideration of blocking if malicious activity is confirmed. These are recommendations, not evidence of completed containment.

The execution metadata check confirmed three unique execution identifiers and retained execution timestamps. The dashboard displays formatted Splunk `_time` in its investigation and execution time columns; this is distinct from directly displaying the original `execution_time` field. Jira tracking reflects creation results, not live assignment, resolution or closure. FINISHED alone does not establish success of every workflow action.

## 8. Duplicate prevention and integration validation

The initial HEC ingestion submitted three approved investigation records successfully. A subsequent run skipped all three previously tracked execution IDs. Following private credential migration and portable path configuration, the baseline-only ingestion run again skipped three records, submitted zero and reported zero failures. Splunk retained three unique investigation events with no duplicates. The ingestion state was checked against its backup.

HEC connectivity was tested separately. Connectivity test events are excluded by the investigation source and event-type filters. The current migration safety guard prevents submission of previously untracked execution IDs; it is not a general-purpose new-record ingestion implementation. Indexer acknowledgment, concurrent ingestion and exactly-once delivery were not established.

## 9. Evidence inventory

Evidence directory: `08-Evidence-Screenshots/Dashboard-SPL-Validation/`.

| Evidence file | Validation purpose |
|---|---|
| 01-Raw-vs-Unique-Email-Count.png | Raw, unique and duplicate email counts |
| 02-Authentication-Comparison.png | Raw versus unique authentication counts |
| 03-Duplicate-Group-Verification.png | Duplicate groups and missing-key check |
| 04-SOAR-Investigation-KPI-Validation.png | Investigation KPIs and execution ID integrity |
| 05-Risk-and-Investigation-Type-Validation.png | Risk and investigation type distribution |
| 06-Threat-Intelligence-Validation.png | VirusTotal and AbuseIPDB metrics |
| 07-Email-Header-and-Authentication-Validation.png | Email header and authentication fields |
| 08-IOC-and-Network-Metadata-Validation.png | IOC and network enrichment fields |
| 09-Risk-Assessment-and-Recommended-Actions.png | Risk, priority and recommendations |
| 10-Jira-Incident-Tracking-Validation.png | Jira creation status and metadata |
| 11-Investigation-Execution-Details-Validation.png | Workflow execution metadata |

PowerShell evidence inventory verification returned 11 expected PNG files, 11 non-empty files and PASS. File count and size checks do not independently establish image content correctness. Raw evidence must be reviewed and sanitized before public publication.

## 10. Limitations and outstanding checks

- Consolidated runtime SPL checks validate baseline metrics and fields, not independent execution of every configured panel query under every condition.
- The three-ticket filter excludes future investigations unless updated.
- Historical records may not appear under the default last-24-hours time range.
- Dashboard restoration and all conditional formatting boundaries have not been practically tested.
- Fixed KPI colors and series-order palettes must not be interpreted as dynamic detection logic. The HTTP status color range can show values above 201 in green.
- Original email duplication root cause remains unverified.
- No continuous Python retrieval, live Jira lifecycle synchronization, automated containment or production detection accuracy has been demonstrated.
- Architecture diagram correction verification, evidence sanitization and final repository security review remain pending.

## 11. Final validation conclusion

The saved dashboard configuration and retained three-investigation lab baseline satisfy the documented structural, data integrity and consolidated runtime checks. The evidence inventory is complete for the recorded SPL validation exercises. Results are accepted for the defined lab scope, subject to the limitations above. This conclusion does not certify production readiness.

Related documentation: `Dashboard-Overview.md`, `SOC-Overview-Panels.md`, `SOAR-Incident-Response-Panels.md`, `Dashboard-SPL-Queries.md`, and `Dashboard-Configuration.md`.
