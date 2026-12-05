# Permit and Development Portal Reference

The City of Raleigh provides a guest-public self-service portal for permit,
plan, inspection, code case, request, license, and project searches. The adapter
discovers which of these record types are currently advertised by the runtime
criteria response and fails explicitly on incompatible criteria or result schemas.

## Base URL

```text
https://raleighnc-energovpub.tylerhost.net/apps/selfservice
```

The public entry point redirects from:

```text
https://permitportal.raleighnc.gov/
```

## Guest Endpoints

The adapter uses only the following guest-visible read-only endpoints:

- `/api/energov/search/criteria`
- `POST /api/energov/search/search`
- `GET /api/energov/permits/{permit-uuid}`
- `POST /api/energov/entity/inspections/search/search`

The two POST operations are guest-public searches. The shared HTTP policy
allowlists their exact paths and rejects other non-GET requests.

## Notes

- These endpoints are part of the public Tyler EnerGov Citizen Self Service application, not a documented open-data contract.
- The adapter is isolated from ArcGIS commands so upstream changes do not break dataset queries.
- No authenticated, write, payment, or private-contact endpoint is called.
- Output is limited to fields visible to an unauthenticated visitor.
- Set `RALEIGH_DISABLE_DEVELOPMENT=1` to disable this isolated adapter if the
  upstream guest contract changes, without disabling other Raleigh commands.


## Search results and inspections

`development search` supports the guest criteria `permit`, `plan`,
`inspection`, `code-case`, `request`, `license`, and `project`. Use a
bounded page size and the 1-based page number. The returned `total` is the
portal's reported search total. The `results` array is the current page,
and the portal may adjust the search data between requests.

```sh
raleigh development search permit --limit 5 --page 2 --json
raleigh development search permit --query BLDNR-009249-2022 --limit 1 --json
raleigh development permit BLDNR-009249-2022 --json
raleigh development inspections --record BLDNR-009249-2022 --limit 2 --json
```

The inspection result covers the permit and page requested. A failed portal
response indicates unavailable guest inspection output for that request.
An empty, successful response is a separate case.

## City planning and document indexes

| Need | City source |
| --- | --- |
| Permits, certificates of occupancy or completeness, building inspections, and zoning or code violations | Use the City’s [Development Records](https://raleighnc.gov/development-records) guide and the Permit and Development Portal. Document availability varies by permit age and type. |
| Administrative Site Review (ASR), Recorded Maps/Plat (RCMP), and Subdivision (SUB) cases started from January 1, 2025 | Search the [Permit and Development Portal](https://permitportal.raleighnc.gov/) by case number, name, or address. |
| Older ASR, RCMP, or SUB cases | Open the [Development Approvals](https://raleighnc.gov/planning/services/development-approvals) archive and check the permit portal for updates. |
| Active planning cases, including rezoning, annexation, board actions, and text changes | Use [Current Development Activity](https://raleighnc.gov/planning/services/current-development-activity). |
| Finalized rezoning, Certificates of Appropriateness, adopted text changes and plans, or unavailable documents | Follow the topic links and public records route in [Development Records](https://raleighnc.gov/development-records). |

The CLI returns bounded guest record metadata. Use City indexes or the permit
portal to read available associated documents and certificates. The public
records request route applies when the City directs users there.
