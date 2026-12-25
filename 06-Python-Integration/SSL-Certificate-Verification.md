# SSL/TLS Certificate Verification and HTTPS Troubleshooting

## 1. Overview

SSL/TLS certificate verification was performed during the Python-based Splunk HTTP Event Collector integration to establish verified HTTPS connectivity between Python and the local Splunk Enterprise instance.

During initial connectivity testing, a certificate identity mismatch was encountered when connecting to Splunk HEC through the local IP address.

The issue was investigated through certificate inspection, SHA-256 fingerprint comparison and Python HTTPS connectivity testing.

## 2. Security Objectives

- Establish verified HTTPS connectivity with Splunk HEC.
- Identify the cause of the certificate verification error.
- Inspect the Splunk server certificate.
- Verify the certificate authority information.
- Compare browser and local server certificate fingerprints.
- Maintain certificate verification during connectivity testing.
- Verify HEC service availability.
- Validate authenticated event submission.

## 3. Environment Configuration

| Parameter | Configuration |
|---|---|
| Operating System | Windows 11 |
| SIEM Platform | Splunk Enterprise |
| Programming Language | Python |
| Communication Protocol | HTTPS |
| HEC Host | 127.0.0.1 |
| HEC Port | 8088 |
| HTTP Libraries | requests and urllib3 |
| Fingerprint Algorithm | SHA-256 |
| Certificate Verification | CERT_REQUIRED |
| Environment | SOC_LAB |

## 4. Certificate Information

| Parameter | Observed Value |
|---|---|
| Certificate Common Name | SplunkServerDefaultCert |
| Certificate Authority | SplunkCommonCA |
| Local Server Certificate File | server.pem |
| Trusted CA Certificate File | cacert.pem |
| Fingerprint Algorithm | SHA-256 |

Local Splunk server certificate path:

```text
C:\Program Files\Splunk\etc\auth\server.pem
```

Trusted CA certificate location:

```text
certificates/cacert.pem
```

The CA certificate was maintained within the local project workspace for HTTPS connectivity testing.

## 5. Initial HTTPS Connectivity Issue

The initial Python HTTPS request attempted to connect to the following Splunk HEC health endpoint:

```text
https://127.0.0.1:8088/services/collector/health
```

The request used the trusted CA certificate for certificate verification.

However, Python reported an SSL certificate verification error associated with an IP address mismatch.

## 6. Root Cause Analysis

The HTTPS request was directed to the local IP address 127.0.0.1.

The presented Splunk certificate was identified as SplunkServerDefaultCert and did not provide a matching certificate identity for the requested IP address.

The trusted CA certificate alone was therefore insufficient to resolve the endpoint identity mismatch.

The observed issue was associated with certificate identity verification rather than HEC service availability.

## 7. Certificate Troubleshooting Process

The following troubleshooting activities were performed:

1. Identify the SSL certificate verification error.
2. Inspect the certificate presented by the local Splunk HTTPS endpoint.
3. Review the certificate common name and certificate authority.
4. Locate the corresponding local Splunk server certificate.
5. Obtain the SHA-256 fingerprint of the browser-presented certificate.
6. Obtain the SHA-256 fingerprint of the local server certificate.
7. Compare both certificate fingerprints.
8. Verify that both fingerprints match.
9. Configure a Python HTTPS connectivity test using the trusted CA and verified certificate fingerprint.
10. Validate the HEC health response.
11. Perform authenticated HEC event submission.
12. Verify the submitted event through Splunk Search.

## 8. SHA-256 Certificate Fingerprint Verification

The SHA-256 fingerprint of the certificate presented by the browser was compared with the fingerprint of the local Splunk server certificate.

| Verification Parameter | Result |
|---|---|
| Browser Certificate Fingerprint | Retrieved |
| Local Server Certificate Fingerprint | Retrieved |
| Fingerprint Algorithm | SHA-256 |
| Fingerprint Comparison | MATCHED |
| Certificate Fingerprint Verification | PASSED |

The matching fingerprints confirmed that the compared certificates were identical.

The actual certificate fingerprint is omitted from this document to keep the example environment-independent.

## 9. Python Certificate Verification Approach

The urllib3 library was used to test HTTPS connectivity with certificate verification enabled.

The verification approach included:

- A trusted CA certificate.
- Required certificate verification.
- An independently verified SHA-256 certificate fingerprint.
- An HTTPS connection to the local Splunk HEC endpoint.

The verified fingerprint was used to authenticate the expected server certificate during the connectivity test.

This approach addressed the observed certificate identity mismatch without disabling certificate verification.

## 10. Illustrative Python Connectivity Test

The following example represents the certificate verification approach used during troubleshooting.

```python
import urllib3

CA_CERT_PATH = r"certificates\cacert.pem"

CERT_FINGERPRINT = "REPLACE_WITH_VERIFIED_SHA256_FINGERPRINT"

HEC_HEALTH_URL = (
    "https://127.0.0.1:8088"
    "/services/collector/health"
)

http = urllib3.PoolManager(
    cert_reqs="CERT_REQUIRED",
    ca_certs=CA_CERT_PATH,
    assert_fingerprint=CERT_FINGERPRINT
)

response = http.request(
    "GET",
    HEC_HEALTH_URL
)

print("HTTP Status:", response.status)
print("Response:", response.data.decode("utf-8"))
```

This example illustrates the tested verification approach. It is not a verbatim copy of the original connectivity test or final ingestion script.

The fingerprint placeholder must be replaced with a fingerprint obtained from a trusted certificate verification process before execution.

## 11. HEC Health Check Validation

The HTTPS connectivity test successfully returned HTTP status code 200.

Observed HEC health response:

