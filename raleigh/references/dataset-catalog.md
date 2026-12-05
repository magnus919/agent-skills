# Raleigh Open Data Dataset Catalog

The dataset catalog is now discovered live from the ArcGIS Hub Search API rather than maintained as a hardcoded list. Use the CLI to browse the current catalog:

```bash
raleigh catalog
raleigh search "parks"
raleigh categories
```

For the underlying API contract, see `api-reference.md`.

## Why Live Discovery

Hub collections such as `dataset`, `document`, and `appAndMap` expose the curated public catalog. Live discovery avoids stale endpoints and ensures the CLI reflects the current service inventory.

## Offline Resilience

The CLI caches the normalized catalog locally. Use `--refresh` to bypass the cache, or run `raleigh catalog-check` to validate a sample of canonical endpoints.


## City GIS REST directory

The City's [GIS directory](https://maps.raleighnc.gov/arcgis/rest/services)
also publishes services outside the Hub search catalog. Browse the root or one
folder and inspect a service before selecting a layer or table.

```sh
raleigh gis services --json
raleigh gis services --folder Parks
raleigh gis layers Parks/Greenway/MapServer
raleigh info Parks/Greenway/MapServer --city-service --layer 0
raleigh query Parks/Greenway/MapServer --city-service --layer 5 --limit 2
raleigh download Property/Property/MapServer --city-service --layer 3 --limit 2 -o books.csv
```

Use the service ID plus the numeric layer or table ID for repeatable selection.
A folder that requires an ArcGIS token reports `restricted`. Hub titles and
item IDs remain valid with the original command syntax.
