# Dashboard Export and Restoration

**Project:** SOAR EDE – Automated Email Phishing Detection, Investigation & Incident Response  
**Dashboard:** SOC - Email Phishing Investigation Dashboard  
**Platform:** Splunk Enterprise Dashboard Studio  
**Environment:** SOC_LAB  
**Validation date:** 21 December 2026

## 1. Purpose and Scope

This document records the dashboard configuration backup, final PDF export, integrity baselines, supporting validation evidence, and proposed dashboard recovery procedure. It supports maintenance and reproducibility of the existing SOC lab dashboard without modifying the working deployment.

The JSON backup preserves the dashboard definition. The PDF preserves a rendered view of the dashboard at the time of export. Neither is a backup of the underlying Splunk indexed events, Shuffle workflow, Jira records, credentials, or Python ingestion state.

## 2. Export Inventory

Paths below are relative to the project root.

| Artifact | Location | Size (bytes) | Purpose |
|---|---|---:|---|
| Dashboard JSON | `07-SOC-Dashboard/dashboard_current_backup.json` | 72378 | Configuration backup |
| Final dashboard PDF | `07-SOC-Dashboard/exports/Final-SOC-Dashboard.pdf` | 1015784 | Local visual evidence |
| Dashboard validation screenshots | `08-Evidence-Screenshots/Dashboard-SPL-Validation/` | See Section 6 | Supporting validation evidence |

The latest PDF was selected as the final local export. The older PDF versions and post-migration evidence were not selected for replacement or deletion. The final PDF and raw evidence are not approved for public distribution.

## 3. JSON Backup Configuration and Integrity

The JSON backup contains the dashboard layout, visualization definitions, search data sources, global time input, and formatting options.

| Check | Observed result | Status |
|---|---|---|
| JSON syntax | Valid | PASS |
| Visualization definitions | 23 | PASS |
| Data sources | 23 | PASS |
| Layout items | 23 | PASS |
| Unique layout items | 23 | PASS |
| Missing visualization references | 0 | PASS |
| Missing primary data source references reported by the check | 0 | PASS |

The checks were performed using Python JSON parsing and PowerShell reference inspection. They establish the reported structural properties, not complete schema compatibility or successful restoration.

**SHA256 baseline:**

```text
EDF5B885810BAE6CC8355453B9D205046CF3862334BA6948D44282ED2F1A9581
```

The hash identifies the file contents at the time of verification. It does not establish authenticity or prove that the file has never changed before that verification.

## 4. Final PDF Export and Visual Validation

The file previously named `SOC - Email Phishing Investigation Dashboard 4.pdf` was moved from the project root into the exports directory and renamed `Final-SOC-Dashboard.pdf`. The operator confirmed the move and rename. Its observed size remained 1,015,784 bytes.

| Check | Observed result | Status |
|---|---|---|
| Final file exists | True | PASS |
| File size matches earlier inventory | 1015784 bytes | PASS |
| PDF opens without error | Operator confirmed | PASS |
| Page count | 2 | PASS |
| Page 1: SOC Overview | 7 panels | PASS |
| Page 2: SOAR & Incident Response | 16 panels | PASS |
| Chart, table and KPI visibility | Operator confirmed | PASS |
| Original-to-final SHA256 comparison | Original path unavailable after move | Not verified |

**Current PDF SHA256 baseline:**

```text
C59CE81386E5DD7BBE72A6BA8B093C2C1DDCA8A8E462B5B7BD7AEB65B28213D7
```

The current hash is retained for future comparisons. No pre-move hash was available for an independent comparison. Creating a new copy of the current PDF at the former path would not establish pre-move integrity and was not required.

## 5. Future Integrity Verification

Run the following read-only commands in Windows PowerShell from the project root to compare the current files against the recorded baselines.

```powershell
$expected = @{
    '.\07-SOC-Dashboard\dashboard_current_backup.json' = 'EDF5B885810BAE6CC8355453B9D205046CF3862334BA6948D44282ED2F1A9581'
    '.\07-SOC-Dashboard\exports\Final-SOC-Dashboard.pdf' = 'C59CE81386E5DD7BBE72A6BA8B093C2C1DDCA8A8E462B5B7BD7AEB65B28213D7'
}
foreach ($path in $expected.Keys) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        Write-Host "MISSING: $path"
        continue
    }
    $actual = (Get-FileHash -LiteralPath $path -Algorithm SHA256 -ErrorAction Stop).Hash
    if ($actual -eq $expected[$path]) {
        Write-Host "PASS: $path" -ForegroundColor Green
    } else {
        Write-Host "HASH MISMATCH: $path" -ForegroundColor Red
    }
}
```

A mismatch requires investigation. An intentional new export may legitimately have a different hash; preserve the previous version and record a new baseline rather than silently replacing the old hash.

## 6. Dashboard Evidence Inventory

All eleven expected PNG files were confirmed present and non-empty using PowerShell. Their contents and public-release suitability were not independently revalidated by that file inventory check.

