
import requests
from functools import lru_cache

KEV_URL = (
    "https://www.cisa.gov/sites/default/files/feeds/"
    "known_exploited_vulnerabilities.json"
)


@lru_cache(maxsize=1)
def load_kev_catalog():
    response = requests.get(KEV_URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    return {
        item["cveID"]: item
        for item in data["vulnerabilities"]
    }


def get_kev_data(cve_id):
    try:
        catalog = load_kev_catalog()
        vulnerability = catalog.get(cve_id.upper())

        if vulnerability is None:
            return {
                "cve_id": cve_id,
                "known_exploited": False,
                "date_added": None,
                "due_date": None,
                "ransomware_use": "Not available",
                "required_action": None
            }

        return {
            "cve_id": cve_id,
            "known_exploited": True,
            "vendor": vulnerability.get("vendorProject"),
            "product": vulnerability.get("product"),
            "vulnerability_name": vulnerability.get(
                "vulnerabilityName"
            ),
            "date_added": vulnerability.get("dateAdded"),
            "due_date": vulnerability.get("dueDate"),
            "ransomware_use": vulnerability.get(
                "knownRansomwareCampaignUse"
            ),
            "required_action": vulnerability.get(
                "requiredAction"
            )
        }

    except (requests.RequestException, ValueError,
            KeyError) as e:
        return {
            "cve_id": cve_id,
            "known_exploited": None,
            "error": str(e)
        }


if __name__ == "__main__":
    result = get_kev_data("CVE-2021-44228")

    for key, value in result.items():
        print(f"{key}: {value}")