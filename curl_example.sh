#!/usr/bin/env bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/publicrecords~etsy-shop-velocity/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "content-type: application/json" \
  -d '{"shops": ["OrelCeramics", "Bestickend"], "maxShops": 2}'
