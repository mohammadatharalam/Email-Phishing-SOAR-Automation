# Investigation Data Normalization

## 1. Overview

Data normalization was implemented using Python to convert raw Shuffle SOAR workflow execution responses into structured investigation records suitable for Splunk Enterprise ingestion and dashboard visualization.

The normalization process combines execution metadata, email security information, threat intelligence enrichment results, risk classifications and Jira incident creation outcomes into a consistent JSON structure.

## 2. Normalization Objectives

- Extract relevant information from nested Shuffle API responses.
- Process individual workflow action results.
- Standardize investigation field names.
- Handle differences in historical response structures.
- Preserve email authentication and threat intelligence information.
- Extract risk classifications and recommended response actions.
- Associate investigation records with Jira incident identifiers.
- Retain the selected investigation baseline.
- Generate structured JSON output for Splunk ingestion.

## 3. Implementation Configuration

| Parameter | Configuration |
|---|---|
| Programming Language | Python |
| Data Source | Shuffle SOAR Cloud API |
| Input Format | JSON |
| Initial Development Script | shuffle_execution_fetch.py |
| Final Retrieval Script | shuffle_execution_fetch_updated.py |
| Output File | soar_investigations.json |
| Output Format | Structured JSON |
| Environment | SOC_LAB |
| Final Retained Records | 3 |
| Destination Index | soc_investigations |

## 4. Normalization Architecture

```text
Raw Shuffle API Response
        |
        v
Workflow Execution Retrieval
        |
        v
Workflow Action Result Extraction
        |
        v
Response Structure Handling
        |
        v
Investigation Field Normalization
        |
        v
Final Investigation Baseline Selection
        |
        v
soar_investigations.json
        |
        v
Splunk HEC Ingestion
```

The architecture represents the logical data processing stages rather than an exact source-code execution sequence.

## 5. Workflow Action Data Sources

| Workflow Action | Extracted Information |
|---|---|
| IOC_Extraction | Email header information and source IP |
| AbuseIPDB_Enrichment | Abuse reputation and infrastructure details |
| VirusTotal_Enrichment | Security engine reputation results |
| Risk_Classification | Investigation risk and recommended response |
| Jira_Incident_Creation | Jira incident creation information |

Execution identifiers, execution timestamps and execution status are obtained from the corresponding Shuffle execution records.

## 6. Normalized Investigation Schema

### 6.1 Execution Metadata

| Normalized Field | Description |
|---|---|
| event_type | Investigation event category |
| environment | Investigation environment |
| test_event | Indicates whether the investigation is simulated |
| execution_id | Unique Shuffle execution identifier |
| execution_status | Shuffle execution completion status |
| execution_time | Recorded workflow execution time |

### 6.2 Email Security Fields

| Normalized Field | Description |
|---|---|
| email_timestamp | Original email event timestamp |
| sender | Sender email address |
| subject | Email subject |
| src_ip | Extracted source IP address |
| mail_server | Associated mail server |
| spf | SPF authentication result |
| dkim | DKIM authentication result |
| dmarc | DMARC authentication result |
| initial_severity | Initial investigation severity |

### 6.3 AbuseIPDB Fields

| Original API Field | Normalized Field |
|---|---|
| abuseConfidenceScore | abuse_score |
| totalReports | total_reports |
| isp | isp |
| domain | domain |
| countryCode | country |
| usageType | usage_type |

### 6.4 VirusTotal Fields

| Reputation Result | Normalized Field |
|---|---|
| Malicious | vt_malicious |
| Suspicious | vt_suspicious |
| Harmless | vt_harmless |
| Undetected | vt_undetected |
| Timeout | vt_timeout |

### 6.5 Risk Assessment Fields

| Normalized Field | Description |
|---|---|
| risk | Final investigation risk classification |
| priority | Generated incident priority |
| recommended_action | Recommended incident response action |

### 6.6 Jira Incident Fields

| Normalized Field | Description |
|---|---|
| jira_ticket | Created Jira incident identifier |
| jira_status | HTTP status returned during incident creation |

## 7. Historical Response Structure Handling

