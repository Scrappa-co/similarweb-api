// Node 18 or newer
const params = new URLSearchParams({ domain: 'github.com' });
const response = await fetch(`https://scrappa.co/api/similarweb?${params}`, {
  headers: { 'X-API-KEY': process.env.SCRAPPA_API_KEY },
});
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const data = await response.json();
console.log(data.estimated_monthly_visits);
