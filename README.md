# VulnPrior — Risk-Based Vulnerability Prioritization Tool

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![NVD](https://img.shields.io/badge/NVD-Vulnerability_Intelligence-blue)
![EPSS](https://img.shields.io/badge/FIRST-EPSS-orange)
![CISA](https://img.shields.io/badge/CISA-KEV-red)
![Version](https://img.shields.io/badge/Version-1.0-blue)
![Status](https://img.shields.io/badge/Status-Working_Prototype-green)

## Overview

VulnPrior is a risk-based vulnerability prioritization tool developed to help security analysts identify which vulnerabilities should be remediated first.

Instead of relying solely on CVSS severity, VulnPrior combines vulnerability intelligence, exploitation probability, known exploitation status and organizational asset context to support informed remediation decisions.

The application provides an interactive security dashboard through which analysts can import vulnerability inventories, perform contextual risk assessments, investigate findings and review remediation priorities.

## Application Demonstration

Explore the complete application interface, assessment dashboard, vulnerability register, asset inventory, threat intelligence, remediation center and reporting capabilities.

- [Application Screenshots](screenshots.md)
- [Risk Scoring Methodology](docs/risk_model.md)
- [Testing and Validation](docs/testing_results.md)

### Sample Assessment Results

| Metric | Observed Result |
|---|---:|
| Total Vulnerability Findings | 10 |
| Critical Priority | 9 |
| High Priority | 0 |
| Medium Priority | 1 |
| Low Priority | 0 |
| KEV-Listed Findings | 9 |
| Affected Assets | 10 |
| Internet-Facing Assets | 5 |
| Critical Business Assets | 4 |
| Findings Associated with Known Ransomware Use | 6 |
| Findings with EPSS Above 50% | 10 |

**Assessment date:** 3 December 2026

These results were obtained using a controlled sample vulnerability inventory and do not represent vulnerabilities discovered by scanning production infrastructure.

---

## Problem Statement

Organizations frequently deal with large numbers of identified vulnerabilities but have limited time and resources for remediation.

Traditional CVSS-based prioritization focuses primarily on technical severity. However, a high-severity vulnerability does not necessarily represent the highest immediate risk to an organization.

Effective vulnerability management also requires consideration of:

- Probability of exploitation.
- Evidence of exploitation in the wild.
- Business criticality of affected assets.
- Internet-facing exposure.
- Availability of vulnerability intelligence.

VulnPrior addresses this problem by combining these factors into a contextual risk-prioritization workflow.

## Project Objectives

- Automate vulnerability intelligence enrichment.
- Integrate multiple public cybersecurity intelligence sources.
- Prioritize vulnerabilities using technical and business context.
- Identify vulnerabilities with evidence of known exploitation.
- Provide an interactive dashboard for security analysts.
- Handle invalid inputs and incomplete intelligence.
- Generate contextual remediation priorities and proposed SLAs.
- Support informed vulnerability management decisions.

## Key Features

| Feature | Description |
|---|---|
| CSV Inventory Import | Upload asset and vulnerability information |
| NVD Integration | Retrieve CVSS scores, severity and vulnerability descriptions |
| FIRST EPSS Integration | Retrieve estimated exploitation probability |
| CISA KEV Integration | Identify vulnerabilities listed in the Known Exploited Vulnerabilities catalog |
| Contextual Risk Assessment | Incorporate asset criticality and internet exposure |
| Weighted Risk Engine | Calculate contextual vulnerability risk scores |
| Priority Override | Escalate internet-facing KEV findings to critical priority when intelligence is complete |
| Vulnerability Register | Search and filter vulnerability findings |
| Asset Inventory | Review affected assets and business criticality |
| Threat Intelligence | Review exploitation and ransomware-use intelligence |
| Remediation Center | Present remediation priorities and proposed SLAs |
| Assessment Reports | Provide CSV report export options |
| Interactive Dashboard | Visualize vulnerability exposure and risk distribution |
| Input Validation | Identify malformed CVE identifiers |
| Missing Intelligence Handling | Flag findings requiring analyst review |

---

## System Architecture

```mermaid
flowchart TD
    A[CSV Upload or Sample Inventory] --> B[Input Validation]
    B --> C[Vulnerability Intelligence Enrichment]
    C --> D[NVD API]
    C --> E[FIRST EPSS API]
    C --> F[CISA KEV Catalog]
    D --> G[Risk Assessment Engine]
    E --> G
    F --> G
    H[Asset Criticality] --> G
    I[Internet Exposure] --> G
    G --> J{Complete Intelligence?}
    J -->|Yes| K[Weighted Risk Calculation]
    J -->|No| L[Manual Analyst Review]
    K --> M[Priority Classification and Override]
    M --> N[Remediation Prioritization]
    N --> O[Streamlit Security Dashboard]
    L --> O
    O --> P[Assessment Reports]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and risk calculation |
| Streamlit | Interactive web application |
| Pandas | CSV processing and data analysis |
| REST APIs | External vulnerability intelligence retrieval |
| NVD | Vulnerability metadata and CVSS scores |
| FIRST EPSS | Exploitation probability estimation |
| CISA KEV | Known exploitation intelligence |
| GitHub | Version control and project documentation |

---

## Vulnerability Intelligence Sources

### 1. National Vulnerability Database (NVD)

NVD provides vulnerability information associated with CVE identifiers.

Information retrieved includes:

- CVE identifier
- Vulnerability description
- CVSS base score
- CVSS severity
- CVSS version

CVSS represents the technical severity of a vulnerability rather than its exploitation probability.

**Official source:** https://nvd.nist.gov/

### 2. Exploit Prediction Scoring System (EPSS)

EPSS, maintained by FIRST, estimates the probability that a published vulnerability will be exploited in the wild within the next 30 days.

Information retrieved includes:

- EPSS score
- Exploitation probability
- EPSS percentile
- Intelligence date

EPSS helps differentiate vulnerabilities based on estimated exploitation likelihood.

An EPSS score is not a prediction that a specific organizational asset will be compromised.

**Official source:** https://www.first.org/epss/

### 3. CISA Known Exploited Vulnerabilities (KEV)

The CISA KEV catalog identifies vulnerabilities for which there is evidence of exploitation in the wild.

Information retrieved includes:

- Known exploitation status
- Vendor and product
- Vulnerability name
- Date added
- Required action
- Remediation due date
- Known ransomware campaign use

Absence from the KEV catalog does not establish that a vulnerability has never been exploited.

CISA KEV due dates apply to covered US federal agencies and should not automatically be interpreted as mandatory deadlines for every organization.

**Official source:** https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

## Risk Assessment Methodology

VulnPrior uses a custom weighted risk-scoring model that combines five principal risk factors.

### Risk Factors and Weights

| Risk Factor | Source | Weight |
|---|---|---:|
| CVSS Severity | NVD | 30% |
| Exploitation Probability | FIRST EPSS | 25% |
| Known Exploitation | CISA KEV | 25% |
| Asset Criticality | User Inventory | 15% |
| Internet Exposure | User Inventory | 5% |
| **Total** | | **100%** |

### Risk Score Formula

```text
Risk Score =
    (CVSS / 10 × 30)
    + (EPSS × 25)
    + (KEV × 25)
    + (Asset Criticality / 5 × 15)
    + (Internet Exposure × 5)
```

### Input Normalization

| Parameter | Accepted Value |
|---|---|
| CVSS | 0 to 10 |
| EPSS | 0 to 1 |
| KEV Membership | 1 = Listed, 0 = Not listed |
| Asset Criticality | 1 to 5 |
| Internet Exposure | 1 = Yes, 0 = No |

The maximum possible risk score is 100.

The minimum calculated score for complete, valid inputs is 3 because asset criticality has a minimum accepted value of 1.

### Asset Criticality Scale

The following scale illustrates the intended interpretation of asset criticality.

| Value | Business Criticality |
|---:|---|
| 1 | Very Low |
| 2 | Low |
| 3 | Moderate |
| 4 | High |
| 5 | Critical |

### Priority Classification

| Priority | Risk Score | Proposed Remediation SLA |
|---|---|---|
| P1 - Critical | 80–100 | 24 hours |
| P2 - High | 60 to below 80 | 7 days |
| P3 - Medium | 40 to below 60 | 30 days |
| P4 - Low | Below 40 | 90 days |
| Manual Review | Incomplete intelligence | Pending assessment |

Priority thresholds are evaluated before the final risk score is rounded.

### Priority Override

A vulnerability receives P1 Critical priority when:

- It is listed in the CISA KEV catalog.
- The affected asset is internet-facing.
- All required vulnerability intelligence is available.

This override applies even when the calculated risk score is below the normal P1 threshold.

The original calculated risk score is retained.

### Missing Intelligence Handling

If any required CVSS, EPSS or KEV intelligence is unavailable, the risk engine returns:

```text
risk_score: None
priority: Manual Review
sla: Pending assessment
reason: Incomplete vulnerability intelligence
```

This prevents unavailable intelligence from being incorrectly interpreted as zero risk.

### Worked Example — CVE-2021-44228 (Log4Shell)

The following example uses values observed during project testing.

| Parameter | Value |
|---|---:|
| CVSS | 10.0 |
| EPSS | 0.99999 |
| KEV Membership | 1 |
| Asset Criticality | 5 |
| Internet Exposure | 1 |

Calculation:

```text
Risk Score =
    (10 / 10 × 30)
    + (0.99999 × 25)
    + (1 × 25)
    + (5 / 5 × 15)
    + (1 × 5)

Risk Score =
    30 + 24.99975 + 25 + 15 + 5

Unrounded Risk Score = 99.99975
Returned Risk Score  = 99.9998
```

Assessment result:

| Parameter | Result |
|---|---|
| Risk Score | 99.9998 |
| Priority | P1 - Critical |
| Proposed SLA | 24 hours |
| Reason | Known exploitation and internet exposure |

### Risk Assessment Workflow

1. Read vulnerability records from the inventory.
2. Validate CVE identifiers and asset information.
3. Retrieve vulnerability metadata from NVD.
4. Retrieve exploitation intelligence from FIRST EPSS.
5. Check CISA KEV catalog membership.
6. Evaluate organizational asset context.
7. Check for incomplete vulnerability intelligence.
8. Calculate contextual risk when intelligence is complete.
9. Apply priority thresholds and override logic.
10. Display assessment results and remediation priorities.

> The scoring methodology, weights, priority thresholds and remediation SLAs are custom educational policies. They are not official CVSS, EPSS, CISA or regulatory risk-scoring standards.

For additional details, see [Risk Scoring Methodology](docs/risk_model.md).

---

## Application Modules

VulnPrior provides seven primary workspace modules.

### 1. Security Overview

The main dashboard provides visibility into:

- Total vulnerability findings
- Critical-priority findings
- High-priority findings
- Medium-priority findings
- KEV-listed findings
- Affected assets
- Remediation priority distribution
- Known exploitation distribution
- CVSS severity versus EPSS probability
- Prioritized vulnerability register
- Findings requiring analyst review

### 2. Vulnerability Register

Provides a centralized interface for reviewing and investigating vulnerability findings.

Capabilities include:

- Search by CVE identifier or asset name.
- Filter findings by remediation priority.
- Review CVSS and EPSS values.
- Review KEV membership.
- Examine contextual risk scores.
- Review proposed remediation SLAs.
- Expand individual vulnerability investigation records.

### 3. Asset Inventory

Provides visibility into affected systems and their organizational importance.

Information includes:

- Asset identifiers
- Asset names
- Vulnerability record counts
- Business criticality
- Internet-facing asset counts
- Maximum risk score per asset
- Asset risk visualization

### 4. Threat Intelligence

Presents exploitation intelligence obtained from FIRST EPSS and CISA KEV.

Information includes:

- KEV-listed findings
- Known ransomware-use status
- EPSS probability
- KEV addition dates
- CISA remediation due dates
- Exploitation probability visualization

Known ransomware use indicates intelligence associated with a vulnerability, not evidence of ransomware activity within the assessed organization.

### 5. Remediation Center

Presents prioritized vulnerability findings to support remediation planning.

Information includes:

- CVE identifier
- Affected asset
- Risk score
- Remediation priority
- Proposed SLA
- Recommended actions

The application supports remediation decisions but does not automatically patch affected systems.

### 6. Assessment Reports

Provides CSV export options for:

- Complete Assessment Report
- Critical Vulnerability Report
- Remediation Action Plan

### 7. Settings and Methodology

Displays:

- Weighted risk model
- Risk factor distribution
- Remediation policies
- Priority override logic
- Intelligence sources
- Assessment and API cache clearing controls

[View Complete Application Screenshots](screenshots.md)

---

## Input Dataset

The application accepts vulnerability inventory files in CSV format.

### Required Fields

| Field | Description |
|---|---|
| `asset_id` | Unique identifier associated with an asset |
| `asset_name` | Name or description of the asset |
| `cve_id` | Common Vulnerabilities and Exposures identifier |
| `asset_criticality` | Business criticality on a scale of 1 to 5 |
| `internet_facing` | Internet exposure represented by Yes or No |

### Example CSV

```csv
asset_id,asset_name,cve_id,asset_criticality,internet_facing
A001,Web Server,CVE-2021-44228,5,Yes
A002,VPN Gateway,CVE-2023-4966,5,Yes
A003,Windows Workstation,CVE-2023-23397,3,No
```

The repository includes a sample inventory containing 10 vulnerability records associated with illustrative organizational assets.

The sample inventory does not represent vulnerabilities discovered in an actual production environment.

---

## Repository Structure

```text
VulnPrior/
├── .streamlit/
│   └── config.toml
├── docs/
│   ├── risk_model.md
│   └── testing_results.md
├── app.py
├── nvd_api.py
├── epss_api.py
├── kev_api.py
├── risk_engine.py
├── requirements.txt
├── vulnerabilities.csv
├── test_asset_context.csv
├── test_invalid_input.csv
├── test_missing_intelligence.csv
├── test_mixed_risk.csv
├── .gitignore
├── screenshots.md
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Streamlit interface and assessment workflow |
| `nvd_api.py` | NVD vulnerability intelligence retrieval |
| `epss_api.py` | FIRST EPSS intelligence retrieval |
| `kev_api.py` | CISA KEV catalog integration |
| `risk_engine.py` | Weighted risk calculation and prioritization |
| `requirements.txt` | Python dependencies |
| `vulnerabilities.csv` | Sample vulnerability inventory |
| `test_asset_context.csv` | Asset-context comparison dataset |
| `test_invalid_input.csv` | Invalid input testing |
| `test_missing_intelligence.csv` | Missing intelligence testing |
| `test_mixed_risk.csv` | Mixed-risk assessment testing |
| `.streamlit/config.toml` | Dashboard theme and browser configuration |
| `.gitignore` | Version control exclusions |
| `screenshots.md` | Application screenshot documentation |
| `docs/risk_model.md` | Risk methodology documentation |
| `docs/testing_results.md` | Testing and validation documentation |

---

## Installation and Setup

### Prerequisites

- Python 3 compatible with the project dependencies
- pip
- Internet connectivity
- Git, if cloning the repository

### Step 1 — Clone the Repository

```bash
git clone https://github.com/PranjaliMandavi/VulnPrior.git
cd VulnPrior
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux or macOS:**

```bash
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 — Launch the Application

```bash
python -m streamlit run app.py
```

### Step 5 — Open the Dashboard

Open the local Streamlit URL displayed in the terminal.

The default URL is:

```text
http://localhost:8501
```

## Usage

1. Launch the Streamlit application.
2. Open the vulnerability inventory import section.
3. Upload a CSV file or select the sample vulnerability inventory.
4. Review the imported vulnerability records.
5. Click **Run Risk Assessment**.
6. Wait for vulnerability intelligence enrichment.
7. Review the Security Overview dashboard.
8. Examine individual findings in the Vulnerability Register.
9. Review asset context and exploitation intelligence.
10. Examine remediation priorities and proposed SLAs.
11. Investigate findings with incomplete intelligence.
12. Export the required assessment report.

---

## Testing and Validation

The application was tested using controlled sample inventories and different input scenarios.

### Test 1 — Complete Sample Inventory Assessment

**Dataset:** `vulnerabilities.csv`

**Objective:** Evaluate the assessment workflow using the complete 10-record sample inventory.

**Observed results:**

| Metric | Result |
|---|---:|
| Total Findings | 10 |
| Critical Priority | 9 |
| High Priority | 0 |
| Medium Priority | 1 |
| Low Priority | 0 |
| KEV-Listed Findings | 9 |
| Affected Assets | 10 |
| Internet-Facing Assets | 5 |
| Known Ransomware Use | 6 |

**Observation:** The application completed the assessment and displayed contextual remediation priorities, exploitation intelligence and asset-level risk information.

**Evidence:** [Application Screenshots](screenshots.md)

### Test 2 — Mixed-Risk Vulnerability Assessment

**Dataset:** `test_mixed_risk.csv`

**Objective:** Evaluate risk classification using vulnerability records with different asset criticality and exposure characteristics.

**Observed results:**

| Metric | Result |
|---|---:|
| Total Findings | 5 |
| Critical Priority | 4 |
| High Priority | 0 |
| Medium Priority | 1 |
| KEV-Listed Findings | 4 |
| Affected Assets | 5 |

**Observation:** The assessment successfully enriched and classified the sample vulnerability records.

### Test 3 — Invalid CVE Identifier

**Dataset:** `test_invalid_input.csv`

**Objective:** Verify that incorrectly formatted CVE identifiers are detected.

**Observed validation message:**

```text
Invalid CVE identifier.
```

**Observation:** The application detected malformed CVE input.

### Test 4 — Missing Vulnerability Intelligence

**Dataset:** `test_missing_intelligence.csv`

**Test identifier:**

```text
CVE-2099-999999
```

**Objective:** Evaluate application behavior when a syntactically valid CVE identifier has no available vulnerability intelligence.

**Observed warning:**

```text
1 findings contain incomplete intelligence.
Analyst review is required.
```

**Observation:** The application flagged the record for manual analyst review rather than assigning a misleading low-risk score.

### Test 5 — Asset Context Comparison

**Dataset:** `test_asset_context.csv`

**Objective:** Evaluate how differences in asset criticality and internet exposure influence contextual vulnerability prioritization.

The dataset is included for reproducing the asset-context assessment.

Specific observed results for this test are not claimed here.

### Testing Summary

| Test Scenario | Status |
|---|---|
| Complete sample inventory | Executed successfully |
| Mixed-risk inventory | Executed successfully |
| Invalid CVE identifier | Validation message observed |
| Missing intelligence | Analyst review warning observed |
| Asset context comparison | Test dataset included |

The recorded assessment results represent development testing snapshots. Live vulnerability intelligence may change over time.

For additional information, see [Testing and Validation](docs/testing_results.md).

---

## Security Considerations

- User input validation is performed before assessment.
- Missing vulnerability intelligence is flagged for analyst review.
- Public vulnerability intelligence sources are used.
- Python virtual environments and cache files should remain excluded from version control.
- Sensitive organizational asset inventories should not be uploaded to public repositories.
- External API responses should be treated as untrusted input.
- API failures must not be interpreted as confirmation that a vulnerability is safe.
- Remediation decisions should be reviewed by a qualified security analyst.
- Streamlit usage statistics collection is disabled through the application configuration.

## Limitations

- VulnPrior is a prioritization tool, not an active vulnerability scanner.
- The application depends on the accuracy of the supplied vulnerability inventory.
- External intelligence sources require internet connectivity.
- API availability and rate limits may affect assessment performance.
- EPSS scores and KEV catalog membership may change over time.
- The risk model is a custom heuristic and has not been validated against enterprise incident datasets.
- The risk score is not a calibrated probability of organizational compromise.
- The application does not independently verify whether supplied assets are actually vulnerable.
- Known exploitation status does not prove that exploitation has occurred within the user's organization.
- Absence from CISA KEV does not establish absence of exploitation.
- Asset criticality and internet exposure are supplied by the user.
- Proposed remediation SLAs are educational policies rather than contractual or regulatory requirements.
- The application does not automatically deploy patches or verify remediation completion.
- The project is a working educational prototype, not a production-ready enterprise vulnerability management platform.

---

## Future Enhancements

- Integration with vulnerability scanners such as Nessus and OpenVAS.
- Automated vulnerability inventory synchronization.
- Persistent assessment history.
- Scheduled threat intelligence refresh.
- Remediation tracking and SLA monitoring.
- Risk model calibration using historical security data.
- Role-based access control.
- Integration with ticketing platforms.
- Integration with SIEM and SOAR platforms.
- Automated regression testing.
- Containerized deployment.
- Enterprise asset inventory integration.
- Risk acceptance and exception management.

These enhancements are proposed future improvements and are not currently claimed functionality.

## Cybersecurity Applications

VulnPrior demonstrates concepts relevant to:

- Vulnerability Management
- Exposure Management
- Threat Intelligence
- Security Operations
- Risk-Based Remediation
- Security Automation
- Cybersecurity Risk Assessment
- Asset Risk Management
- Security Reporting

## Learning Outcomes

Through the development of this project, I gained practical experience in:

- Integrating cybersecurity intelligence APIs.
- Understanding CVSS, EPSS and CISA KEV.
- Differentiating technical severity from contextual risk.
- Designing weighted vulnerability prioritization logic.
- Implementing priority override rules.
- Processing structured cybersecurity datasets.
- Building interactive security dashboards.
- Incorporating business asset context into risk assessment.
- Handling invalid inputs and unavailable intelligence.
- Designing remediation prioritization policies.
- Testing and documenting cybersecurity applications.

---

## Project Documentation

| Document | Description |
|---|---|
| [Application Screenshots](screenshots.md) | Visual demonstration of the application |
| [Risk Scoring Methodology](docs/risk_model.md) | Risk factors, weights and prioritization logic |
| [Testing and Validation](docs/testing_results.md) | Testing scenarios and observed results |

## References

- [National Vulnerability Database](https://nvd.nist.gov/)
- [NVD Vulnerability API Documentation](https://nvd.nist.gov/developers/vulnerabilities)
- [FIRST EPSS](https://www.first.org/epss/)
- [FIRST CVSS](https://www.first.org/cvss/)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

---

## Author

**Pranjali Mandavi**

Cybersecurity Project Portfolio

[GitHub Profile](https://github.com/PranjaliMandavi)

---

## Disclaimer

VulnPrior was developed as an educational cybersecurity project demonstrating threat intelligence integration, vulnerability management and contextual remediation prioritization.

The application is intended to support analyst decision-making and should not be treated as a substitute for professional vulnerability assessment, enterprise risk management or regulatory compliance evaluation.

---

**VulnPrior v1.0 | Risk-Based Vulnerability Management | Educational Security Project**
