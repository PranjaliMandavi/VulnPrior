# VulnPrior — Testing and Validation

## 1. Testing Objective

The objective of testing was to evaluate vulnerability intelligence retrieval, input validation, contextual risk scoring, remediation prioritization and handling of incomplete vulnerability intelligence.

Testing was conducted locally using sample vulnerability inventories.

## 2. Testing Environment

- Python
- Streamlit
- Pandas
- Windows
- NVD API
- FIRST EPSS API
- CISA KEV Catalog

## 3. Test Datasets

| Dataset | Purpose |
|---|---|
| vulnerabilities.csv | Standard vulnerability inventory |
| test_mixed_risk.csv | Risk classification across different vulnerabilities |
| test_asset_context.csv | Impact of asset criticality and internet exposure |
| test_invalid_input.csv | Input validation |
| test_missing_intelligence.csv | Handling unavailable vulnerability intelligence |

## 4. Test Case 1 — Mixed Risk Assessment

**Dataset:** `test_mixed_risk.csv`

**Objective:** Verify that the application assigns different remediation priorities based on vulnerability intelligence and asset context.

### Observed Results

| Metric | Result |
|---|---:|
| Total findings | 5 |
| Critical priority | 4 |
| High priority | 0 |
| Medium priority | 1 |
| Known exploited | 4 |
| Affected assets | 5 |

**Status:** Passed

**Observation:** The application successfully processed five vulnerability records and produced differentiated remediation priorities.

## 5. Test Case 2 — Invalid Input Validation

**Dataset:** `test_invalid_input.csv`

**Objective:** Verify that malformed CVE identifiers are rejected.

### Observed Result

The application displayed the following validation error:

`Invalid CVE identifier.`

**Status:** Passed

**Observation:** The application rejected the invalid CVE identifier.

**Additional observation:** The previous assessment results remained visible after the validation error. Clearing or explicitly marking stale results is a potential usability improvement.

## 6. Test Case 3 — Missing Vulnerability Intelligence

**Dataset:** `test_missing_intelligence.csv`

### Test Input

| Field | Value |
|---|---|
| Asset ID | T301 |
| Asset Name | Test Server |
| CVE ID | CVE-2099-999999 |
| Asset Criticality | 4 |
| Internet Facing | Yes |

### Observed Results

- Total findings: 1
- Critical priority: 0
- High priority: 0
- Medium priority: 0
- Findings requiring analyst review: 1

The application displayed a warning indicating that the finding contained incomplete intelligence and required analyst review.

**Status:** Passed

**Observation:** Missing vulnerability intelligence was not automatically interpreted as low risk.

## 7. Test Case 4 — Asset Context Assessment

**Dataset:** `test_asset_context.csv`

**Objective:** Evaluate how asset criticality and internet exposure influence remediation priorities for otherwise comparable vulnerability findings.

**Expected behaviour:** Higher asset criticality and internet exposure should increase the calculated risk score when other factors remain unchanged.

**Status:** Detailed output verification pending.

## 8. External Intelligence Integration

The individual intelligence modules were tested using CVE-2021-44228 (Log4Shell).

| Intelligence Source | Observed Result |
|---|---|
| NVD | CVSS 10.0 |
| CVSS Version | 3.1 |
| NVD Severity | Critical |
| FIRST EPSS | 0.99999 |
| EPSS Data Date | 2026-12-01 |
| CISA KEV | Listed |
| Known Ransomware Use | Known |

The EPSS value represents a development-time observation and may change over time.

## 9. Testing Summary

| Test | Status |
|---|---|
| NVD intelligence retrieval | Passed |
| EPSS intelligence retrieval | Passed |
| CISA KEV retrieval | Passed |
| Mixed risk assessment | Passed |
| Invalid CVE validation | Passed |
| Missing intelligence handling | Passed |
| Detailed asset context verification | Pending |

## 10. Testing Limitations

- Testing was performed using sample vulnerability inventories.
- No production infrastructure was scanned.
- Large-scale performance testing was not conducted.
- Automated unit testing has not been established.
- External intelligence service failures require further systematic testing.
- The risk model has not been calibrated against enterprise incident data.
- The application supports remediation decisions but does not independently verify vulnerability presence or apply patches.

## 11. Conclusion

The observed tests demonstrate that VulnPrior can retrieve external vulnerability intelligence, process sample vulnerability inventories, assign contextual remediation priorities, reject malformed CVE identifiers and flag incomplete intelligence for analyst review.

Further testing is required before considering production deployment.
