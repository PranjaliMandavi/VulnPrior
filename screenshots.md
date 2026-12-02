# VulnPrior — Application Screenshots

This document showcases the implemented features, dashboard interface, vulnerability assessment workflow, threat intelligence integration and remediation prioritization capabilities of VulnPrior.

---

## 01. Application Interface

The initial application interface provides options to upload a vulnerability inventory in CSV format or use the built-in sample dataset.

<img width="1280" height="698" alt="Screenshot 2026-12-03 000457" src="https://github.com/user-attachments/assets/1e28b2ca-0fdc-40fa-9e6c-2a1128224369" />


---

## 02. Sample Vulnerability Inventory

The sample inventory contains 10 vulnerability records with asset identifiers, asset names, CVE identifiers, business criticality and internet exposure information.

<img width="1277" height="704" alt="Screenshot 2026-12-03 000433" src="https://github.com/user-attachments/assets/3f7206cc-6aad-4836-a167-03d7999ef548" />


---

## 03. Security Overview Dashboard

The dashboard displays vulnerability assessment results, remediation priorities and known exploitation statistics.

### Observed Results

| Metric | Result |
|---|---:|
| Total Findings | 10 |
| Critical Priority | 9 |
| High Priority | 0 |
| Medium Priority | 1 |
| Known Exploited | 9 |
| Affected Assets | 10 |

<img width="1266" height="688" alt="Screenshot 2026-12-03 000750" src="https://github.com/user-attachments/assets/bd0a2f6b-50bc-4351-9c10-b7e3db513fac" />


---

## 04. CVSS Severity vs EPSS Exploitation Probability

The scatter plot visualizes the relationship between technical vulnerability severity and estimated exploitation probability.

The prioritized vulnerability register displays contextual risk scores, remediation priorities and proposed SLAs.

<img width="1050" height="674" alt="Screenshot 2026-12-03 000824" src="https://github.com/user-attachments/assets/ecdf01f7-04df-40b1-b007-1d0da71d1eec" />


---

## 05. Vulnerability Register

The vulnerability register allows analysts to search and filter vulnerability findings by CVE identifier, asset name and remediation priority.

<img width="1015" height="563" alt="Screenshot 2026-12-03 000923" src="https://github.com/user-attachments/assets/6f02ad82-f79c-452b-80ab-40155aeab8b6" />


---

## 06. Vulnerability Investigation

The investigation interface provides expandable records for examining individual vulnerability findings associated with affected assets.

<img width="1029" height="518" alt="Screenshot 2026-12-03 000932" src="https://github.com/user-attachments/assets/59c4c5e1-e995-4d8e-8baa-e3367a9c4a5a" />


---

## 07. Asset Inventory

The asset inventory provides visibility into affected systems, business criticality, internet exposure and maximum calculated risk scores.

### Observed Results

| Metric | Result |
|---|---:|
| Affected Assets | 10 |
| Internet-Facing Assets | 5 |
| Critical Business Assets | 4 |

<img width="1277" height="698" alt="Screenshot 2026-12-03 001005" src="https://github.com/user-attachments/assets/6a903155-05ed-4bdc-a7b4-4152933a5654" />


---

## 08. Threat Intelligence

The threat intelligence dashboard presents exploitation intelligence obtained from FIRST EPSS and the CISA KEV catalog.

### Observed Results

| Metric | Result |
|---|---:|
| KEV Listed Findings | 9 |
| Known Ransomware Use | 6 |
| Findings with EPSS Above 50% | 10 |

The dashboard also displays KEV addition dates, ransomware-use status, CISA remediation deadlines and exploitation probability.

<img width="1280" height="701" alt="Screenshot 2026-12-03 001022" src="https://github.com/user-attachments/assets/a6369bdf-713d-4160-ab0a-ab62a7766c6b" />


---

## 09. Remediation Center

The remediation center presents prioritized vulnerability findings, calculated risk scores, recommended actions and proposed remediation SLAs.

| Priority | Proposed SLA |
|---|---|
| P1 - Critical | 24 hours |
| P2 - High | 7 days |
| P3 - Medium | 30 days |
| P4 - Low | 90 days |

<img width="1271" height="704" alt="Screenshot 2026-12-03 001033" src="https://github.com/user-attachments/assets/6e1c4bb4-79a9-4a80-a48e-7da99e796aa2" />


---

## 10. Assessment Reports

The reporting interface provides options to export vulnerability assessment results in CSV format.

Available report options:

- Complete Assessment Report
- Critical Vulnerability Report
- Remediation Action Plan

<img width="1276" height="594" alt="Screenshot 2026-12-03 001045" src="https://github.com/user-attachments/assets/8cc5fcc9-df76-444b-b286-a4fbefc11dc7" />


---

## 11. Settings and Risk Scoring Methodology

The methodology interface displays the weighted risk-scoring model, remediation policies and vulnerability intelligence sources.

| Risk Factor | Weight |
|---|---:|
| CVSS Severity | 30% |
| EPSS Probability | 25% |
| CISA KEV Membership | 25% |
| Asset Criticality | 15% |
| Internet Exposure | 5% |
| **Total** | **100%** |

The priority override assigns P1 Critical priority to KEV-listed vulnerabilities affecting internet-facing assets when the required intelligence is complete.

<img width="1280" height="700" alt="Screenshot 2026-12-03 001058" src="https://github.com/user-attachments/assets/87b0b513-6cf6-44c8-ac87-72952dded75b" />


---

## Assessment Summary

- Successfully processed 10 sample vulnerability records.
- Identified 9 critical-priority findings.
- Identified 9 vulnerabilities listed in CISA KEV.
- Identified 6 findings associated with known ransomware use.
- Incorporated asset criticality and internet exposure into risk assessment.
- Presented contextual remediation priorities and proposed SLAs.

## Technical Documentation

- [Project Overview](README.md)
- [Risk Scoring Methodology](docs/risk_model.md)
- [Testing and Validation](docs/testing_results.md)

---

**Note:** All screenshots represent the actual VulnPrior application running with sample vulnerability inventories. The results do not represent vulnerabilities discovered through scanning production infrastructure.

Risk weights and remediation SLAs are custom educational policies, not official industry standards.

**Project:** VulnPrior v1.0

**Author:** Pranjali Mandavi
