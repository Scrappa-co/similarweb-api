import os
import requests

API = "https://scrappa.co/api"
HEADERS = {"X-API-KEY": os.environ["SCRAPPA_API_KEY"]}


def get(path, **params):
    response = requests.get(API + path, headers=HEADERS, params=params, timeout=60)
    response.raise_for_status()
    return response.json()


domains = ["github.com", "gitlab.com", "bitbucket.org"]

for domain in domains:
    try:
        data = get("/similarweb", domain=domain)
    except requests.HTTPError as error:
        if error.response.status_code == 404:
            print(f"{domain:15} no data")
            continue
        raise
    visits = int(float(data["engagement"]["visits"] or 0))
    if not visits:
        print(f"{domain:15} no visits published")
        continue
    ai_share = data["traffic_sources"].get("gen_ai") or 0
    print(f"{domain:15} {visits:>14,} visits  {ai_share:.1%} from AI assistants")
