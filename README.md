# Etsy shop daily sales tracker: examples

Python and curl examples for the [Etsy Shop Daily Sales Tracker](https://apify.com/publicrecords/etsy-shop-velocity?utm_source=github&utm_medium=repo&utm_campaign=apify3&utm_content=etsy-shop-velocity) on Apify.

It returns **daily sales for Etsy shops**: total sales, sales per day, and 7-day and 28-day sales change, measured from each shop's public sales counter and dated. One row per shop.

**Disclosure:** I publish and maintain this Actor under the publicrecords account on Apify.

## What a row contains

| Field | Meaning |
|---|---|
| `shop`, `shop_url`, `title`, `headline`, `category` | Who the shop is (category is filled for a small share of shops) |
| `sales_count` | The shop's public lifetime sales counter |
| `sales_precision` | `exact` or `rounded`. Etsy rounds big counters, which can make changes empty |
| `as_of`, `snapshot_date` | The date the counter was read. Always check this |
| `sales_per_day`, `delta_last`, `delta_7d` | Measured change between reads. Empty when there are not enough reads yet |
| `history_days`, `read_interval_days` | How much history exists for the shop |
| `reviews_count`, `rating`, `admirers`, `listings_active` | Other public numbers on the shop |

## Price

Pay per event (Free plan, as of Dec 11, 2026; lower on paid plans): **$0.003 per shop row** and an Actor start fee of $0.0001 per GB (4 GB default, about $0.0004). Set `maxShops` to cap spend: 200 shops is about $0.60.

## Watch a few competitor shops (Python)

See `track_shops.py`.

```bash
pip install apify-client
export APIFY_TOKEN=your_token_here
python track_shops.py OrelCeramics Bestickend
```

## One request with curl

See `curl_example.sh`.

## Inputs

| Input | Meaning |
|---|---|
| `shops` | Shop names (the part after etsy.com/shop/) |
| `keywords` | Words matched against shop titles and headlines |
| `category` | Exact category label, e.g. `art & collectibles > fine art ceramics` |
| `minSales` | Only shops at or above this lifetime sales |
| `since` | Only shops whose counter changed since this date (YYYY-MM-DD) |
| `maxShops` | Cap on rows and cost (default 200) |

## Good to know

- Shops are measured from public counters, read every few days, not live.
- A shop with one read has total sales but no change figure yet.
- If you need Etsy search results (price, rank, ads, Bestseller badge) instead, use [Etsy Search Scraper](https://apify.com/publicrecords/etsy-search-scraper?utm_source=github&utm_medium=repo&utm_campaign=apify3&utm_content=etsy-search-scraper).

**Run it:** https://apify.com/publicrecords/etsy-shop-velocity?utm_source=github&utm_medium=repo&utm_campaign=apify3&utm_content=etsy-shop-velocity
