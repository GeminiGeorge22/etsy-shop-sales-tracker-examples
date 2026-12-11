import os, sys
from apify_client import ApifyClient

shops = sys.argv[1:] or ["OrelCeramics", "Bestickend"]
client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("publicrecords/etsy-shop-velocity").call(run_input={
    "shops": shops,
    "maxShops": len(shops),
})

rows = client.dataset(run["defaultDatasetId"]).list_items().items
print(f"{'shop':28} {'total sales':>12} {'per day':>8} {'7d change':>10}  as of")
for r in rows:
    print(f"{r['shop']:28} {r.get('sales_count') or 0:>12} "
          f"{r.get('sales_per_day') if r.get('sales_per_day') is not None else '-':>8} "
          f"{r.get('delta_7d') if r.get('delta_7d') is not None else '-':>10}  {r.get('as_of')}")
