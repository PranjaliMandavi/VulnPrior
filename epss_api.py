
import requests

EPSS_URL = "https://api.first.org/data/v1/epss"


def get_epss_data(cve_id):
    try:
        response = requests.get(
            EPSS_URL,
            params={"cve": cve_id},
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        records = data.get("data", [])

        if not records:
            return {"error": "EPSS data not available"}

        record = records[0]

        epss_score = float(record["epss"])
        percentile = float(record["percentile"])

        return {
            "cve_id": cve_id,
            "epss_score": epss_score,
            "exploitation_probability": round(
                epss_score * 100, 2
            ),
            "percentile": round(percentile * 100, 2),
            "date": record.get("date")
        }

    except (requests.RequestException, ValueError,
            KeyError) as e:
        return {"error": str(e)}


if __name__ == "__main__":
    result = get_epss_data("CVE-2021-44228")

    for key, value in result.items():
        print(f"{key}: {value}")