During initial development, differences were identified in historical Shuffle workflow execution responses.

Some Risk_Classification action responses contained structured JSON objects, while older responses contained string-based risk information.

The initial normalization process encountered an error when dictionary operations were attempted on a string response.

The response handling logic was updated to support these differences.

### Response Handling Approach

- Retrieve the risk classification response.
- Check whether the response is a string.
- Attempt JSON parsing where applicable.
- Handle recognized risk classification strings.
- Verify that the resulting structure is a dictionary.
- Use an empty dictionary fallback for unsupported response structures.

This approach addressed the dictionary-access error encountered during initial development.

The final Shuffle risk classification and Jira incident creation configurations were preserved without modification.

## 8. Final Investigation Baseline

The final normalization process was restricted to the three selected investigation records.

| Jira Ticket | Source IP | Risk | Test Event |
|---|---|---|---|
| SOCIR-108 | 76.223.180.104 | Low | False |
| SOCIR-109 | 45.155.205.233 | High | True |
| SOCIR-110 | 185.220.101.1 | Medium | True |

Historical workflow development executions were excluded from the final retained dataset.

The final baseline contains one non-test investigation and two controlled simulated investigations.

## 9. Normalized JSON Example

The following example represents selected fields from the normalized SOCIR-108 investigation record.

```json
{
    "event_type": "soar_investigation",
    "environment": "SOC_LAB",
    "test_event": false,
    "execution_status": "FINISHED",
    "sender": "info@offers.moneyviewloans.in",
    "src_ip": "76.223.180.104",
    "mail_server": "Amazon SES",
    "spf": "pass",
    "dkim": "pass",
    "dmarc": "pass",
    "initial_severity": "low",
    "abuse_score": 0,
    "total_reports": 0,
    "isp": "Amazon Web Services Inc.",
    "country": "US",
    "domain": "amazon.com",
    "usage_type": "Data Center/Web Hosting/Transit",
    "vt_malicious": 0,
    "vt_suspicious": 0,
    "vt_harmless": 55,
    "vt_undetected": 37,
    "vt_timeout": 0,
    "risk": "Low",
    "priority": "Low",
    "recommended_action": "Perform routine monitoring and document investigation findings.",
    "jira_status": 201,
    "jira_ticket": "SOCIR-108"
}
```

This example is a partial representation of the normalized investigation record. Execution identifiers, timestamps and other fields are omitted for readability.

## 10. Consolidated Normalized Results

| Field | SOCIR-108 | SOCIR-109 | SOCIR-110 |
|---|---|---|---|
| execution_status | FINISHED | FINISHED | FINISHED |
| src_ip | 76.223.180.104 | 45.155.205.233 | 185.220.101.1 |
| spf | pass | fail | pass |
| dkim | pass | fail | fail |
| dmarc | pass | fail | fail |
| abuse_score | 0 | 0 | 100 |
| total_reports | 0 | 0 | 497 |
| vt_malicious | 0 | 16 | 13 |
| vt_suspicious | 0 | 0 | 5 |
| vt_harmless | 55 | 43 | 47 |
| risk | Low | High | Medium |
| priority | Low | High | Medium |
| jira_status | 201 | 201 | 201 |
| test_event | False | True | True |

## 11. Normalized Data Types

The normalized investigation records contain different JSON data types.

| Data Type | Example Fields |
|---|---|
| String | sender, src_ip, risk, jira_ticket |
| Integer | abuse_score, total_reports, vt_malicious, jira_status |
| Boolean | test_event |

Consistent field names and appropriate data types support reliable searching, aggregation and dashboard visualization.

## 12. JSON Output Generation

Output File: soar_investigations.json

The updated Python retrieval script successfully generated the normalized investigation dataset.

| Validation Parameter | Result |
|---|---|
| Total Normalized Records | 3 |
| Unique Execution IDs | 3 |
| Unique Source IP Addresses | 3 |
| Unique Jira Tickets | 3 |
| Low Risk Records | 1 |
| Medium Risk Records | 1 |
| High Risk Records | 1 |
| Non-test Records | 1 |
| Simulated Records | 2 |
| JSON Output Generation | Successful |

