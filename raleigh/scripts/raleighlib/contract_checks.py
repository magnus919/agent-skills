"""Bounded live checks of public operations and caller-visible response shapes."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo

from raleighlib import (
    arcgis,
    city_gis,
    civic,
    development,
    fire,
    fire_protection,
    geocode,
    imagery,
    incidents,
    meetings,
    police,
    public_safety_stats,
    transit,
)

CITY_HALL = "222 W Hargett St, Raleigh"
CITY_HALL_POINT = (-78.6427, 35.7795)
CITY_HALL_BBOX = (-78.643, 35.779, -78.642, 35.780)
ORTHO = "https://maps.raleighnc.gov/images/rest/services/Orthos2025/ImageServer"
DOG_PARKS = (
    "https://services.arcgis.com/v400IkDOw1ad7Yad/arcgis/rest/services/"
    "DogParkLocations_Existing_PUBLIC/FeatureServer/0"
)
PUBLIC_PERMIT = "BLDNR-009249-2022"


class ShapeError(ValueError):
    """A required public response shape or known exemplar is missing."""


class StaleDataError(ValueError):
    """A feed's published timestamp or service window is unusable."""


@dataclass(frozen=True)
class Check:
    target: str
    provider: str
    interface: str
    expected: str
    observe: Callable[[], dict[str, Any]]
    extended: bool = False


def _rows(rows: Any, fields: set[str], *, allow_empty: bool = False) -> dict[str, Any]:
    if not isinstance(rows, list) or (not allow_empty and not rows):
        raise ShapeError("Expected a list with the advertised public record shape")
    if any(not isinstance(row, dict) or not fields <= row.keys() for row in rows):
        raise ShapeError("A public result was missing required fields")
    return {"count": len(rows), **({"failure_class": "empty_but_valid"} if not rows else {})}


def local_date() -> date:
    return datetime.now(ZoneInfo("America/New_York")).date()


def check_static_service_window(feed: dict[str, list[dict[str, str]]]) -> None:
    """Require a current or near-future service day in a newly fetched archive."""
    today = local_date()
    for offset in range(8):
        day = (today + timedelta(days=offset)).strftime("%Y%m%d")
        if transit._service_ids_for_date(feed, day):
            return
    raise StaleDataError("Static transit archive has no scheduled service in the next seven days")


def _realtime(kind: str, entity_key: str) -> dict[str, Any]:
    feed = transit.fetch_realtime(kind)
    header = feed.get("header") or {}
    timestamp = header.get("timestamp")
    if type(timestamp) is not int or not header.get("gtfs_realtime_version"):
        raise ShapeError("Realtime feed header omitted its version or timestamp")
    age = datetime.now(timezone.utc).timestamp() - timestamp
    if not -60 <= age <= 300:
        raise StaleDataError("Realtime feed timestamp is outside the five-minute tolerance")
    result = _rows(feed.get("entity", []), {"id", entity_key}, allow_empty=True)
    return {**result, "feed_timestamp": timestamp, "age_seconds": round(age)}


def _city_layer() -> dict[str, Any]:
    root = city_gis.list_services()
    if not any(entry["id"] == "Addresses/MapServer" for entry in root["services"]):
        raise ShapeError("The City directory omitted the Addresses service")
    parks = city_gis.list_layers("Parks/Greenway/MapServer")
    trails = [row for row in parks["layers"] if row["name"] == "Raleigh Greenway Trails"]
    if len(trails) != 1:
        raise ShapeError("The City directory did not identify one Raleigh Greenway Trails layer")
    return _rows(arcgis.query_all_pages(trails[0]["url"], max_records=1), {"attributes", "geometry"})


def _reverse_geocode() -> dict[str, Any]:
    result = geocode.reverse_geocode(CITY_HALL_POINT[1], CITY_HALL_POINT[0])
    if not isinstance(result.get("address"), dict) or not isinstance(result.get("location"), dict):
        raise ShapeError("Reverse locator omitted its address or location")
    return {"count": 1}


