const key = process.env.API_MARKET_KEY;
if (!key) throw new Error('Set API_MARKET_KEY (PAYG at https://api.market/store/logiover/dmarc-spf-dkim-bimi-email-security-audit-api)');
const domain = process.argv[2] || 'stripe.com';
const r = await fetch(`https://prod.api.market/api/v1/logiover/dmarc-spf-dkim-bimi-email-security-audit-api/audit?domain=${encodeURIComponent(domain)}`, {
  headers: { 'x-api-market-key': key },
});
console.log(JSON.stringify(await r.json(), null, 2));
