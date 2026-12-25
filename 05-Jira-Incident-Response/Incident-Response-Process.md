# SOC Incident Response Process

## 1. Overview

This document describes the incident response process supported by the automated email security investigation project.

The implemented workflow integrates Splunk Enterprise, Shuffle SOAR, VirusTotal, AbuseIPDB and Jira Cloud to automate detection-driven investigation, threat intelligence enrichment, risk classification and incident documentation.

The project supports SOC Level 1 investigation and incident triage while retaining analyst oversight for escalation and containment decisions.

## 2. Incident Response Objectives

- Identify email security events through Splunk detection rules.
- Automate investigation initiation through Shuffle SOAR.
- Extract source IP indicators and email security information.
- Enrich indicators using multiple threat intelligence sources.
- Generate risk classifications and incident priorities.
- Automatically create structured Jira incident tickets.
- Provide recommended response actions.
- Centralize investigation visibility through Splunk dashboards.

## 3. Incident Response Tools

| Tool | Incident Response Function |
|---|---|
| Splunk Enterprise | Security detection and investigation monitoring |
| Shuffle SOAR | Investigation orchestration and automation |
| VirusTotal | Source IP reputation analysis |
| AbuseIPDB | IP abuse reputation and infrastructure analysis |
| Jira Cloud | Incident creation and investigation documentation |
| Python | Investigation data retrieval and normalization |
| Splunk HEC | Centralized investigation data ingestion |
| Splunk Dashboard Studio | Investigation and incident visualization |

## 4. Incident Response Lifecycle

| Phase | Activity | Implementation Status |
|---|---|---|
| Preparation | Configure security tools and integrations | Implemented |
| Detection | Identify email security events | Implemented |
| Analysis | IOC extraction and threat intelligence enrichment | Implemented |
| Prioritization | Risk classification and incident priority generation | Implemented |
| Documentation | Automated Jira incident creation | Implemented |
| Escalation | Generate escalation recommendations | Implemented as recommendations |
| Containment | Block confirmed malicious indicators or quarantine emails | Not implemented |
| Eradication | Remove confirmed threats | Not implemented |
| Recovery | Restore affected systems or services | Not implemented |
| Closure | Final analyst review and incident resolution | Not validated |
| Lessons Learned | Review workflow findings and limitations | Documented |

## 5. Detection and Investigation Initiation

Splunk Enterprise monitors email security events using the configured detection search.

Alert Name: SOC - Email Security Detection

The scheduled detection search evaluates recorded email authentication information and assigns preliminary severity.

When the configured alert conditions are satisfied, Splunk sends investigation data to Shuffle SOAR through an HTTPS webhook.

Controlled manual workflow executions were also performed to validate Medium and High risk investigation scenarios.

## 6. Automated Investigation Process

The Shuffle SOAR workflow processes investigation information through the following actions:

1. IOC_Extraction
2. AbuseIPDB_Enrichment
3. VirusTotal_Enrichment
4. Risk_Classification
5. Jira_Incident_Creation

The investigation process collects email security information, source IP reputation, infrastructure details and recommended response actions.

## 7. Incident Risk and Priority Classification

| Risk Level | Jira Priority | Recommended Response Approach |
|---|---|---|
| Low | Low | Routine monitoring and documentation |
| Medium | Medium | Further investigation and IOC validation |
| High | High | Immediate investigation and SOC L2 escalation |

The generated risk classification represents the configured workflow output.

Threat intelligence scores, email authentication results and final risk classifications must be interpreted in the context of the investigation.

## 8. Risk-Based Response Recommendations

### 8.1 Low Risk Response

Recommended Action:

Perform routine monitoring and document investigation findings.

Recommended Analyst Activities:

- Review email authentication results.
- Review available threat intelligence findings.
- Document investigation observations.
- Continue monitoring related security events.
- Reassess the investigation if additional suspicious evidence appears.

### 8.2 Medium Risk Response

Recommended Action:

Investigate related logs, validate IOC and monitor suspicious activity.

Recommended Analyst Activities:

- Review source IP reputation across multiple intelligence sources.
- Investigate related security events.
- Validate the original email security context.
- Identify potentially related suspicious activity.
- Update the incident with additional investigation findings.
- Escalate if further evidence indicates increased risk.

### 8.3 High Risk Response

Recommended Action:

Immediate investigation required. Escalate to SOC L2, validate IOC and consider blocking the IP if confirmed malicious.

Recommended Analyst Activities:

- Prioritize the investigation.
- Validate email authentication failures and IOC reputation.
- Investigate related security events and potential impact.
- Preserve relevant investigation evidence.
- Escalate to SOC Level 2 when appropriate.
- Consider containment only after validation and authorization.

These analyst activities represent recommended response procedures rather than completed operational actions.

## 9. Automated Jira Incident Creation

The Jira_Incident_Creation action automatically creates incident tickets containing structured investigation information.

Jira Project Key: SOCIR

Issue Type: Bug

The incident description contains:

- AUTOMATED SOC INVESTIGATION REPORT
- EMAIL HEADER ANALYSIS
- IOC AND THREAT INTELLIGENCE ANALYSIS
- RISK ASSESSMENT AND INCIDENT RESPONSE

Successful incident creation returns HTTP status code 201.

