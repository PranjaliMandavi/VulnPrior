
# VulnPrior — Risk-Based Vulnerability Prioritization Tool

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![NVD](https://img.shields.io/badge/NVD-Vulnerability_Intelligence-blue)
![EPSS](https://img.shields.io/badge/FIRST-EPSS-orange)
![CISA](https://img.shields.io/badge/CISA-KEV-red)
![Status](https://img.shields.io/badge/Status-Working_Prototype-green)

## Overview

VulnPrior is a risk-based vulnerability prioritization tool developed to help security analysts identify which vulnerabilities should be remediated first.

Instead of relying solely on CVSS severity, the application combines vulnerability intelligence, exploitation probability, known exploitation status and organizational asset context to support informed remediation decisions.

The application provides an interactive security dashboard through which analysts can import vulnerability inventories, perform risk assessments and review remediation priorities.

## Application Demonstration

Explore the VulnPrior application through its dashboard,
vulnerability register, asset inventory, threat intelligence,
remediation center and reporting interface.

- [Application Screenshots](screenshots.md)
- [Risk Scoring Methodology](docs/risk_model.md)
- [Testing and Validation](docs/testing_results.md)

### Sample Assessment Results

| Metric | Result |
|---|---:|
| Total Vulnerability Findings | 10 |
| Critical Priority | 9 |
| High Priority | 0 |
| Medium Priority | 1 |
| Known Exploited Vulnerabilities | 9 |
| Affected Assets | 10 |
| Internet-Facing Assets | 5 |
| Findings Associated with Known Ransomware Use | 6 |

These results were obtained using a sample vulnerability
inventory on 3 December 2026.



## Problem Statement

Organizations frequently deal with large numbers of identified vulnerabilities but have limited time and resources for remediation.

Traditional CVSS-based prioritization focuses primarily on technical severity. However, a high-severity vulnerability does not necessarily represent the highest immediate risk to an organization.

Effective vulnerability management also requires consideration of:

- Probability of exploitation
- Evidence of exploitation in the wild
- Business criticality of affected assets
- Internet-facing exposure
- Availability of vulnerability intelligence

VulnPrior addresses this problem by combining these factors into a contextual risk-prioritization workflow.

## Project Objectives

- Automate vulnerability intelligence enrichment.
- Integrate multiple public security intelligence sources.
- Prioritize vulnerabilities using technical and business context.
- Identify vulnerabilities with evidence of known exploitation.
- Provide an interactive dashboard for security analysts.
- Handle invalid input and incomplete intelligence.
- Support informed remediation decisions.

## Key Features

| Feature | Description |
|---|---|
| CSV Inventory Import | Upload asset and vulnerability information |
| NVD Integration | Retrieve CVSS scores, severity and vulnerability descriptions |
| FIRST EPSS Integration | Retrieve estimated exploitation probability |
| CISA KEV Integration | Identify vulnerabilities listed in the Known Exploited Vulnerabilities catalog |
| Contextual Risk Assessment | Consider asset criticality and internet exposure |
| Risk Classification | Categorize findings according to remediation priority |
| Interactive Dashboard | Visualize vulnerability exposure and risk distribution |
| Input Validation | Identify invalid CVE identifiers |
| Missing Intelligence Handling | Flag findings requiring additional analyst review |

## System Architecture

```mermaid
flowchart TD
    A[User Uploaded CSV / Sample Inventory] --> B[Input Validation]
    B --> C[Vulnerability Intelligence Enrichment]
    C --> D[NVD API]
    C --> E[FIRST EPSS API]
    C --> F[CISA KEV Catalog]
    D --> G[Risk Assessment Engine]
    E --> G
    F --> G
    H[Asset Criticality] --> G
    I[Internet Exposure] --> G
    G --> J[Risk Classification]
    J --> K[Remediation Prioritization]
    K --> L[Streamlit Security Dashboard]
    G --> M[Incomplete Intelligence Review]
    M --> L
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

## Vulnerability Intelligence Sources

### 1. National Vulnerability Database (NVD)

NVD provides vulnerability information associated with CVE identifiers.

Information retrieved includes:

- CVE identifier
- Vulnerability description
- CVSS base score
- CVSS severity
- CVSS version

CVSS represents the technical severity of a vulnerability, rather than its exploitation probability.

Official source: https://nvd.nist.gov/

### 2. Exploit Prediction Scoring System (EPSS)

EPSS, maintained by FIRST, estimates the probability that a published vulnerability will be exploited in the wild within the next 30 days.

Information retrieved includes:

- EPSS score
- Exploitation probability
- Percentile
- Intelligence date

EPSS helps differentiate vulnerabilities based on estimated exploitation likelihood.

Official source: https://www.first.org/epss/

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

CISA KEV due dates are federal remediation deadlines and should not automatically be interpreted as mandatory deadlines for every organization.

Official source: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

## Risk Assessment Methodology

VulnPrior combines five principal risk factors.

| Risk Factor | Source | Purpose |
|---|---|---|
| CVSS Severity | NVD | Technical severity |
| Exploitation Probability | FIRST EPSS | Estimated likelihood of exploitation |
| Known Exploitation | CISA KEV | Evidence of exploitation in the wild |
| Asset Criticality | User inventory | Business importance of the affected asset |
| Internet Exposure | User inventory | External accessibility of the affected asset |

The risk engine combines these factors to determine contextual remediation priority.

Two assets affected by the same CVE may have different remediation priorities depending on their business criticality and exposure.

### Risk Assessment Workflow

1. Read vulnerability records from the inventory.
2. Validate CVE identifiers and asset information.
3. Retrieve vulnerability metadata from NVD.
4. Retrieve exploitation intelligence from FIRST EPSS.
5. Check the CISA KEV catalog.
6. Evaluate organizational asset context.
7. Calculate contextual risk.
8. Assign remediation priority.
9. Display assessment results on the dashboard.
10. Flag incomplete intelligence for analyst review.

The scoring methodology is a project-specific heuristic designed to support analyst decision-making. It is not an official CVSS, EPSS or regulatory risk-scoring standard.

## Security Monitoring Dashboard

The dashboard provides visibility into:

- Total vulnerability findings
- Critical-priority findings
- High-priority findings
- Medium-priority findings
- Known exploited vulnerabilities
- Affected assets
- Remediation priority distribution
- Known exploitation distribution
- Findings requiring analyst review

This allows analysts to review vulnerability exposure and identify remediation priorities from a centralized interface.

## Input Dataset

The application accepts vulnerability inventory files in CSV format.

### Required Fields

| Field | Description |
|---|---|
| asset_id | Unique identifier associated with an asset |
| asset_name | Name or description of the asset |
| cve_id | Common Vulnerabilities and Exposures identifier |
| asset_criticality | Business criticality on a scale of 1 to 5 |
| internet_facing | Whether the asset is internet-facing |

### Example CSV

```csv
asset_id,asset_name,cve_id,asset_criticality,internet_facing
A001,Web Server,CVE-2021-44228,5,Yes
A002,VPN Gateway,CVE-2023-4966,5,Yes
A003,Windows Workstation,CVE-2023-23397,3,No
```

The repository includes a sample inventory containing 10 vulnerability records associated with illustrative organizational assets.

The sample inventory does not represent vulnerabilities discovered in an actual production environment.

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
| app.py | Streamlit interface and assessment workflow |
| nvd_api.py | NVD vulnerability intelligence retrieval |
| epss_api.py | EPSS intelligence retrieval |
| kev_api.py | CISA KEV catalog integration |
| risk_engine.py | Risk calculation and prioritization |
| vulnerabilities.csv | Sample vulnerability inventory |
| requirements.txt | Python dependencies |
| test_*.csv | Functional and input-validation test datasets |

## Installation and Setup

### Prerequisites

- Python 3
- pip
- Internet connectivity
- Git, if cloning the repository

### Step 1: Clone the Repository

```bash
git clone https://github.com/PranjaliMandavi/VulnPrior.git
cd VulnPrior
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Launch the Application

```bash
python -m streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal, typically:

```text
http://localhost:8501
```

## Usage

1. Launch the Streamlit application.
2. Open the vulnerability inventory import section.
3. Upload a CSV file or select the sample vulnerability inventory.
4. Review the imported records.
5. Click Run Risk Assessment.
6. Wait for vulnerability intelligence enrichment.
7. Review the security overview dashboard.
8. Identify remediation priorities.
9. Investigate findings with incomplete intelligence.

## Testing and Validation

The application was tested using controlled sample inventories and different input scenarios.

### Test 1: Mixed-Risk Vulnerability Assessment

Dataset: `test_mixed_risk.csv`

The dataset contained five vulnerability records with different asset criticality and exposure characteristics.

Observed results:

| Metric | Result |
|---|---:|
| Total findings | 5 |
| Critical priority | 4 |
| High priority | 0 |
| Medium priority | 1 |
| Known exploited | 4 |
| Affected assets | 5 |

The assessment successfully enriched and classified the sample vulnerability records.

### Test 2: Invalid CVE Identifier

Dataset: `test_invalid_input.csv`

Objective:

Verify that the application identifies incorrectly formatted CVE identifiers.

Observed result:

The application displayed the following validation message:

```text
Invalid CVE identifier.
```

This demonstrates that malformed CVE input was detected.

### Test 3: Missing Vulnerability Intelligence

Dataset: `test_missing_intelligence.csv`

Test identifier:

```text
CVE-2099-999999
```

A syntactically valid but deliberately nonexistent CVE identifier was used to test missing intelligence handling.

Observed result:

```text
1 findings contain incomplete intelligence.
Analyst review is required.
```

The application flagged the record for analyst review rather than presenting it as a confirmed low-risk vulnerability.

### Test 4: Asset Context Comparison

Dataset: `test_asset_context.csv`

Purpose:

Evaluate how differences in asset criticality and internet exposure influence contextual vulnerability prioritization.

This dataset is included for reproducing the asset-context assessment.

### Testing Summary

| Test Scenario | Status |
|---|---|
| Mixed-risk inventory | Executed successfully |
| Invalid CVE identifier | Validation message observed |
| Missing intelligence | Analyst review warning observed |
| Asset context comparison | Test dataset included |

The recorded assessment results represent a development testing snapshot. Live vulnerability intelligence may change over time.

## Security Considerations

- User input validation is performed before assessment.
- Missing intelligence is flagged for analyst review.
- Public vulnerability intelligence sources are used.
- Python virtual environments and cache files are excluded from version control.
- Sensitive organizational asset inventories should not be uploaded to public repositories.
- External API responses should be treated as untrusted input.
- Remediation decisions should be reviewed by a qualified security analyst.

## Limitations

- VulnPrior is a prioritization tool, not an active vulnerability scanner.
- The application depends on the quality of the supplied vulnerability inventory.
- External intelligence sources require internet connectivity.
- API availability and rate limits may affect assessment performance.
- EPSS scores and KEV catalog membership may change over time.
- The risk model is heuristic and has not been validated against enterprise incident datasets.
- The application does not independently verify whether supplied assets are actually vulnerable.
- Known exploitation status does not prove that exploitation has occurred within the user's organization.
- Asset criticality and internet exposure are supplied by the user.

## Future Enhancements

- Integration with vulnerability scanners such as Nessus and OpenVAS.
- Automated vulnerability inventory synchronization.
- Persistent assessment history.
- Scheduled threat intelligence refresh.
- Remediation tracking.
- Risk model calibration using historical security data.
- Role-based access control.
- Integration with ticketing and security orchestration platforms.
- Automated regression testing.
- Containerized deployment.

These enhancements are proposed future improvements, not currently claimed functionality.

## Cybersecurity Applications

VulnPrior demonstrates concepts relevant to:

- Vulnerability Management
- Exposure Management
- Threat Intelligence
- Security Operations
- Risk-Based Remediation
- Security Automation
- Cybersecurity Risk Assessment

## Learning Outcomes

Through the development of this project, I gained practical experience in:

- Integrating cybersecurity intelligence APIs.
- Understanding CVSS, EPSS and CISA KEV.
- Differentiating technical severity from contextual risk.
- Designing vulnerability prioritization logic.
- Processing structured security datasets.
- Building interactive security dashboards.
- Handling invalid inputs and unavailable intelligence.
- Testing and documenting cybersecurity applications.

## References

- [National Vulnerability Database](https://nvd.nist.gov/)
- [NVD Vulnerability API Documentation](https://nvd.nist.gov/developers/vulnerabilities)
- [FIRST EPSS](https://www.first.org/epss/)
- [FIRST CVSS](https://www.first.org/cvss/)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

## Author

**Pranjali Mandavi**

Cybersecurity Project Portfolio

[GitHub Profile](https://github.com/PranjaliMandavi)

---

Developed as a cybersecurity learning project demonstrating threat intelligence integration, vulnerability management and contextual remediation prioritization.
