# CoreScope installation and configuration

Based on CoreScope v3.19.0 and the MeshCore packet capture publisher in v2.2.0 and v2.2.1. See the [source and verification ledger](corescope-sources.md). The deployment examples were checked against source. Run the acceptance checks against your installation.

CoreScope ingests MQTT observations. The ingestor decodes packets and writes SQLite. The HTTP server reads the telemetry database, keeps a bounded or unbounded working set depending on configuration, and serves the browser UI, REST API and WebSocket. Caddy and Mosquitto are optional parts of the all-in-one image. A Companion capture process, a repeater/RoomServer gateway such as `meshcoretomqtt`, or an authorized broker feed supplies the observations.

Before changing a deployment, confirm the target, scope, and rollback path. Discover the current image tag, startup mode, mounted data path, broker and service users first.

## Choose and install a deployment

| Mode | Use it when | Setup |
|---|---|---|
| Published image with bundled services | One host and a local test broker | Pin `ghcr.io/kpa-clawbot/corescope:v3.19.0` or the reviewed release/digest. Persist `/app/data`. Keep Caddy enabled for container port 80. |
| Published image with an external broker | The gateway is remote, broker access must be authenticated, or feeds already exist | Set `DISABLE_MOSQUITTO=true`, leave 1883 unpublished, and configure `mqttSources`. Verify connectivity from the container network. |
| Split web and backend | Separate static UI deployment with same-origin API and accounts | Check out the matching tag and use `docker-compose.split.yml` with `CORESCOPE_IMAGE` set to that release. The web container proxies `/api/*` and `/ws` to the backend. Set `userManagement.publicBaseUrl` to the actual browser origin if accounts are enabled. |
| Static hosting or CDN | Serve the anonymous UI separately | Build the matching static UI with `make web`, provide the backend URL and explicitly allow the frontend origin. Account/admin links lead to the classic UI. |
| Native/source | Service supervision or local development outside Docker | Use the pinned checkout, Go 1.26 and a C toolchain for the cgo SQLite driver. From the checkout root, `make build-ingestor build-server` produces `dist/corescope-ingestor` and `dist/corescope-server`. Run the ingestor with `-config config.json` and server with `-config-dir . -public public`, using the same database path and working directory. Supervise both separately. Upstream also supplies `./manage.sh setup` for its legacy Compose workflow. |

The published image supports Linux amd64 and arm64. Size disk and RAM using observed ingest rate, observation fan-out, retention and query load. An ARM64 OS is required on a Raspberry Pi using the arm64 image. See the [deployment guide](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/deployment.md), [native Makefile](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/Makefile), and [static UI guide](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/deploy/static/README.md).

### Local first run

Example for a capture process on the same host. Use an empty or explicitly selected data directory. Ports 8080 and 1883 are bound to host loopback. The bundled Mosquitto listener permits anonymous clients, so use an authenticated broker for remote or untrusted publishers.

```sh
mkdir -p ./corescope-data
docker run -d --name corescope --restart unless-stopped \
  -p 127.0.0.1:8080:80 -p 127.0.0.1:1883:1883 \
  -v "$PWD/corescope-data:/app/data" \
  ghcr.io/kpa-clawbot/corescope:v3.19.0
```

For Compose, start from the upstream example and review the effective ports with `docker compose config` before starting. The v3.19.0 example disables Caddy while mapping to container port 80. Set `DISABLE_CADDY=false` to use that mapping, or map to container port 3000 when serving directly or using an external proxy. The example also leaves the broker unpublished, so a host-side gateway needs a deliberate port mapping or an external broker. For publicly served HTTP use HTTPS, forward WebSocket upgrades to `/ws`, bypass CDN caching for `/api/*`, and pass the correct host/origin. Trust only the actual proxy addresses for forwarded client IPs. Preserve Caddy certificate state separately when using Caddy auto-TLS. [Compose example](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docker-compose.example.yml) · [Supervisor configuration](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docker/supervisord-go-no-caddy.conf) · [CDN guide](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/deployment-behind-cdn.md)

## Configure CoreScope and the publisher

Place valid JSON in the mounted data directory as `config.json`. Start with the relevant settings from the versioned example, since the full file also contains demonstration values. Keep private configuration and backups access-controlled. By default the image uses `/app/data/meshcore.db`. The shipped Supervisor command explicitly sets the server's port to 3000 and its DB path to `/app/data/meshcore.db`. If overriding the ingestor's DB path, arrange for the server to read that same file or use the shipped default. The entrypoint sources the optional volume `.env` as shell code. Keep it operator-controlled. For unprivileged services, set `RUN_AS_UID` and optionally `RUN_AS_GID` in the container environment and follow the upstream ownership rules for the volume and `.env`. [Config example](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/config.example.json) · [Container entrypoint](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docker/entrypoint-go.sh)

External broker example. Supply real credentials through your protected configuration workflow and keep certificate verification enabled.

