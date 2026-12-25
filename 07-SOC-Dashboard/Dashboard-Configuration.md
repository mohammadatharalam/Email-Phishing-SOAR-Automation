# Dashboard Configuration

## 1. Purpose and scope

**Dashboard:** SOC - Email Phishing Investigation Dashboard

**Configured description:** Automated email security monitoring, phishing investigation, IOC analysis and incident response using Splunk and Shuffle SOAR.

This document records the existing Splunk Dashboard Studio configuration, based on the exported JSON and read-only PowerShell inspections. No dashboard changes were made.

## 2. Layout

| Tab | Layout ID | Type | Width | Configured height | Content extent | Panels |

|---|---|---|---:|---:|---:|---:|

| SOC Overview | layout_1 | grid | 1440 | 960 | 1373 | 7 |

| SOAR & Incident Response | layout_Jw0CgqCn | grid | 1440 | Not specified | 2994 | 16 |

Dimensions are JSON layout units; rendered dimensions may vary. The overview content extends beyond its configured height; no layout adjustment was performed.

## 3. Search and input configuration

- 23 visualizations and 23 data sources, all `ds.search`.

- Global input `input_global_trp`, title Global Time Range, type `input.timerange`, token `global_time`.

- Default value `-24h@h,now`: 24 hours ago rounded down to the hour through now.

- Defaults for `ds.search` and `ds.spl2` bind earliest and latest to `$global_time.earliest$` and `$global_time.latest$`. No explicit individual query-parameter overrides were shown.

- Global visualization `showProgressBar: true`.

- All Time was used for historical baseline validation; the saved default is not All Time.

## 4. Refresh configuration

19 of 23 sources have `refresh: 300` and `refreshType: interval`: all 16 SOAR sources and Total_Emails, Unique_Source_IPs, Email_Severity_Distribution. The four sources without explicit refresh are Top_Source_IPs, Email_Authentication_Analysis1, Email_Activity_Over_Time and Recent_Email_Investigations. Refresh reruns searches, not Python ingestion or Shuffle workflows.

## 5. Visualization inventory

| ID | Title | Type | Radius | Background |

|---|---|---|---|---|

| `viz_0pUfBM38` | Duplicate Events | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_5bqiR3c3` | IOC & Threat Intelligence | `splunk.table` | 12 | `#1E293B` |

| `viz_97ViaiMW` | Email Authentication Analysis | `splunk.column` | 10 | `#1E293B` |

| `viz_9AuZzvw3` | High Risk Investigations | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_9bhtQaVO` | Investigation Type | `splunk.pie` | 12 | `#1E293B` |

| `viz_9uGGOuMY` | VirusTotal Analysis | `splunk.column` | 12 | `#1E293B` |

| `viz_BgNmlUKz` | Email Severity Distribution | `splunk.pie` | 10 | `#1E293B` |

| `viz_HlXbDBiz` | Total Emails | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_Hr0cQwlf` | Unique Source IPs | `splunk.singlevalue` | 10 | `#1E293B` |

| `viz_JzGcEBVh` | Jira Tickets Created | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_OP3dQq49` | Medium Risk Investigations | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_Qkd24Cju` | Low Risk Investigations | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_S5JySXSR` | Recent Email Investigations | `splunk.table` | Not specified | `#1E293B` |

| `viz_Vh8XQx4n` | Email Authentication Analysis | `splunk.table` | 12 | `#1E293B` |

| `viz_WvmPzjQI` | Email Activity Over Time | `splunk.line` | 10 | `#1E293B` |

| `viz_ZetaUOVa` | AbuseIPDB Analysis | `splunk.column` | 12 | `#1E293B` |

| `viz_bXo2Cq9W` | Top 10 Source IPs | `splunk.column` | 10 | `#1E293B` |

| `viz_dj6P6j45` | Email Header Analysis | `splunk.table` | 12 | `#1E293B` |

| `viz_gddnwlhm` | Total Investigations | `splunk.singlevalue` | 12 | `#1E293B` |

| `viz_ljcoqwmV` | Investigation Execution Details | `splunk.table` | 12 | `#1E293B` |

| `viz_mllGMK8w` | Risk Distribution | `splunk.pie` | 12 | `#1E293B` |

