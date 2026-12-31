# Similarweb API: website traffic, rank and keywords as JSON

Get the public Similarweb numbers of any website as JSON with one API key: monthly visits, global rank, traffic sources, top countries, top keywords and similar sites. Every example below is a command you can copy.

[Get a free API key](https://scrappa.co/register?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) · [Documentation](https://scrappa.co/apis/similarweb-api?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) · [Pricing](https://scrappa.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api)

> Unofficial. This project is not affiliated with, endorsed by or sponsored by Similarweb. It returns public data only: no login, no private accounts.

## Quick start

1. [Sign up](https://scrappa.co/register?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) and verify your email. You get 500 free requests every month, no card needed.
2. Copy your key from the dashboard.
3. Set it once in your shell, then copy any command below:

```bash
export SCRAPPA_API_KEY="YOUR_API_KEY"
```

The two scripts of this guide are also files. The Python script needs `pip install requests`, the Node script needs no package:

```bash
python examples/example.py
node examples/example.mjs
```

## 1. Get the traffic of a website

```bash
curl -G "https://scrappa.co/api/similarweb" \
  -H "X-API-KEY: $SCRAPPA_API_KEY" \
  --data-urlencode "domain=github.com"
```

Shortened response from December 2026. The newest month is November:

```json
{
  "domain": "github.com",
  "global_rank": { "Rank": 40 },
  "engagement": {
    "visits": "744024923",
    "bounce_rate": "0.3597421150331945",
    "page_per_visit": "5.669629975926115",
    "month": "11",
    "year": "2026"
  },
  "estimated_monthly_visits": { "2026-09-01": 645466516, "2026-10-01": 745628929, "2026-11-01": 744024923 },
  "traffic_sources": { "direct": 0.5213, "search": 0.2432, "referrals": 0.0935, "gen_ai": 0.0229 },
  "top_countries": [ { "country_code": "US", "share": 0.1836 } ],
  "top_keywords": [ { "keyword": "github", "volume": 11757220 } ]
}
```

`traffic_sources` are shares from 0 to 1. `gen_ai` is the share of visits from assistants such as ChatGPT.

## 2. Find similar websites

```bash
curl -G "https://scrappa.co/api/similarweb/overview-plus" \
  -H "X-API-KEY: $SCRAPPA_API_KEY" \
  --data-urlencode "domain=github.com"
```

`similar_sites` lists up to 20 competitors with their visits and an `affinity` score.

## 3. List the top websites of a country

```bash
curl -G "https://scrappa.co/api/similarweb/top-websites" \
  -H "X-API-KEY: $SCRAPPA_API_KEY" \
  --data-urlencode "country=DE" \
  --data-urlencode "category=e-commerce-and-shopping/marketplace"
```

Leave out `country` for the worldwide list and `category` for all kinds of websites. Each of these lists has up to 50 websites. A country together with a category gives the top 5, because Similarweb publishes no more.

## 4. Check many domains

You pay one credit for each domain that has data. For up to 1,000 domains in one job, use the [batch endpoint](https://scrappa.co/docs/similarweb-api/similarweb_batch?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api).

## Python: compare competitors

```python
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
```

## Node: monthly visits

```js
// Node 18 or newer
const params = new URLSearchParams({ domain: 'github.com' });
const response = await fetch(`https://scrappa.co/api/similarweb?${params}`, {
  headers: { 'X-API-KEY': process.env.SCRAPPA_API_KEY },
});
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const data = await response.json();
console.log(data.estimated_monthly_visits);
```

## Endpoints in this guide

| Endpoint | What it returns | Credits |
|---|---|---|
| [`GET /api/similarweb`](https://scrappa.co/docs/similarweb-api/similarweb?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) | Traffic, rank, sources, countries and keywords | 1 |
| [`GET /api/similarweb/overview-plus`](https://scrappa.co/docs/similarweb-api/similarweb_overview_plus?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) | Overview with similar sites and top websites | 1 |
| [`GET /api/similarweb/top-websites`](https://scrappa.co/docs/similarweb-api/similarweb_top_websites?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api) | Ranking by country and category | 1 |

## Parameters

| Endpoint | Parameter | Required | Meaning |
|---|---|---|---|
| `/similarweb` | `domain` | yes | For example `github.com`. `https://` and `www` are removed for you |
| `/similarweb/overview-plus` | `domain` | yes | Same as above |
| `/similarweb/top-websites` | `country` | no | Two letters, for example `DE` |
| `/similarweb/top-websites` | `category` | no | `main/sub`, see the docs for the full list |

## Price

500 requests per month are free. After that you buy credits once, there is no subscription: from $10 for 33,000 credits ($0.30 per 1,000) down to $0.20 per 1,000 in the largest pack, excluding VAT. Purchased credits last 12 months. Failed requests are free. See [pricing](https://scrappa.co/pricing?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api).

## Errors

| Status | Meaning | What to do |
|---|---|---|
| 401 | The key is wrong | Check the `X-API-KEY` header. In Node, also check that `SCRAPPA_API_KEY` is set |
| 402 | The key is missing | Send the `X-API-KEY` header. Check that `SCRAPPA_API_KEY` is set in your shell |
| 403 | No credits left, or your email is not verified | Read `error` in the response. Verify your email, wait for the next month or buy a pack |
| 422 | A parameter is not valid | Read `message` and `errors` in the response |
| 429 | The source limited the request for a moment | Wait a few seconds, or as long as `Retry-After` says, then retry |
| 503 | The source did not answer | Retry after a few seconds. You are not charged |

## FAQ

**Is this the official Similarweb API?**

No. The official API is part of a Similarweb contract and has more history and detail. This one returns the numbers that Similarweb shows in public.

**How exact are the numbers?**

They are estimates by Similarweb. Small websites can have empty fields, and very small ones answer 404. You do not pay for a 404.

**How often do they change?**

Similarweb publishes traffic once a month. `month` and `year` in the response say which month you see.

**Why are some numbers text?**

`visits` and `bounce_rate` arrive as text, like in the source. Convert them as in the Python example.

## More

- [Try the endpoints in the browser](https://scrappa.co/docs/playground?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api)
- [Use them in Claude, Cursor or ChatGPT with the MCP server](https://scrappa.co/docs/mcp-integration?utm_source=github&utm_medium=repo&utm_campaign=similarweb-api)
- [Ready workflows for AI agents](https://github.com/Scrappa-co/market-research-skills): traffic, ads, reviews and local businesses as finished reports
- Something is missing or broken? [Open an issue](https://github.com/Scrappa-co/similarweb-api/issues).

## License

The code in this repository is MIT licensed. The data belongs to its respective owners.