```json
{
  "mqttSources": [
    {
      "name": "local-mesh",
      "broker": "mqtts://broker.example.net:8883",
      "username": "corescope-reader",
      "password": "REPLACE_WITH_BROKER_SECRET",
      "topics": ["meshcore/SEA/+/packets", "meshcore/SEA/+/status", "meshcore/SEA/+/neighbors"]
    }
  ],
  "defaultRegion": "SEA"
}
```

- Each `mqttSources` entry can set its own endpoint, credentials, subscriptions, `iataFilter`, `connectTimeoutSec` and optional `clientId`. Use distinct client IDs when explicitly assigning them. CoreScope accepts `mqtt://`, `mqtts://`, `ws://`, and `wss://`. For a broker in another container, use its network DNS name. Container loopback addresses refer to the same container.
- Nonempty `MQTT_BROKER` replaces the whole list with a single environment source. `MQTT_TOPIC` applies to that source and otherwise defaults to `meshcore/#` for it. The legacy `mqtt` JSON block also adds `meshcore/#` when normalized. Use `mqttSources` alone for narrow, authenticated or multiple subscriptions. Leaving sources empty falls back to localhost.
- `observerIATAWhitelist` is global and case-insensitive, including status and neighbors. Per-source `iataFilter` is case-sensitive on the packet path and status/neighbor handlers run before it. Narrow the actual subscriptions or ACLs to exclude status and neighbors from unwanted regions. `defaultRegion` selects a UI default. A geofence and a named UI area have separate semantics. Review `geo_filter` and `foreignAdverts` behavior before excluding out-of-area data. [Ingest config](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/cmd/ingestor/config.go) · [Topic handling](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/cmd/ingestor/main.go) · [Geographic filtering](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/user-guide/geofilter.md) · [Area filter](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/user-guide/area-filter.md)

### Wire the Companion publisher

Add this broker to the active packet-capture TOML, merging with any existing broker configuration. The host/port below match the local first run. For the remote-broker mode, use the chosen broker, authentication and trusted TLS settings from [the capture configuration reference](configuration.md).

```toml
[general]
iata = "SEA"

[[broker]]
name = "corescope-local"
enabled = true
server = "127.0.0.1"
port = 1883
transport = "tcp"
include_decoded = false

[broker.topics]
packets = "meshcore/{IATA}/{PUBLIC_KEY}/packets"
status = "meshcore/{IATA}/{PUBLIC_KEY}/status"
```

- Use a real IATA region and a stable observer public key. If the resolved topic contains the publisher fallback `DEVICE`, check radio identity before accepting the feed. CoreScope's observer identity and initial region come from topic segments three and two respectively. The packet stream is the full JSON envelope with `raw` hex. The optional capture `/raw` format wraps its bytes in `data`. Subscribing to that topic alone does not supply the standard ingest envelope.
- CoreScope decodes the hex itself. Capture-side `include_decoded` and the separate decoded topic are unnecessary for baseline ingest. CoreScope accepts numeric strings in SNR/RSSI, which the Python publisher emits. Missing or `Unknown` RF readings leave those values unavailable. CoreScope computes its own content hash, so compare raw bytes, observer and time when correlating logs.
- Subscribe to status for observer metadata and optional metrics. For zero-hop neighbor reports, opt in on the publisher with `neighbors = true` when appropriate and subscribe to the separate `/neighbors` stream. Telemetry availability depends on the producer version, radio and actual sample fields. CoreDrive RX uses separate `meshcore/client/...` topics and feature gates, so keep Companion capture on its usual observer topic. [Publisher source](https://github.com/agessaman/meshcore-packet-capture/blob/v2.2.1/src/meshcore_packet_capture/packet_capture.py) · [CoreScope packet ingest](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/cmd/ingestor/main.go)

## Rollout and acceptance

1. Verify the radio captures a new packet locally with `meshcore-packet-capture --debug --no-mqtt`. Where the gateway is already operating, inspect its logs or existing sample first.
2. Connect the normal publisher and an authorized broker subscriber. For the loopback example, `mosquitto_sub -h 127.0.0.1 -t 'meshcore/SEA/+/packets' -C 1 -W 30 -v` waits for one packet. For external feeds use your broker's authenticated TLS connection settings. Check the actual topic, observer and `raw` hex in a freshly received event. Redact shared samples.
3. Check `docker logs --tail 100 corescope` for startup and subscription errors. Query `curl -fsS http://127.0.0.1:8080/api/healthz` for readiness and `/api/stats` for recent counts. The pinned image Dockerfile lacks a built-in health check. The Compose files supply one.
4. In CoreScope, confirm the same fresh reception in Packets using the observer and a narrow time window. Inspect raw hex and expand the observation; compare the observer and receipt timing. Confirm Live updates without reloading and that an observer's recent packet count or clock advances. Check optional status/neighbor data and authorized channels separately.

Advance only to the next boundary after obtaining evidence for the current one. See [monitoring workflows](corescope-monitoring.md) and [troubleshooting and tuning](corescope-operations.md).
