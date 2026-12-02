
def calculate_risk(cvss, epss, kev,
                   asset_criticality, internet_facing):

    # Do not treat missing intelligence as zero risk.
    if cvss is None or epss is None or kev is None:
        return {
            "risk_score": None,
            "priority": "Manual Review",
            "sla": "Pending assessment",
            "reason": "Incomplete vulnerability intelligence"
        }

    if not (
        0 <= cvss <= 10
        and 0 <= epss <= 1
        and 1 <= asset_criticality <= 5
    ):
        raise ValueError("Invalid risk input")

    exposure = (
        1 if str(internet_facing).strip().lower()
        == "yes" else 0
    )

    kev_value = 1 if kev else 0

    score = (
        (cvss / 10) * 30
        + epss * 25
        + kev_value * 25
        + (asset_criticality / 5) * 15
        + exposure * 5
    )

    reason = "Weighted risk assessment"

    # Priority override for exposed KEV vulnerabilities
    if kev and exposure:
        priority = "P1 - Critical"
        sla = "24 hours"
        reason = "Known exploitation and internet exposure"

    elif score >= 80:
        priority = "P1 - Critical"
        sla = "24 hours"

    elif score >= 60:
        priority = "P2 - High"
        sla = "7 days"

    elif score >= 40:
        priority = "P3 - Medium"
        sla = "30 days"

    else:
        priority = "P4 - Low"
        sla = "90 days"

    return {
        "risk_score": round(score, 4),
        "priority": priority,
        "sla": sla,
        "reason": reason
    }


if __name__ == "__main__":

    result = calculate_risk(
        cvss=10.0,
        epss=0.99999,
        kev=True,
        asset_criticality=5,
        internet_facing="Yes"
    )

    for key, value in result.items():
        print(f"{key}: {value}")
