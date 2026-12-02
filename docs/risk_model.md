# VulnPrior — Risk Scoring Methodology

## 1. Overview

VulnPrior implements a context-aware vulnerability prioritization model that combines technical severity, exploitation probability, known exploitation status, asset criticality and internet exposure.

The objective is to support remediation decisions rather than prioritize vulnerabilities solely on their CVSS scores.

The scoring logic is implemented in `risk_engine.py`.

## 2. Risk Factors and Weights

| Risk Factor | Input Range | Weight |
|---|---|---:|
| CVSS Base Score | 0–10 | 30% |
| EPSS Probability | 0–1 | 25% |
| CISA KEV Status | Boolean | 25% |
| Asset Criticality | 1–5 | 15% |
| Internet Exposure | Yes/No | 5% |
| **Total** | | **100%** |

### CVSS — Technical Severity

Measures the technical severity of a vulnerability using information retrieved from the National Vulnerability Database (NVD).

### EPSS — Exploitation Probability

Represents the estimated probability that a vulnerability will be exploited in the wild within the next 30 days.

EPSS intelligence is retrieved from FIRST.

### CISA KEV — Known Exploitation

Indicates whether a vulnerability appears in the CISA Known Exploited Vulnerabilities catalog.

- Listed: 1
- Not listed: 0

### Asset Criticality — Business Context

Represents the organizational importance of the affected asset.

The following scale provides suggested interpretation for the user-supplied criticality value:

| Value | Asset Criticality |
|---|---|
| 1 | Very Low |
| 2 | Low |
| 3 | Moderate |
| 4 | High |
| 5 | Mission Critical |

### Internet Exposure

Represents whether the affected asset is identified as internet-facing in the supplied inventory.

- Yes: 1
- No: 0

## 3. Risk Score Formula

```text
Risk Score =
    (CVSS / 10) × 30
  + EPSS × 25
  + KEV × 25
  + (Asset Criticality / 5) × 15
  + Internet Exposure × 5
```

The maximum possible risk score is 100.

The minimum score for valid, complete inputs is 3 because asset criticality has a minimum value of 1.

The calculated score is rounded to four decimal places when returned by the risk engine.

The resulting score is a custom prioritization index, not an exploitation probability.

## 4. Priority Classification

| Risk Score | Priority | Recommended Remediation SLA |
|---|---|---|
| 80–100 | P1 - Critical | 24 hours |
| 60 to below 80 | P2 - High | 7 days |
| 40 to below 60 | P3 - Medium | 30 days |
| Below 40 | P4 - Low | 90 days |
| Incomplete intelligence | Manual Review | Pending assessment |

These remediation SLAs are project-defined recommendations and are not mandatory regulatory deadlines.

## 5. Rule-Based Priority Override

A vulnerability is automatically classified as P1 - Critical when both conditions are satisfied:

- The vulnerability is listed in CISA KEV.
- The affected asset is internet-facing.

```python
if kev and exposure:
    priority = "P1 - Critical"
    sla = "24 hours"
    reason = "Known exploitation and internet exposure"
```

This override applies regardless of the calculated numerical score, provided the required intelligence is complete.

The override changes the priority and remediation SLA without modifying the numerical risk score.

## 6. Missing Intelligence Handling

Missing vulnerability intelligence must not be interpreted as zero risk.

If CVSS, EPSS or KEV status is unavailable, the engine returns:

```text
Risk Score: None
Priority: Manual Review
SLA: Pending assessment
Reason: Incomplete vulnerability intelligence
```

This prevents vulnerabilities with incomplete intelligence from being automatically classified as low risk.

A confirmed absence from the KEV catalog is different from an unavailable KEV assessment.

## 7. Worked Example — CVE-2021-44228

The following example uses the Log4Shell vulnerability and the sample asset context used during development.

### Input

| Factor | Value |
|---|---:|
| CVSS | 10.0 |
| EPSS | 0.99999 |
| KEV | True |
| Asset Criticality | 5 |
| Internet Facing | Yes |

### Calculation

```text
CVSS contribution        = (10 / 10) × 30
                         = 30

EPSS contribution        = 0.99999 × 25
                         = 24.99975

KEV contribution         = 1 × 25
                         = 25

Asset contribution       = (5 / 5) × 15
                         = 15

Exposure contribution    = 1 × 5
                         = 5

Total                    = 99.99975
```

### Result

```text
Risk Score: 99.9998
Priority: P1 - Critical
SLA: 24 hours
Reason: Known exploitation and internet exposure
```

The EPSS value is a development-time observation and may change as FIRST updates its intelligence.

## 8. Impact of Asset Context

Consider the same hypothetical vulnerability deployed on two different assets.

| Factor | Asset A | Asset B |
|---|---:|---:|
| CVSS | 8.0 | 8.0 |
| EPSS | 0.20 | 0.20 |
| KEV | False | False |
| Asset Criticality | 5 | 2 |
| Internet Facing | Yes | No |
| Risk Score | 49 | 35 |
| Priority | P3 - Medium | P4 - Low |
| SLA | 30 days | 90 days |

Although both assets contain the same vulnerability, their remediation priorities differ because of their business criticality and exposure.

This demonstrates why vulnerability severity alone is insufficient for contextual prioritization.

## 9. Input Validation

The risk engine validates the following numerical ranges:

- CVSS: 0–10
- EPSS: 0–1
- Asset Criticality: 1–5

Invalid numerical ranges raise a `ValueError`.

The engine normalizes internet exposure by stripping whitespace and converting the supplied value to lowercase before comparing it with `yes`.

The risk engine expects a Boolean KEV value and appropriately validated inventory inputs.

## 10. Design Rationale

The model assigns:

- 30% to technical severity.
- 50% collectively to exploitation probability and known exploitation.
- 20% collectively to organizational asset context and internet exposure.

This design emphasizes both vulnerability severity and threat intelligence while incorporating organizational context.

The weights, priority thresholds and remediation SLAs are manually defined design choices for this prototype. They have not been statistically calibrated against enterprise incident data.

## 11. Limitations

- The scoring model is heuristic rather than statistically validated.
- Risk weights and thresholds are not dynamically calibrated.
- CVSS, EPSS and KEV may contain overlapping risk signals.
- Asset criticality depends on user-supplied information.
- Internet exposure is represented as a binary value.
- The engine does not independently verify whether an asset is vulnerable.
- Compensating security controls are not incorporated.
- Internal attack paths and lateral movement opportunities are not modeled.
- The engine assumes properly typed Boolean KEV inputs.
- Threat intelligence availability and freshness depend on external data sources.

## 12. Future Improvements

- Configurable organizational risk weights.
- Integration with vulnerability scanner exports.
- Automated asset discovery and exposure verification.
- Compensating control assessment.
- Historical risk tracking.
- Automated unit testing and scoring-model calibration.
- Organization-specific remediation policies.

## 13. References

- NIST National Vulnerability Database: https://nvd.nist.gov/
- FIRST CVSS: https://www.first.org/cvss/
- FIRST EPSS: https://www.first.org/epss/
- CISA KEV Catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