def _historical_meeting() -> dict[str, Any]:
    rows = meetings.list_meetings(year=local_date().year, body="City Council", limit=1)
    if not rows and local_date().month == 1:
        rows = meetings.list_meetings(year=local_date().year - 1, body="City Council", limit=1)
    return _rows(rows, {"id", "title", "date"})


def _meeting_documents() -> dict[str, Any]:
    detail = meetings.meeting_detail("c496d370-aee6-41a4-bae1-b778160eceb7")
    if not detail.get("agenda") or not detail.get("minutes"):
        raise ShapeError("Known public meeting omitted its published agenda or minutes links")
    return {"count": 2}


def _guest_permit() -> dict[str, Any]:
    result = development.public_search("permit", query=PUBLIC_PERMIT, limit=1)
    rows = result["results"]
    if result["total"] != 1 or len(rows) != 1 or rows[0].get("RecordNumber") != PUBLIC_PERMIT:
        raise ShapeError("Guest permit search did not identify the known permit")
    return _rows(rows, {"RecordId", "RecordNumber"})


def _published(agency: str) -> dict[str, Any]:
    result = public_safety_stats.statistics(agency, year=local_date().year - 1)
    if result.get("classification") != "official_published_statistics":
        raise ShapeError("Published statistics omitted their source classification")
    return _rows(result["datasets"] + result["reports"], {"year"})


def _fire_reports() -> dict[str, Any]:
    report_date = (local_date() - timedelta(days=4)).isoformat()
    return _rows(fire.query_reports(report_date=report_date)["reports"], {"incident_number"}, allow_empty=True)


def _wake_mar() -> dict[str, Any]:
    match = fire_protection.resolve_csaid_from_address(CITY_HALL)
    result = fire_protection.query_fire_protection(match["csaid"])
    if not result.get("stations") or "hydrant_distance" not in result:
        raise ShapeError("Fire protection results omitted station or hydrant-distance data")
    return {"count": len(result["stations"])}


def _active_incidents() -> dict[str, Any]:
    result = incidents.fetch_active(limit=1, use_cache=False)
    if any("schema drift" in warning for warning in result["warnings"]):
        raise ShapeError("The active incident feed included invalid records")
    return _rows(result["incidents"], {"jurisdiction", "problem"}, allow_empty=True)


def _batch_geocode() -> dict[str, Any]:
    rows = geocode.geocode_addresses([{"OBJECTID": 1, "SingleLine": CITY_HALL}])
    if len(rows) != 1 or rows[0].get("status") != "matched":
        raise ShapeError("Batch locator did not resolve the single public address")
    return {"count": 1}


def _permit_detail_and_inspections() -> dict[str, Any]:
    result = development.permit_detail(PUBLIC_PERMIT)
    if result.get("PermitNumber") != PUBLIC_PERMIT:
        raise ShapeError("Guest permit detail did not return the requested permit")
    rows = development.inspections_for_record(PUBLIC_PERMIT, limit=2)
    return _rows(rows, {"InspectionId", "InspectionStatus"})