| Evidence filename | Size (bytes) | Availability |
|---|---:|---|
| 01-Raw-vs-Unique-Email-Count.png | 174525 | PASS |
| 02-Authentication-Comparison.png | 296283 | PASS |
| 03-Duplicate-Group-Verification.png | 260963 | PASS |
| 04-SOAR-Investigation-KPI-Validation.png | 270180 | PASS |
| 05-Risk-and-Investigation-Type-Validation.png | 287159 | PASS |
| 06-Threat-Intelligence-Validation.png | 213772 | PASS |
| 07-Email-Header-and-Authentication-Validation.png | 303566 | PASS |
| 08-IOC-and-Network-Metadata-Validation.png | 267830 | PASS |
| 09-Risk-Assessment-and-Recommended-Actions.png | 284066 | PASS |
| 10-Jira-Incident-Tracking-Validation.png | 318647 | PASS |
| 11-Investigation-Execution-Details-Validation.png | 291770 | PASS |

**Availability result:** 11 expected, 11 verified, 0 failed.

## 7. Restoration Prerequisites

A proposed recovery requires a compatible Splunk Enterprise installation with Dashboard Studio, appropriate dashboard creation and search permissions, and access to the original or equivalent indexed data.

| Dataset | Required search scope |
|---|---|
| Email security | `index=email_security sourcetype=email_headers` |
| SOAR investigations | `index=soc_investigations source="shuffle_soar" event_type="soar_investigation"` |

The email searches depend on sender, subject, source IP, timestamp and authentication fields. The SOAR searches depend on normalized investigation fields, execution identifiers, risk and priority, threat intelligence metrics, test-event flags and Jira creation metadata. The current SOAR panels are explicitly scoped to SOCIR-108, SOCIR-109 and SOCIR-110.

The dashboard definition does not recreate these events or their field extractions. The operator must separately maintain the necessary data, permissions and search configuration. The existing Python state and approved investigation baseline must not be reset merely to restore a dashboard.

## 8. Proposed Dashboard Restoration Procedure

**Status: documented only; not executed in this project.**

1. Verify the JSON backup syntax and SHA256 hash using the recorded baseline.
2. Sign in to the intended Splunk Enterprise environment with appropriate permissions.
3. Open the Dashboards area and create a separate Dashboard Studio dashboard with a distinct recovery-test name. Do not overwrite the working dashboard.
4. Open the dashboard source editor and replace the new dashboard's source definition with the contents of the verified JSON backup. Use the source editor supported by the installed version; exact UI labels may vary.
5. Check for parsing or compatibility errors before saving. If the source is rejected, preserve the original backup and investigate version-specific requirements.
6. Save the separate test dashboard with private or otherwise appropriately restricted permissions.
7. Verify the two tabs, 23 panels, search references, global time input and visualization formatting.
8. Select All Time for comparison with the historical lab baseline. The saved default time range is `-24h@h,now`, so the default view may not include older evidence.
9. Compare search results with Section 9 and the existing Dashboard-Validation.md. Investigate missing data or field differences without reingesting existing records.
10. Record the restoration outcome and any compatibility issues. Only consider replacing the working dashboard after successful testing and explicit approval.

Restoration of a dashboard definition does not require triggering Shuffle, creating Jira tickets, resetting ingestion state, or submitting new HEC events. This procedure has not been practically tested, and successful restoration is not claimed.

## 9. Post-Restoration Acceptance Criteria

These values are the previously verified historical lab baseline, not results from a restoration test.

| Metric | Expected historical value |
|---|---:|
| SOC Overview panels | 7 |
| SOAR & Incident Response panels | 16 |
| Raw email events | 5 |
| Unique email records | 2 |
| Duplicate email events | 3 |
| Unique SOAR investigations | 3 |
| Duplicate SOAR investigation events | 0 |
| High / Medium / Low investigations | 1 each |
| Simulated investigations | 2 |
| Non-test investigations | 1 |
| Jira ticket creation HTTP 201 records | 3 |
| FINISHED workflow executions | 3 |

The SOC Overview authentication and activity panels use raw events, while several other overview panels use deduplicated records. This distinction explains the observed count difference. The root cause of original email duplication has not been investigated.

The SOAR baseline is limited to the three approved tickets. The dashboard does not provide live Jira lifecycle synchronization. Configured search refresh intervals do not schedule Python retrieval or ingestion. Successful historical ticket creation does not establish incident closure or containment.

## 10. Security, Limitations and Final Status

Keep original exports and raw screenshots restricted to the local project or other approved private storage. Before public release, inspect separate copies for email addresses, source IPs, execution identifiers, account details, internal paths, secrets, webhook URLs and other sensitive content. Review the JSON source as well as rendered images. Do not publish raw evidence or rely solely on file extensions or ignore rules to protect secrets.

Preserve the recorded hashes for the original local artifacts. Any sanitized public derivative must have its own filename and integrity baseline. Local copies on the same storage device do not constitute independent disaster-recovery backups.

| Activity | Final status |
|---|---|
| Existing export inventory | Completed |
| JSON syntax and reported reference checks | PASS |
| JSON SHA256 baseline | Recorded |
| Final PDF organization and visual verification | Completed |
| Final PDF SHA256 baseline | Recorded |
| Independent pre-move PDF hash comparison | Not verified |
| Evidence availability verification | PASS (11/11) |
| Actual dashboard restoration | Not performed |
| Public-release sanitization and repository review | Pending |

The existing dashboard export and evidence have been organized and their reported checks documented. The proposed restoration process remains untested. No new runtime test, workflow execution, ticket creation, ingestion, or modification of the working dashboard was performed for this document.
