"""Discover City of Raleigh ArcGIS services independently from the curated Hub."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import quote

from raleighlib import arcgis, core

ROOT = "https://maps.raleighnc.gov/arcgis/rest/services"
SERVICE_TYPES = frozenset({"FeatureServer", "MapServer"})
_DIRECTORY_NAME = re.compile(r"[^/\\:?#%\x00-\x1f\x7f]+")


def _segment(value: str) -> str:
    if not _DIRECTORY_NAME.fullmatch(value) or value.strip() in {"", ".", ".."}:
        raise ValueError("Use a service or folder name from the City GIS directory")
    return quote(value, safe="")


def _service_url(service: str) -> str:
    parts = service.split("/")
    if len(parts) not in (2, 3) or parts[-1] not in SERVICE_TYPES:
        raise ValueError("Use a City GIS service name including /FeatureServer or /MapServer")
    return ROOT + "/" + "/".join(_segment(part) for part in parts)


def list_services(folder: str | None = None) -> dict[str, Any]:
    """List a directory level and report token-required folders distinctly."""
    url = ROOT if folder is None else f"{ROOT}/{_segment(folder)}"
    payload = core.require_object(core.json_request(f"{url}?f=json"), "City GIS directory")
    error = payload.get("error")
    if isinstance(error, dict) and error.get("code") in {498, 499}:
        return {"folder": folder, "url": url, "status": "restricted", "folders": [], "services": []}
    core.raise_for_arcgis_error(payload, "City GIS directory")
    folders = payload.get("folders")
    services = payload.get("services")
    if folders is None and folder is not None:
        folders = []
    if not isinstance(folders, list) or any(not isinstance(name, str) for name in folders):
        raise ValueError("City GIS directory returned invalid folders")
    services = core.require_object_list(services, "City GIS directory services")

    result = []
    for entry in services:
        service_type = entry.get("type")
        if service_type not in SERVICE_TYPES:
            continue
        name = entry.get("name")
        if not isinstance(name, str) or not name:
            raise ValueError("City GIS directory returned a service without a name")
        identifier = f"{name}/{service_type}"
        result.append({"id": identifier, "type": service_type, "url": _service_url(identifier)})
    return {"folder": folder, "url": url, "status": "public", "folders": folders, "services": result}


def list_layers(service: str) -> dict[str, Any]:
    """List service layers and tables with their stable numeric IDs."""
    url = _service_url(service)
    metadata = arcgis.service_metadata(url)
    if "layers" not in metadata and "tables" not in metadata:
        raise ValueError("City GIS service did not advertise layers or tables")
    layers = []
    for key in ("layers", "tables"):
        entries = core.require_object_list(metadata.get(key, []), f"City GIS {key}")
        for entry in entries:
            layer_id = entry.get("id")
            name = entry.get("name")
            if type(layer_id) is not int or layer_id < 0 or not isinstance(name, str) or not name:
                raise ValueError("City GIS service returned a layer with an invalid identity")
            group = bool(entry.get("subLayerIds")) or entry.get("type") == "Group Layer"
            layers.append({
                "id": layer_id,
                "name": name,
                "type": "group" if group else "table" if key == "tables" else "layer",
                "url": f"{url}/{layer_id}",
            })
    return {"service": service, "url": url, "operator": "City of Raleigh", "layers": layers}


def select_layer(service: str, layer_id: int) -> dict[str, Any]:
    """Build a catalog-compatible descriptor for an explicitly selected layer."""
    detail = list_layers(service)
    matches = [layer for layer in detail["layers"] if layer["id"] == layer_id]
    if not matches:
        raise ValueError(f"Layer {layer_id} was not found in {service}. Use gis layers to list IDs.")
    if len(matches) > 1 or matches[0]["type"] == "group":
        raise ValueError(f"Layer {layer_id} is ambiguous or is a group. Select an individual layer or table.")
    layer = matches[0]
    return {
        "id": f"{service}/{layer_id}",
        "title": layer["name"],
        "type": service.rsplit("/", 1)[1],
        "category": "City GIS",
        "owner": detail["operator"],
        "access": "public",
        "url": layer["url"],
        "tags": [],
    }