The existing Jira report format and incident creation configuration are retained without modification.

## 10. Retained Incident Response Scenarios

| Jira Ticket | Risk | Priority | Investigation Type | Recommended Response |
|---|---|---|---|---|
| SOCIR-108 | Low | Low | Non-test | Routine monitoring |
| SOCIR-109 | High | High | Simulated | Immediate investigation and escalation |
| SOCIR-110 | Medium | Medium | Simulated | IOC validation and related log investigation |

All three retained investigations successfully generated risk-based response recommendations and Jira incident tickets.

## 11. SOC Level 1 Analyst Responsibilities

The implemented project supports the following SOC Level 1 responsibilities:

- Security alert monitoring.
- Initial alert triage.
- Email authentication result analysis.
- Source IP investigation.
- Threat intelligence enrichment review.
- Risk and priority assessment.
- Incident documentation.
- Evidence preservation.
- Escalation recommendation.
- Investigation dashboard monitoring.

Final containment and incident resolution decisions require appropriate authorization and additional investigation.

## 12. Recommended Escalation Criteria

An investigation may require escalation when:

- Multiple threat intelligence sources indicate suspicious activity.
- Additional evidence suggests unauthorized or malicious activity.
- Email authentication failures are associated with other suspicious indicators.
- Related security events indicate potential compromise.
- The investigation exceeds SOC Level 1 responsibilities.
- Containment or remediation requires additional authorization.

These criteria represent recommended SOC practices and are not documented as the exact implemented Shuffle risk classification algorithm.

## 13. Centralized Investigation Monitoring

Completed Shuffle execution records are retrieved through the Shuffle API using Python.

The investigation data is normalized and submitted to Splunk HEC.

Target Index: soc_investigations

Dashboard Name: SOC - Email Phishing Investigation Dashboard

Dashboard Tab: SOAR & Incident Response

Relevant Panels:

- Total Investigations
- Jira Tickets Created
- High Risk Investigations
- Medium Risk Investigations
- Low Risk Investigations
- Risk Distribution
- Investigation Type
- IOC & Threat Intelligence
- Risk Assessment & Recommended Actions
- Jira Incident Tracking

The dashboard provides centralized visibility into investigation results and incident creation outcomes.

## 14. Incident Response Monitoring Search

The following SPL query can be used to review generated incident response recommendations:

```spl
index=soc_investigations source="shuffle_soar"
event_type="soar_investigation"
| table jira_ticket src_ip risk priority
        recommended_action jira_status
        execution_status test_event
| sort jira_ticket
```

## 15. Recommended Incident Closure Process

Before closing an operational security incident, an analyst should:

1. Review the complete investigation findings.
2. Validate the final incident classification.
3. Confirm whether escalation or containment is required.
4. Document actions performed and supporting evidence.
5. Verify that any required remediation has been completed.
6. Record the final incident disposition.
7. Obtain closure approval where required.
8. Update the incident management record.

This closure process is documented as a recommended operational procedure. Actual Jira incident closure was not validated in this project.

## 16. Incident Response Validation Results

| Validation Parameter | Result |
|---|---|
| Total Retained Investigations | 3 |
| Completed Shuffle Executions | 3 |
| Jira Tickets Created | 3 |
| High Risk Investigations | 1 |
| Medium Risk Investigations | 1 |
| Low Risk Investigations | 1 |
| Risk Classification Validation | PASSED |
| Incident Priority Validation | PASSED |
| Recommended Action Validation | PASSED |
| Jira Creation Status Validation | PASSED |
| Duplicate Splunk Investigation Events | 0 |
| Baseline Validation Checks | 8/8 PASSED |

## 17. Security Considerations

- API keys and authentication tokens must remain confidential.
- Sensitive investigation evidence must be protected.
- Simulated investigation records must remain distinguishable from non-test records.
- Threat intelligence findings must be validated before containment.
- IP blocking requires appropriate authorization.
- Shared infrastructure should not be blocked solely based on reputation scores.
- Incident documentation must distinguish recommendations from completed actions.
- Public project evidence must be reviewed and sanitized before publication.

## 18. Project Limitations

- The project operates within a controlled SOC lab environment.
- The retained dataset consists of three selected investigations.
- Medium and High risk investigations were generated through manual workflow testing.
- Threat intelligence results represent historical investigation-time snapshots.
- Exact risk classification decision thresholds require separate configuration verification.
- Automated IP blocking and email quarantine were not implemented.
- Eradication and recovery activities were not performed.
- Actual SOC Level 2 escalation was not performed.
- Automated Jira assignment and incident closure were not validated.
- Live Jira incident lifecycle synchronization was not implemented.
- Successful Jira ticket creation does not indicate incident resolution.
- Baseline validation does not establish production-level detection accuracy.

## 19. Conclusion

The implemented incident response workflow successfully demonstrates automated email security investigation, multi-source threat intelligence enrichment, risk-based prioritization, response recommendation generation and Jira incident creation.

Integration with Python and Splunk Enterprise provides centralized investigation visibility and supports SOC Level 1 monitoring, investigation, triage and incident documentation.

All three retained investigations successfully passed the baseline validation checks.

Implemented Workflow Validation Status: PASSED

Environment: SOC_LAB