# Raleigh public source guide

Use the source that owns the subject and the requested record. The
[City GIS and Open Data guide](https://raleighnc.gov/apps-maps-and-open-data/services/gis-and-open-data)
describes the Raleigh Hub catalog and API access for selected datasets.
[Online Mapping Applications](https://raleighnc.gov/apps-maps-and-open-data/services/online-mapping-applications)
indexes additional City and City/Wake County tools.

| Need | Source and use |
| --- | --- |
| Council or police district, recreation district, drainage basin, floodplain, or ordinary collection route by address | Use [MyRaleigh Services](https://raleighnc.gov/ask-raleigh-fix-report-request/services/find-your-services) for an address inside Raleigh. A Raleigh mailing address alone does not establish City service eligibility. |
| Parcel and property context around Raleigh and across Wake County | Use [iMAPS](https://raleighnc.gov/apps-maps-and-open-data/services/online-mapping-applications), the joint City and Wake County mapping app. Confirm jurisdiction before interpreting service coverage. |
| Exact or holiday-adjusted garbage, recycling, or yard waste date | Use the City’s [Raleigh Reuse tool](https://raleighnc.gov/landfill-and-reuse/services/raleigh-reuse-web-tool-and-mobile-app). It publishes the address-specific calendar. |
| Published service requests | Query `Ask Raleigh Requests` in the Raleigh Hub. The [dataset metadata](https://www.arcgis.com/sharing/rest/content/items/9ce6bd1524bc445d9fe7c852ee73b4fb/info/metadata/metadata.xml?format=default&output=html) describes coverage, update frequency, and available statuses. |
| Budget figures or an official fiscal-year publication | Query `Adopted Expense Budget` in Hub for tabular data. Check [Budget and Management Services](https://raleighnc.gov/budget-and-management-services) for proposed and adopted editions, supplements, and dashboards. Report the fiscal year and edition. |
| Drinking-water quality or wastewater reporting | Use [Raleigh Water Reports](https://raleighnc.gov/water-and-sewer/services/raleigh-water-reports) for annual and monthly reports. Use the City’s monitored-watershed and drainage layers for geographic questions. |
| Published contracting and procurement opportunities | Use the City’s [Project Pipeline](https://raleighnc.gov/doing-business/services/business-engagement-and-opportunities-program/project-pipeline) and follow the linked solicitation for scope, dates, and submission instructions. |
| Short-window fire incident summaries or official aggregate statistics | Query the rolling ArcGIS report layer through `fire reports --date` or `--incident-number`. Use `fire stats` or year/quarter `fire reports` for [official published figures](https://raleighnc.gov/fire/services/view-raleigh-fire-statistics). |
| Fire incident narrative, fire inspection report, property assessment, or other record unavailable in the public feeds | Follow [Fire Reports](https://raleighnc.gov/fire/services/fire-reports) to the City’s public-records request process. For building or permit inspections, use the [Development Records](https://raleighnc.gov/development-records) portal instead. |
| Food inspection scores | The Raleigh Hub provides the `Food Inspections` entry. The query is served by Wake County, whose coverage extends beyond Raleigh. |

MyRaleigh Services, Raleigh Reuse, iMAPS and departmental dashboards are
public application or publication routes. Use their public pages for these
workflows. The general City ArcGIS directory lists some folders that require
a token, including `Stormwater` and `Solid_Waste` during qualification.
This access applies to those directory folders. Public stormwater data and
solid waste resources are available through the links and the Hub catalog
above.

## Bounded examples

```sh
raleigh query "Ask Raleigh Requests" --limit 2 --no-geometry
raleigh query "Adopted Expense Budget" --limit 2 --no-geometry
raleigh query "Raleigh Parks" --limit 2
raleigh query "Raleigh Greenway Trails" --limit 2
raleigh query "Raleigh Zoning" --limit 2
raleigh query "Drainage Basins" --limit 2
raleigh query "Food Inspections" --where "SCORE < 70" --limit 2
```

Use `info` to check layer fields and provenance before filtering records.
City-published catalogs may include data supplied by Wake County or another
operator. Report the source that actually serves the records.