| `viz_rA90pDYo` | Jira Incident Tracking | `splunk.table` | 12 | `#1E293B` |

| `viz_rsDXBuWA` | Risk Assessment & Recommended Actions | `splunk.table` | 12 | `#1E293B` |



Counts: 8 single values, 7 tables, 4 column charts, 3 pie charts, 1 line chart.

## 6. KPI and chart options

### Duplicate Events

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#22C55E",
  "majorFontSize": 64
}

```

### Email Authentication Analysis

```json

{
  "backgroundColor": "#1E293B",
  "seriesColorsByField": {
    "PASS": "#22c55e",
    "UNKNOWN": "#94a3b8"
  }
}

```

### High Risk Investigations

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#EF4444",
  "majorFontSize": 64
}

```

### Investigation Type

```json

{
  "backgroundColor": "#1E293B",
  "labelDisplay": "valuesAndPercentage",
  "legendDisplay": "bottom",
  "percentagePrecision": 2
}

```

### VirusTotal Analysis

```json

{
  "backgroundColor": "#1E293B",
  "dataValuesDisplay": "minmax",
  "legendDisplay": "bottom",
  "overlayFields": [],
  "seriesColors": [
    "#EF4444",
    "#F59E0B",
    "#22C55E",
    "#DD9900",
    "#FF677B",
    "#CB2196",
    "#813193",
    "#0051B5",
    "#008C80",
    "#99B100",
    "#FFA476",
    "#FF6ACE",
    "#AE8CFF",
    "#00689D",
    "#00490A",
    "#465D00",
    "#9D6300",
    "#F6540B",
    "#FF969E",
    "#E47BFE"
  ],
  "seriesColorsByField": {},
  "seriesSpacing": 3,
  "xAxisLabelVisibility": "show",
  "xAxisTitleText": "Source IP",
  "yAxisLabelVisibility": "show",
  "yAxisMin": 0,
  "yAxisTitleText": "Engine Count"
}

```

### Email Severity Distribution

```json

{
  "backgroundColor": "#1E293B"
}

```

### Total Emails

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#38BDF8",
  "majorFontSize": 64
}

```

### Unique Source IPs

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#A78BFA",
  "majorFontSize": 64
}

```

### Jira Tickets Created

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#A78BFA",
  "majorFontSize": 64
}

```

### Medium Risk Investigations

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#F59E0B",
  "majorFontSize": 64
}

```

### Low Risk Investigations

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#22C55E",
  "majorFontSize": 64
}

```

### Email Activity Over Time

```json

{
  "backgroundColor": "#1E293B",
  "lineWidth": 3,
  "seriesColorsByField": {
    "email_count": "#06b6d4"
  }
}

```

### AbuseIPDB Analysis

```json

{
  "backgroundColor": "#1E293B",
  "dataValuesDisplay": "minmax",
  "legendDisplay": "bottom",
  "seriesColors": [
    "#EF4444",
    "#38BDF8",
    "#00CDAF",
    "#DD9900",
    "#FF677B",
    "#CB2196",
    "#813193",
    "#0051B5",
    "#008C80",
    "#99B100",
    "#FFA476",
    "#FF6ACE",
    "#AE8CFF",
    "#00689D",
    "#00490A",
    "#465D00",
    "#9D6300",
    "#F6540B",
    "#FF969E",
    "#E47BFE"
  ],
  "seriesSpacing": 3,
  "xAxisTitleText": "Source IP",
  "yAxisMin": 0,
  "yAxisTitleText": "Score / Report Count"
}

```

### Top 10 Source IPs

```json

{
  "backgroundColor": "#1E293B"
}

```

### Total Investigations

```json

{
  "backgroundColor": "#1E293B",
  "majorColor": "#38BDF8",
  "majorFontSize": 64
}

```

### Risk Distribution

```json

{
  "backgroundColor": "#1E293B",
  "labelDisplay": "valuesAndPercentage",
  "legendDisplay": "bottom",
  "percentagePrecision": 2,
  "seriesColors": [
    "#EF4444",
    "#F59E0B",
    "#22C55E",
    "#DD9900",
    "#FF677B",
    "#CB2196",
    "#813193",
    "#0051B5",
    "#008C80",
    "#99B100",
    "#FFA476",
    "#FF6ACE",
    "#AE8CFF",
    "#00689D",
    "#00490A",
    "#465D00",
    "#9D6300",
    "#F6540B",
    "#FF969E",
    "#E47BFE",
    "#7B56DB"
  ]
}

