# Investigation Duplicate Prevention

## 1. Overview

A duplicate prevention mechanism was implemented within the Python-based Splunk HEC ingestion process to prevent repeated ingestion of previously processed Shuffle SOAR investigation records.

The mechanism uses unique Shuffle execution identifiers and a persistent local state file to track successfully ingested investigation records.

This implementation supports investigation data integrity, accurate dashboard counts and consistent SOC monitoring.

## 2. Implementation Objectives

- Identify investigation records using unique execution identifiers.
- Track previously ingested investigation records.
- Prevent repeated submission of existing investigation events.
- Maintain a persistent ingestion state across script executions.
- Preserve investigation data integrity.
- Maintain accurate SOC dashboard investigation counts.
- Validate duplicate prevention through repeated ingestion testing.

## 3. Implementation Configuration

| Parameter | Configuration |
|---|---|
| Programming Language | Python |
| Data Source | Shuffle SOAR |
| Input File | soar_investigations.json |
| Ingestion Script | splunk_investigation_ingestion.py |
| State File | ingested_executions.json |
| Unique Identifier | execution_id |
| Ingestion Interface | Splunk HEC |
| Target Index | soc_investigations |
| Event Source | shuffle_soar |
| Event Type | soar_investigation |
| Environment | SOC_LAB |

## 4. Supporting Files

| File | Purpose |
|---|---|
| soar_investigations.json | Contains normalized investigation records |
| splunk_investigation_ingestion.py | Processes investigation records and performs duplicate prevention |
| ingested_executions.json | Maintains previously ingested execution identifiers |

## 5. Unique Execution Identifier

Each retained Shuffle investigation record contains an execution_id field.

The execution identifier is used as the primary record identity for duplicate prevention.

Other investigation fields, including sender email address, source IP address and Jira incident identifier, provide additional investigation context.

A source IP address alone is not an appropriate unique investigation identifier because multiple legitimate investigation executions may involve the same IP address.

The execution identifier allows separate investigation executions to remain distinguishable.

## 6. Persistent Ingestion State

State File: ingested_executions.json

The local ingestion state file maintains execution identifiers associated with previously ingested investigation records.

The state file allows the ingestion process to recognize previously processed executions across separate Python script runs.

The file must remain available and consistent with the corresponding Splunk investigation dataset.

Deleting or modifying the state file may affect the duplicate prevention mechanism.

## 7. Duplicate Prevention Architecture

```text
soar_investigations.json
        |
        v
Python Ingestion Script
        |
        v
Extract Execution Identifier
        |
        v
Check Local Ingestion State
        |
        v
Execution ID Already Recorded?
        |
        +---- YES ----> Skip Duplicate
        |
        +---- NO -----> Submit to Splunk HEC
                              |
                              v
                      Successful Submission
                              |
                              v
                      Record Execution ID
                              |
                              v
                      Update Ingestion State
```

This architecture represents the logical duplicate prevention process.

## 8. Duplicate Prevention Logic

The logical ingestion process includes:

1. Load normalized investigation records.
2. Load previously ingested execution identifiers.
3. Read the execution identifier from each investigation record.
4. Check whether the execution identifier is already recorded.
5. Skip previously processed investigation records.
6. Submit new investigation records to Splunk HEC.
7. Evaluate the event submission result.
8. Record successfully ingested execution identifiers.
9. Maintain the local ingestion state.
10. Review the ingestion summary.

The exact state-file update timing and failure-handling behavior require verification against the final Python source code.

## 9. Illustrative Python Logic

The following simplified pseudocode illustrates the duplicate prevention mechanism:

```python
for record in investigation_records:

    execution_id = record["execution_id"]

    if execution_id in ingested_executions:
        print("SKIPPED")
        continue

    success = submit_to_splunk(record)

    if success:
        ingested_executions.add(execution_id)
        print("SUCCESS")
```

The example illustrates execution identifier checking and successful submission tracking.

It is not a verbatim copy of the implemented Python script. Supporting functions, authentication, state-file persistence and error handling are omitted.

## 10. Retained Investigation Baseline

| Jira Ticket | Source IP | Risk | Test Event |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | False |
| SOCIR-109 | 45.155.205.233 | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | True |

Each retained investigation contains a distinct Shuffle execution identifier.

## 11. First Ingestion Run

The first final ingestion run successfully processed all three retained investigation records.

| Parameter | Result |
|---|---|
| Input Records | 3 |
| Successfully Ingested Records | 3 |
| Failed Records | 0 |
| Ingestion Result | SUCCESS |

### Individual Investigation Results

| Jira Ticket | Result |
|---|---|
| SOCIR-108 | SUCCESS |
| SOCIR-109 | SUCCESS |
| SOCIR-110 | SUCCESS |

The successful ingestion results established the initial investigation baseline.

## 12. Second Ingestion Run

The ingestion script was executed again using the same normalized investigation dataset.

The duplicate prevention mechanism recognized the previously ingested execution identifiers.

| Parameter | Result |
|---|---|
| Input Records | 3 |
| Previously Ingested Records Skipped | 3 |
| Newly Ingested Records | 0 |
| Duplicate Prevention Test | PASSED |

### Individual Investigation Results

| Jira Ticket | Result |
|---|---|
| SOCIR-108 | SKIPPED |
| SOCIR-109 | SKIPPED |
| SOCIR-110 | SKIPPED |

All three repeated investigation records were skipped successfully.

## 13. Ingestion Run Comparison

| Parameter | First Run | Second Run |
|---|---|---|
| Input Records | 3 | 3 |
| Successfully Ingested | 3 | 0 |
| Duplicate Records Skipped | 0 | 3 |
| New Investigation Events | 3 | 0 |
| Cumulative Stored Investigation Events | 3 | 3 |