```json
{
    "text": "HEC is healthy",
    "code": 17
}
```

| Validation Parameter | Result |
|---|---|
| HTTPS Connectivity | Successful |
| HTTP Response Status | 200 |
| HEC Health Message | HEC is healthy |
| HEC Response Code | 17 |
| Connectivity Validation | PASSED |

The successful health response confirmed that the HEC service was available through the tested HTTPS connection.

## 12. Authenticated HEC Event Submission

After establishing HTTPS connectivity, an authenticated HEC event submission test was performed.

Test Script: hec_test.py

Event Submission Endpoint:

```text
https://127.0.0.1:8088/services/collector/event
```

The test used the configured HEC authentication token.

| Validation Parameter | Result |
|---|---|
| HEC Authentication | Successful |
| HTTP Response Status | 200 |
| HEC Response Code | 0 |
| HEC Response Message | Success |
| Event Submission | PASSED |

The actual HEC authentication token is excluded from this documentation.

## 13. Splunk Test Event Verification

The submitted connectivity test event was verified through Splunk Search.

```spl
index=soc_investigations source="hec_connectivity_test"
| table _time event_type environment message test_event
```

| Parameter | Result |
|---|---|
| Target Index | soc_investigations |
| Event Source | hec_connectivity_test |
| Test Event Retrieved | 1 |
| Splunk Search Verification | PASSED |

The connectivity test event is separate from the final three retained investigation records.

## 14. Certificate Verification Workflow

```text
Initial Python HTTPS Request
        |
        v
Certificate Identity Mismatch
        |
        v
Certificate Inspection
        |
        v
Browser Certificate Fingerprint
        +
Local Server Certificate Fingerprint
        |
        v
SHA-256 Fingerprint Comparison
        |
        v
Fingerprint Match Confirmed
        |
        v
Trusted CA and Fingerprint Verification
        |
        v
Successful HTTPS Connectivity Test
        |
        v
HEC Health Check
        |
        v
Authenticated Event Submission
        |
        v
Splunk Search Verification
```

## 15. Integration with Investigation Ingestion

Following connectivity and event submission testing, the Python investigation ingestion process successfully submitted the three retained investigation records to Splunk Enterprise.

| Parameter | Result |
|---|---|
| Normalized Investigation Records | 3 |
| Successfully Ingested Records | 3 |
| Failed Records | 0 |
| Duplicate Stored Investigation Events | 0 |

The exact TLS verification settings used by the final ingestion script require separate source-code verification.

## 16. Security Benefits

The tested certificate verification approach demonstrates:

- Encrypted communication through HTTPS.
- Trusted CA-based certificate validation.
- Verification of the expected server certificate fingerprint.
- Identification of certificate identity mismatch issues.
- Reduced risk of accepting an unexpected server certificate.
- Secure connectivity troubleshooting without intentionally disabling certificate verification.

These benefits apply to the verified connectivity testing configuration.

## 17. Recommended Security Practices

- Maintain SSL/TLS certificate verification.
- Avoid using verify=False as a permanent solution.
- Obtain certificate fingerprints from trusted sources.
- Protect private certificate keys.
- Keep HEC authentication tokens confidential.
- Restrict HEC token permissions to required indexes.
- Review certificate validity and expiration.
- Update trusted fingerprints through an authorized process after certificate rotation.
- Use certificates with appropriate Subject Alternative Name entries in production environments.
- Exclude private certificate material and credentials from public repositories.

## 18. Production Environment Recommendations

The fingerprint-based verification approach was tested within a controlled local SOC lab environment.

For production deployments, the preferred approach is to configure a properly managed server certificate containing the appropriate DNS name or IP address in its Subject Alternative Name extension.

Production environments should also implement:

- Trusted certificate authority management.
- Certificate expiration monitoring.
- Controlled certificate rotation.
- Secure credential storage.
- Appropriate TLS configuration.
- Centralized security monitoring.

These production controls are recommendations and were not implemented as part of the retained lab configuration.

## 19. Certificate Verification Validation Results

| Validation Parameter | Result |
|---|---|
| Certificate Identity Mismatch Identification | PASSED |
| Certificate Common Name Inspection | PASSED |
| Certificate Authority Inspection | PASSED |
| Browser Certificate Fingerprint Retrieval | PASSED |
| Local Certificate Fingerprint Retrieval | PASSED |
| SHA-256 Fingerprint Comparison | PASSED |
| Verified HTTPS Connectivity Test | PASSED |
| HEC Health Check | PASSED |
| Authenticated HEC Event Submission | PASSED |
| Splunk Test Event Verification | PASSED |

## 20. Project Limitations

- Certificate verification was tested in a local SOC lab environment.
- The default Splunk server certificate was used during troubleshooting.
- A production certificate containing a matching Subject Alternative Name was not deployed.
- Automated certificate rotation was not implemented.
- Certificate expiration monitoring was not implemented.
- Mutual TLS authentication was not implemented.
- Production-scale TLS security assessment was not performed.
- Exact certificate verification settings in each final Python script require source-code verification.
- Fingerprint verification must be reviewed when the server certificate changes.

## 21. Conclusion

The SSL/TLS certificate troubleshooting process successfully identified the certificate identity mismatch encountered during Python connectivity testing with Splunk HEC.

SHA-256 fingerprint comparison confirmed that the browser-presented certificate matched the local Splunk server certificate.

A verified HTTPS connectivity test using the trusted CA certificate and verified certificate fingerprint successfully returned HTTP status code 200.

Subsequent authenticated HEC event submission and Splunk Search verification were also successful.

SSL/TLS Connectivity Validation Status: PASSED

Environment: SOC_LAB