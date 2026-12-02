
import requests

NVD_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"


def get_nvd_data(cve_id):
    try:
        response = requests.get(
            NVD_URL,
            params={"cveId": cve_id},
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        vulnerabilities = data.get("vulnerabilities", [])

        if not vulnerabilities:
            return {"error": "CVE not found"}

        cve = vulnerabilities[0]["cve"]

        description = next(
            (d["value"] for d in cve["descriptions"]
             if d["lang"] == "en"),
            "Not available"
        )

        metrics = cve.get("metrics", {})

        cvss_score = None
        severity = "UNKNOWN"
        cvss_version = None

        for version in ["cvssMetricV31",
                        "cvssMetricV30",
                        "cvssMetricV40",
                        "cvssMetricV2"]:

            entries = metrics.get(version, [])

            if entries:
                metric = next(
                    (m for m in entries
                     if m.get("type") == "Primary"),
                    entries[0]
                )

                cvss = metric["cvssData"]
                cvss_score = cvss["baseScore"]
                severity = cvss.get(
                    "baseSeverity",
                    metric.get("baseSeverity", "UNKNOWN")
                )
                cvss_version = cvss.get("version")
                break

        return {
            "cve_id": cve_id,
            "description": description,
            "cvss_score": cvss_score,
            "severity": severity,
            "cvss_version": cvss_version
        }

    except requests.RequestException as e:
        return {"error": str(e)}


if __name__ == "__main__":
    result = get_nvd_data("CVE-2021-44228")

    for key, value in result.items():
        print(f"{key}: {value}")