CHECKS = (
    Check("hub-feature-query", "City of Raleigh", "ArcGIS REST", "Dog parks return attributes",
          lambda: _rows(arcgis.query_all_pages(DOG_PARKS, return_geometry=False, max_records=1), {"attributes"})),
    Check("city-gis-layer-query", "City of Raleigh", "ArcGIS REST", "Directory lookup resolves a queryable public layer", _city_layer),
    Check("locator-reverse", "City of Raleigh", "ArcGIS locator", "Public point returns an address and location", _reverse_geocode),
    Check("locator-suggest", "City of Raleigh", "ArcGIS locator", "Public address prefix yields a suggestion",
          lambda: _rows(geocode.suggest("222 W Hargett", max_suggestions=1), {"text", "magicKey"})),
    Check("imagery-identify", "City of Raleigh", "ArcGIS ImageServer", "Known orthophoto supports pixel identification",
          lambda: {"has_value": imagery.identify(ORTHO, CITY_HALL_POINT).get("value") is not None}),
    Check("realtime-vehicles", "GoRaleigh", "GTFS-Realtime", "Fresh header and vehicle entity shape",
          lambda: _realtime("vehicles", "vehicle")),
    Check("realtime-trips", "GoRaleigh", "GTFS-Realtime", "Fresh header and trip update entity shape",
          lambda: _realtime("trips", "trip_update")),
    Check("realtime-alerts", "GoRaleigh", "GTFS-Realtime", "Fresh header and alert entity shape",
          lambda: _realtime("alerts", "alert")),
    Check("development-permit-search", "City of Raleigh / Tyler", "guest application endpoint",
          "Search finds a known public permit", _guest_permit),
    Check("civic-news", "City of Raleigh", "Drupal JSON:API", "A published news resource is normalized",
          lambda: _rows(civic.fetch_news(limit=1), {"id", "title", "url"})),
    Check("historical-meetings", "City of Raleigh / eSCRIBE", "guest application endpoint",
          "A known meeting body returns a populated listing", _historical_meeting),
    Check("police-srs", "Raleigh Police Department", "ArcGIS REST", "A historical SRS feature is normalized",
          lambda: _rows(police.query_incidents("srs", limit=1)["features"], {"properties"})),
    Check("police-previous-day", "Raleigh Police Department", "ArcGIS REST",
          "Previous-day layer returns a valid feature envelope",
          lambda: _rows(police.query_incidents("previous-day", limit=1)["features"], {"properties"}, allow_empty=True)),
    Check("fire-history", "Raleigh Fire Department", "ArcGIS REST", "Full history contains a normalized feature",
          lambda: _rows(fire.query_incidents("full-history", limit=1)["features"], {"properties"})),
    Check("fire-past-month", "Raleigh Fire Department", "ArcGIS REST", "Past month contains a normalized feature",
          lambda: _rows(fire.query_incidents("past-month", limit=1)["features"], {"properties"})),
    Check("fire-report-fields", "Raleigh Fire Department", "ArcGIS REST", "Rolling report fields match the adapter", _fire_reports),
    Check("published-police", "Raleigh Police Department", "City publication",
          "A prior calendar year has official published material", lambda: _published("police")),
    Check("published-fire", "Raleigh Fire Department", "City publication",
          "A prior calendar year has official published material", lambda: _published("fire")),
    Check("wake-mar", "Wake County", "ArcGIS REST", "Public address returns fire protection metadata", _wake_mar),
    Check("active-incidents", "Raleigh-Wake ECC", "guest application endpoint",
          "Feed envelope and public row shape are valid", _active_incidents),
    Check("locator-batch", "City of Raleigh", "ArcGIS locator", "One public address matches in a batch", _batch_geocode, True),
    Check("imagery-export", "City of Raleigh", "ArcGIS ImageServer", "Small export returns validated image bytes",
          lambda: {"bytes": len(imagery.export_image(ORTHO, CITY_HALL_BBOX, (64, 64), format_="png"))}, True),
    Check("imagery-statistics", "City of Raleigh", "ArcGIS ImageServer", "Small extent contains statistics and histograms",
          lambda: {"has_values": {"statistics", "histograms"} <= imagery.compute_statistics(ORTHO, CITY_HALL_BBOX).keys()}, True),
    Check("meeting-document-links", "City of Raleigh / eSCRIBE", "guest application endpoint",
          "A public meeting detail contains its agenda and minutes URLs", _meeting_documents, True),
    Check("permit-detail-inspections", "City of Raleigh / Tyler", "guest application endpoint",
          "Known public permit detail and its inspections are available", _permit_detail_and_inspections, True),
)