```

## 7. Table configuration and conditional formatting

The following tables preserve the actual configured match and range rules. Range endpoints are reproduced as configured, without assuming boundary inclusivity. Colors are display rules, not detection or classification logic.

### IOC & Threat Intelligence

**Abuse Score**

```json

[
  {
    "to": 0,
    "value": "#D41F1F"
  },
  {
    "from": 0,
    "to": 1,
    "value": "#22c55e"
  },
  {
    "from": 1,
    "to": 50,
    "value": "#f59e0b"
  },
  {
    "from": 50,
    "value": "#ef4444"
  }
]

```

**Total Reports**

```json

[
  {
    "to": 0,
    "value": "#D41F1F"
  },
  {
    "from": 0,
    "value": "#38bdf8"
  }
]

```

**VT Harmless**

```json

[
  {
    "to": 20,
    "value": "#D41F1F"
  },
  {
    "from": 20,
    "value": "#ffffff"
  }
]

```

**VT Malicious**

```json

[
  {
    "to": 0,
    "value": "#D41F1F"
  },
  {
    "from": 0,
    "to": 1,
    "value": "#22c55e"
  },
  {
    "from": 1,
    "value": "#ef4444"
  }
]

```

**VT Suspicious**

```json

[
  {
    "to": 0,
    "value": "#D41F1F"
  },
  {
    "from": 0,
    "to": 1,
    "value": "#22c55e"
  },
  {
    "from": 1,
    "value": "#f59e0b"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Recent Email Investigations

Configured count: 20.

**Initial Severity**

```json

[
  {
    "match": "HIGH",
    "value": "#ef4444"
  },
  {
    "match": "MEDIUM",
    "value": "#f59e0b"
  },
  {
    "match": "LOW",
    "value": "#22c55e"
  },
  {
    "match": "UNKNOWN",
    "value": "#94a3b8"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Email Authentication Analysis

**DKIM**

```json

[
  {
    "match": "PASS",
    "value": "#22c55e"
  },
  {
    "match": "FAIL",
    "value": "#ef4444"
  },
  {
    "match": "UNKNOWN",
    "value": "#94a3b8"
  }
]

```

**DMARC**

```json

[
  {
    "match": "PASS",
    "value": "#22c55e"
  },
  {
    "match": "FAIL",
    "value": "#ef4444"
  },
  {
    "match": "UNKNOWN",
    "value": "#94a3b8"
  }
]

```

**Risk Classification**

```json

[
  {
    "match": "High",
    "value": "#ef4444"
  },
  {
    "match": "Medium",
    "value": "#f59e0b"
  },
  {
    "match": "Low",
    "value": "#22c55e"
  }
]

```

**SPF**

```json

[
  {
    "match": "PASS",
    "value": "#22c55e"
  },
  {
    "match": "FAIL",
    "value": "#ef4444"
  },
  {
    "match": "UNKNOWN",
    "value": "#94a3b8"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Email Header Analysis

No explicit conditional column formatting in the inspected context.

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Investigation Execution Details

**Environment**

```json

[
  {
    "match": "SOC_LAB",
    "value": "#38bdf8"
  }
]

```

**Execution Status**

```json

[
  {
    "match": "FINISHED",
    "value": "#22c55e"
  },
  {
    "match": "FAILURE",
    "value": "#ef4444"
  },
  {
    "match": "EXECUTING",
    "value": "#f59e0b"
  },
  {
    "match": "ABORTED",
    "value": "#ef4444"
  }
]

```

**Investigation Type**

```json

[
  {
    "match": "Simulated",
    "value": "#a78bfa"
  },
  {
    "match": "Non-test",
    "value": "#38bdf8"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Jira Incident Tracking

**HTTP Status**

```json

[
  {
    "to": 201,
    "value": "#D41F1F"
  },
  {
    "from": 201,
    "value": "#22c55e"
  }
]

```

**Investigation Type**

```json

[
  {
    "match": "Simulated",
    "value": "#a78bfa"
  },
  {
    "match": "Non-test",
    "value": "#38bdf8"
  }
]

```

**Priority**

```json

[
  {
    "match": "High",
    "value": "#ef4444"
  },
  {
    "match": "Medium",
    "value": "#f59e0b"
  },
  {
    "match": "Low",
    "value": "#22c55e"
  }
]

```

**Risk Classification**

```json

[
  {
    "match": "High",
    "value": "#ef4444"
  },
  {
    "match": "Medium",
    "value": "#f59e0b"
  },
  {
    "match": "Low",
    "value": "#22c55e"
  }
]

```

**Ticket Creation Status**

```json

[
  {
    "match": "Review Required",
    "value": "#ef4444"
  },
  {
    "match": "Created Successfully",
    "value": "#22c55e"
  },
  {
    "match": "Unknown",
    "value": "#94a3b8"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowBackgroundColors": "> table | seriesByIndex(0) | pick(tableAltRowBackgroundColorsByBackgroundColor)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

### Risk Assessment & Recommended Actions

**Investigation Type**

```json

[
  {
    "match": "Simulated",
    "value": "#a78bfa"
  },
  {
    "match": "Non-test",
    "value": "#38bdf8"
  },
  {
    "match": "Unknown",
    "value": "#94a3b8"
  }
]

```

**Priority**

```json

[
  {
    "match": "Critical",
    "value": "#b91c1c"
  },
  {
    "match": "High",
    "value": "#ef4444"
  },
  {
    "match": "Medium",
    "value": "#f59e0b"
  },
  {
    "match": "Low",
    "value": "#22c55e"
  }
]

```

**Risk Classification**

```json

[
  {
    "match": "Critical",
    "value": "#b91c1c"
  },
  {
    "match": "High",
    "value": "#ef4444"
  },
  {
    "match": "Medium",
    "value": "#f59e0b"
  },
  {
    "match": "Low",
    "value": "#22c55e"
  }
]

```

Table formatting expressions:

```json

{
  "headerBackgroundColor": "> backgroundColor | setColorChannel(tableHeaderBackgroundColorConfig)",
  "headerColor": "> headerBackgroundColor | maxContrast(tableRowColorMaxContrast)",
  "rowColors": "> rowBackgroundColors | maxContrast(tableRowColorMaxContrast)"
}

```

## 8. Backup and proposed restoration procedure

The existing export is `07-SOC-Dashboard/dashboard_current_backup.json`. Preserve it unchanged. JSON syntax was previously validated. For a future restoration, use a separate Dashboard Studio test dashboard, open its source editor, paste the reviewed definition, save and compare both tabs, all 23 panels, searches and time settings. Confirm required indexes and permissions first. Restoration has not been performed or verified. Do not overwrite the working dashboard.

## 9. Validation and limitations

- Read-only inspection confirmed the panel inventory, layout, colors, time settings and refresh configuration. See Dashboard-SPL-Queries.md and the Dashboard-SPL-Validation evidence folder for earlier consolidated runtime checks.

- The Duplicate Events KPI has a fixed green color, regardless of count. Risk KPIs also use fixed colors.

- Pie and threat intelligence chart palettes depend on series order; they are not explicit category mappings.

- HTTP Status formatting uses a range starting at 201 for green, which can include error codes. Verify exact HTTP 201 and ticket creation status rather than color alone.

- Numeric threat intelligence ranges are visual formatting only. Boundary behavior and out-of-range values were not separately tested.

- Critical formatting exists in Risk Assessment & Recommended Actions but no Critical investigation was validated.

- The saved default time window may exclude historical baseline records.

- SOAR searches are restricted to the approved three-ticket baseline. Refresh does not automatically add future tickets.

- SOC Overview authentication and activity panels use raw events; other overview metrics use deduplication or distinct counts. Prior validation found five raw events, two unique email records and three duplicates. Original ingestion root cause remains unverified.

- Jira tracking reflects creation results, not live lifecycle status. Recommended actions are not executed containment.

- Evidence and raw JSON must be reviewed for sensitive information before publication. Repository security review remains pending.

## 10. Configuration verification status

Configuration extraction and inspection: completed. Restoration testing and exhaustive conditional-format boundary testing: not performed. Final local Markdown file verification: pending.
