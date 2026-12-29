# DMARC, SPF & DKIM Email Security Auditor (Client Starter Kit)

Audit any domain's email authentication posture — **RFC 7489 DMARC**, **recursive RFC 7208 SPF 10-DNS-lookup count**, **multi-selector DKIM RSA/Ed25519 bit strength**, **BIMI**, and **MTA-STS** — in Python or Node.js.

- **Free browser DMARC & SPF Builder (zero signup):** [logiover.com/tools/dmarc-spf-record-generator/](https://logiover.com/tools/dmarc-spf-record-generator/)
- **Live Recursive API (Free BASIC tier / PAYG):** [logiover.com/apis/dmarc-spf-dkim-bimi-email-security-audit-api/](https://logiover.com/apis/dmarc-spf-dkim-bimi-email-security-audit-api/)
- **API.market (PAYG):** [api.market/store/logiover/dmarc-spf-dkim-bimi-email-security-audit-api](https://api.market/store/logiover/dmarc-spf-dkim-bimi-email-security-audit-api)
- **Official Python SDK:** `pip install logiover` ([PyPI](https://pypi.org/project/logiover/))

## Quickstart (Python)

```bash
pip install logiover
export RAPIDAPI_KEY="your_rapidapi_key"
python audit_domains.py stripe.com linear.app vercel.com
```

## Quickstart (Node.js)

```bash
export API_MARKET_KEY="your_api_market_key"
node audit_domains.mjs stripe.com
```

## License
MIT — 100% client-side wrapper.