The repeated ingestion test demonstrated that the same retained dataset did not generate additional investigation events.

## 14. Splunk Duplicate Event Verification

The following SPL query can be used to identify repeated execution identifiers:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS event_count by execution_id
| where event_count > 1
```

Expected Result:

No matching duplicate execution records.

The retained investigation dataset successfully passed duplicate event verification.

## 15. Investigation Data Integrity Validation

The following SPL query can be used to compare total investigation records with unique execution identifiers:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS total_records
        dc(execution_id) AS unique_executions
        dc(src_ip) AS unique_source_ips
        dc(jira_ticket) AS unique_jira_tickets
        count(execution_id) AS records_with_execution_id
| eval missing_execution_ids=total_records-records_with_execution_id
| eval duplicate_records=records_with_execution_id-unique_executions
```

### Expected Baseline Results

| Field | Expected Value |
|---|---|
| total_records | 3 |
| unique_executions | 3 |
| unique_source_ips | 3 |
| unique_jira_tickets | 3 |
| records_with_execution_id | 3 |
| missing_execution_ids | 0 |
| duplicate_records | 0 |

This query separately identifies missing execution identifiers and repeated execution identifiers.

The retained investigation baseline was previously validated with three unique execution identifiers and zero duplicate investigation events.

## 16. Dashboard Duplicate Monitoring

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

Relevant Dashboard Panels:

- Total Investigations
- Jira Tickets Created
- Duplicate Events

Validated Dashboard Results:

| Dashboard Panel | Value |
|---|---|
| Total Investigations | 3 |
| Jira Tickets Created | 3 |
| Duplicate Events | 0 |

Duplicate prevention supports accurate dashboard aggregation and investigation reporting.

## 17. Difference Between Alert Suppression and Ingestion Deduplication

The project contains multiple duplicate control mechanisms operating at different stages.

| Mechanism | Purpose |
|---|---|
| Splunk Detection Search dedup | Remove repeated matching email records within search results |
| Splunk Alert Throttling | Suppress repeated alert triggers based on configured fields |
| Python Execution ID Tracking | Prevent repeated ingestion of previously processed Shuffle executions |
| Splunk Duplicate Verification | Identify duplicate investigation events already stored in Splunk |

Python ingestion deduplication does not independently prevent Shuffle from creating additional Jira tickets.

It specifically addresses repeated ingestion of previously processed investigation executions into Splunk Enterprise.

## 18. Operational Benefits

The implemented duplicate prevention mechanism supports:

- Accurate investigation counts.
- Consistent risk distribution reporting.
- Reduced redundant event ingestion.
- Improved investigation data integrity.
- Reliable dashboard visualization.
- Repeatable manual ingestion execution.
- Reduced unnecessary duplicate event storage.

These benefits were demonstrated within the retained three-record SOC lab dataset.

## 19. Security and Operational Considerations

- Protect the ingestion state file against unauthorized modification.
- Maintain backups of important investigation data.
- Avoid deleting the state file without reviewing existing Splunk events.
- Keep API keys and HEC tokens confidential.
- Review investigation JSON files before public sharing.
- Exclude sensitive credential files from public repositories.
- Use sanitized example state files for public documentation where appropriate.
- Validate investigation data after ingestion.
- Review failed or interrupted ingestion runs before retrying.

## 20. Validation Results

| Validation Parameter | Result |
|---|---|
| Unique Execution Identifier Tracking | PASSED |
| Initial Investigation Ingestion | 3/3 SUCCESS |
| Persistent State File Usage | Verified |
| Repeated Ingestion Test | PASSED |
| Previously Ingested Records Skipped | 3 |
| New Events During Second Run | 0 |
| Unique Execution IDs | 3 |
| Duplicate Stored Investigation Events | 0 |
| Dashboard Duplicate Count | 0 |
| Investigation Baseline Validation | 8/8 PASSED |

## 21. Implementation Limitations

- Duplicate prevention was validated using three selected investigation records.
- The mechanism depends on a persistent local state file.
- Concurrent ingestion processes were not tested.
- Distributed ingestion state management was not implemented.
- State-file corruption and recovery scenarios were not tested.
- Automatic reconciliation between the state file and Splunk was not validated.
- Interrupted ingestion and state-file update scenarios were not comprehensively tested.
- Exactly-once delivery is not guaranteed.
- HEC indexer acknowledgment functionality was not validated.
- Production-scale ingestion performance was not evaluated.
- Exact state-file structure and error-handling behavior require final source-code verification.

## 22. Future Enhancement Recommendations

Potential improvements for production-oriented implementations include:

- Transactional ingestion state management.
- Centralized execution identifier storage.
- Automated state reconciliation with Splunk.
- Controlled retry and recovery mechanisms.
- Concurrent processing safeguards.
- State-file backup and recovery procedures.
- Ingestion failure monitoring and alerting.
- Scheduled investigation ingestion.

These enhancements are recommendations and were not implemented in the retained project configuration.

## 23. Conclusion

The Python-based duplicate prevention mechanism successfully prevented repeated ingestion of previously processed Shuffle SOAR investigation records.

The first ingestion run successfully submitted all three retained investigation records to Splunk Enterprise.

The second ingestion run skipped all three previously processed records.

Subsequent Splunk validation confirmed three unique investigation execution identifiers and zero duplicate investigation events.

The implementation supports accurate SOC dashboard reporting and consistent investigation data integrity within the validated lab environment.

Duplicate Prevention Validation Status: PASSED

Environment: SOC_LAB