## 13. Splunk Ingestion Integration

The normalized JSON output serves as the input for the following Python script:

splunk_investigation_ingestion.py

The ingestion process submits investigation records to Splunk HTTP Event Collector.

| Parameter | Configuration |
|---|---|
| Input File | soar_investigations.json |
| Target Index | soc_investigations |
| Event Source | shuffle_soar |
| Event Type | soar_investigation |
| Ingestion Interface | Splunk HEC |
| Communication Protocol | HTTPS |

All three retained investigation records were successfully ingested into Splunk Enterprise.

## 14. Splunk Data Integrity Verification

The following SPL query can be used to verify the retained normalized investigation baseline:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| stats count AS total_records
        dc(execution_id) AS unique_executions
        dc(src_ip) AS unique_source_ips
        dc(jira_ticket) AS unique_jira_tickets
| eval duplicate_records=total_records-unique_executions
```

Expected Results:

| Field | Expected Value |
|---|---|
| total_records | 3 |
| unique_executions | 3 |
| unique_source_ips | 3 |
| unique_jira_tickets | 3 |
| duplicate_records | 0 |

## 15. Normalized Field Verification

The following SPL query can be used to review normalized email security, threat intelligence and incident information:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket execution_id src_ip
        sender subject mail_server
        spf dkim dmarc initial_severity
        abuse_score total_reports
        vt_malicious vt_suspicious vt_harmless
        risk priority recommended_action
        jira_status execution_status test_event
| sort jira_ticket
```

## 16. Dashboard Integration

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

The normalized investigation fields support the following dashboard panels:

- Total Investigations
- Jira Tickets Created
- Duplicate Events
- High Risk Investigations
- Medium Risk Investigations
- Low Risk Investigations
- Risk Distribution
- Investigation Type
- VirusTotal Analysis
- AbuseIPDB Analysis
- SOAR_Email_Header_Analysis
- Email Authentication Analysis
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions
- Jira Incident Tracking

## 17. Normalization Validation Results

| Validation Parameter | Result |
|---|---|
| Workflow Execution Retrieval | PASSED |
| Workflow Action Result Extraction | PASSED |
| Historical Response Structure Handling | Implemented |
| Final Baseline Selection | PASSED |
| Email Authentication Data Validation | PASSED |
| Threat Intelligence Data Validation | PASSED |
| Risk and Priority Validation | PASSED |
| Recommended Action Validation | PASSED |
| Jira Creation Status Validation | PASSED |
| JSON Output Generation | PASSED |
| Final Splunk Ingestion | 3/3 SUCCESS |
| Duplicate Stored Investigation Events | 0 |

## 18. Security Considerations

- API keys and authentication tokens must not be included in normalized investigation output.
- Sensitive email information must be reviewed before public sharing.
- Investigation records must preserve the distinction between simulated and non-test events.
- JSON output files must be protected against unauthorized modification.
- Python scripts must be sanitized before GitHub publication.
- Private credentials and certificate keys must not be published.
- Historical investigation data must not be represented as current threat intelligence findings.

## 19. Normalization Limitations

- The final dataset consists of three selected investigation records.
- Historical workflow development records were excluded from the final baseline.
- Python retrieval and normalization were executed manually.
- Continuous scheduled data processing was not implemented.
- Historical response structure handling was implemented for the encountered risk response issue.
- Comprehensive malformed response testing was not performed.
- Exact source field paths and all fallback values require final Python source-code verification.
- Production-scale data processing performance was not evaluated.
- Live Jira incident lifecycle synchronization was not implemented.

## 20. Conclusion

The Python data normalization process successfully converted retrieved Shuffle SOAR execution results into structured JSON investigation records.

The final normalized dataset contains email security information, threat intelligence enrichment results, risk classifications, recommended response actions and Jira incident creation information.

All three retained investigation records were successfully ingested into Splunk Enterprise and passed the baseline investigation validation checks.

Data Normalization Validation Status: PASSED

Environment: SOC_LAB