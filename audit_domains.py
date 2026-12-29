import os
import sys
from logiover import RapidApiClient

def main():
    key = os.environ.get("RAPIDAPI_KEY")
    if not key:
        raise SystemExit("Set RAPIDAPI_KEY first (free tier at https://logiover.com/apis/dmarc-spf-dkim-bimi-email-security-audit-api/)")
    domains = sys.argv[1:] or ["stripe.com", "github.com"]
    client = RapidApiClient(api_key=key)
    for dom in domains:
        res = client.call("dmarc-spf-dkim-bimi-email-security-audit-api", "/audit", {"domain": dom})
        d = res.get("data", {})
        print(f"{dom:24} score={d.get('security_score_0_100')} spf_lookups={d.get('spf', {}).get('dns_lookups')} dmarc={d.get('dmarc', {}).get('policy')}")

if __name__ == "__main__":
    main()
