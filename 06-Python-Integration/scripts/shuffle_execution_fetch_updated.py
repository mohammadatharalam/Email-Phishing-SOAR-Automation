import os
import subprocess
import requests
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent

private_dir = os.environ.get("SOAR_PRIVATE_DIR")

if not private_dir:
    raise RuntimeError(
        "SOAR_PRIVATE_DIR environment variable is not configured."
    )

PRIVATE_DIR = Path(private_dir)

if not PRIVATE_DIR.is_dir():
    raise FileNotFoundError(
        "Configured private directory does not exist."
    )

DATA_DIR = BASE_DIR.parent / "sample-data"

KEY_PATH = PRIVATE_DIR / "credentials" / "shuffle_api.xml"
WORKFLOW_ID = 'aa38423e-7269-4f69-83d4-b85a6c346a8e'
ALLOWED_JIRA_TICKETS = {
    'SOCIR-108': ('76.223.180.104', 'Low', False),
    'SOCIR-109': ('45.155.205.233', 'High', True),
    'SOCIR-110': ('185.220.101.1', 'Medium', True),
}

def as_dict(value):
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            return {}
    return value if isinstance(value, dict) else {}

def normalize(executions):
    records = {}
    for execution in executions:
        if execution.get('status') != 'FINISHED':
            continue
        actions = {
            as_dict(result.get('action')).get('label'): as_dict(result.get('result'))
            for result in execution.get('results') or []
            if result.get('status') == 'SUCCESS'
        }
        jira = actions.get('Jira_Incident_Creation', {})
        ticket = as_dict(jira.get('body')).get('key')
        if ticket not in ALLOWED_JIRA_TICKETS or jira.get('status') != 201:
            continue
        expected_ip, expected_risk, test_event = ALLOWED_JIRA_TICKETS[ticket]
        ioc = as_dict(actions.get('IOC_Extraction', {}).get('message'))
        abuse = as_dict(as_dict(actions.get('AbuseIPDB_Enrichment', {}).get('body')).get('data'))
        vt_data = as_dict(as_dict(actions.get('VirusTotal_Enrichment', {}).get('body')).get('data'))
        vt = as_dict(as_dict(vt_data.get('attributes')).get('last_analysis_stats'))
        risk_raw = actions.get('Risk_Classification', {}).get('message')
        risk = as_dict(risk_raw)
        if isinstance(risk_raw, str) and risk_raw in ('Low', 'Medium', 'High', 'Critical'):
            risk = {'risk': risk_raw}
        record = {
            'event_type': 'soar_investigation',
            'environment': 'SOC_LAB',
            'test_event': test_event,
            'execution_id': execution.get('execution_id'),
            'execution_status': execution.get('status'),
            'execution_time': execution.get('started_at'),
            'email_timestamp': ioc.get('timestamp'),
            'sender': ioc.get('sender'),
            'subject': ioc.get('subject'),
            'description': ioc.get('description'),
            'src_ip': ioc.get('ioc_ip'),
            'mail_server': ioc.get('mail_server'),
            'spf': ioc.get('spf'), 'dkim': ioc.get('dkim'), 'dmarc': ioc.get('dmarc'),
            'initial_severity': ioc.get('severity'),
            'domain': abuse.get('domain'),
            'usage_type': abuse.get('usageType'),
            'abuse_score': abuse.get('abuseConfidenceScore'),
            'total_reports': abuse.get('totalReports'),
            'isp': abuse.get('isp'), 'country': abuse.get('countryCode'),
            **{f'vt_{key}': vt.get(key) for key in ('malicious', 'suspicious', 'harmless', 'undetected', 'timeout')},
            'risk': risk.get('risk'),
            'priority': risk.get('priority'),
            'recommended_action': risk.get('recommended_action'),
            'jira_status': jira.get('status'),
            'jira_ticket': ticket,
        }
        if record['src_ip'] != expected_ip or record['risk'] != expected_risk:
            raise ValueError(f'{ticket}: IP or risk differs from approved baseline')
        if ticket in records and records[ticket] != record:
            raise ValueError(f'{ticket}: conflicting execution records')
        records[ticket] = record
    missing = set(ALLOWED_JIRA_TICKETS) - records.keys()
    if missing:
        raise ValueError(f'Selected tickets not found: {sorted(missing)}. Existing JSON not overwritten.')
    return [records[ticket] for ticket in sorted(records)]

def main():
    escaped_path = str(KEY_PATH).replace("'", "''")
    command = f"$secure = Import-Clixml -LiteralPath '{escaped_path}'; [System.Net.NetworkCredential]::new('', $secure).Password"
    api_key = subprocess.check_output(['powershell.exe', '-NoProfile', '-Command', command], text=True).strip()
    response = requests.get(f'https://shuffler.io/api/v1/workflows/{WORKFLOW_ID}/executions', headers={'Authorization': f'Bearer {api_key}', 'Accept': 'application/json'}, params={'top': 10}, timeout=60)
    print('HTTP Status:', response.status_code)
    response.raise_for_status()
    data = response.json()
    executions = data if isinstance(data, list) else as_dict(data).get('executions', [])
    print('Total Executions Fetched:', len(executions))
    records = normalize(executions)
    issues = False
    for record in records:
        print('\nJira Ticket:', record['jira_ticket'], '| Risk:', record['risk'], '| Test Event:', record['test_event'])
        missing = [key for key, value in record.items() if value is None or value == '']
        print('Missing Fields:', ', '.join(missing) if missing else 'None')
        issues = issues or bool(missing)
    if issues:
        print('\nValidation incomplete. Existing JSON not overwritten.')
        return
    output = DATA_DIR / 'soar_investigations.json'
    temp = output.with_suffix('.json.tmp')
    temp.write_text(json.dumps(records, indent=4, ensure_ascii=False), encoding='utf-8')
    temp.replace(output)
    print('\nINVESTIGATION NORMALIZATION COMPLETED')
    print('Total Records:', len(records))
    print('Unique Execution IDs:', len({r['execution_id'] for r in records}))
    print('Unique Source IPs:', len({r['src_ip'] for r in records}))
    print('Unique Jira Tickets:', len({r['jira_ticket'] for r in records}))
    print('JSON File Saved:', output)

if __name__ == '__main__':
    main()
