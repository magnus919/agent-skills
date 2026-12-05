# Develop a MeshCore sensor node

The walkthrough uses the battery channel on a Heltec WiFi LoRa 32 V3. Its built-in sensing path gives a first measurement without selecting an external sensor or pinout. Confirm the radio band, exact board and a correctly connected battery from the manufacturer's board documentation. The target is `Heltec_v3_sensor` at commit `a2921870ce519bc05db29e1a8aa6d717ba19624c`, the inspected v1.19.0 revision. Sensor availability is a build/board question. A repository target and published Companion/Repeater/Room Server releases do not establish that a Sensor artifact appears in the flasher. [Heltec V3 variant](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/variants/heltec_v3/platformio.ini) · [Board ADC implementation](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/variants/heltec_v3/HeltecV3Board.h)

## Choose the development path

| Goal | Approach |
|---|---|
| Standalone telemetry, requests, history or alerts | Extend `examples/simple_sensor`. Choose an existing Sensor environment and inspect its build flags, filesystem, radio implementation and `sensor_base` dependencies. |
| A computer already reads the sensor and needs a radio | Use a matching Companion/SDK and a defined application data format, or a verified KISS build for a host that owns the protocol logic. Standalone Sensor alarm and history behavior belongs to the Sensor firmware. |
| Only check voltage, power or environmental telemetry on an existing node | Confirm the existing role's version, sensor capabilities, telemetry permissions, and client support. Probe with a supported request before designing a firmware change. |

## Build and inspect the upstream example

From the pinned MeshCore checkout, using PlatformIO Core 6.1.19 and an authorized build host:

```sh
git rev-parse HEAD
python -m platformio --version
python -m platformio run --jobs 2 -e Heltec_v3_sensor
sha256sum .pio/build/Heltec_v3_sensor/firmware.bin
```

Use `shasum -a 256` on hosts without `sha256sum`. Use the board's full flash instructions to choose an installation artifact. A build's app binary is not necessarily a full image for an erased board. Keep the previous image and an authorized identity/configuration backup. The example target sets a default admin password in its build flags. Set a private credential through the supported path before deploying to a shared network. Avoid putting credentials in Git or build logs. [Source build workflow](https://docs.meshcore.io/faq/#59-q-how-do-i-build-meshcore-firmware-from-source) · [PlatformIO definitions](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/platformio.ini)

## Trace and extend the measurement

1. `main.cpp` initializes board/radio, loads or creates the persistent identity, starts sensors and then the mesh. `SensorMesh::loop` periodically samples and runs mesh and board housekeeping. Do not block that loop for a slow sensor conversion. Sample and publish at different cadences where the use case permits.
2. `SensorMesh` takes board millivolts to volts on self channel 1. It queries enabled target-specific sensors and appends supported MCU temperature. Optional sensors have their own channels, units and validity checks. Inspect the board mapping and `EnvironmentSensorManager` flags and probe behavior before connecting a sensor. Validate voltage, I²C address, power enable, pull-ups and bus pin assignment from the actual board and sensor docs.
3. `MyMesh::onSensorDataRead()` feeds a bounded in-memory battery time series and evaluates alert conditions. The example uses five-minute history buckets across a day. Confirm RTC validity, sampling interval, history interval, threshold crossing and what survives reboot. Treat a missing, stale or failed sample as its own state. Guard absent or invalid custom readings before adding them or triggering alerts. Keep timestamp, units, threshold and data validity explicit at the receiver.
4. A telemetry request yields correlated response data containing Cayenne LPP readings. History and alerts have different request/access/readback behavior. Firmware v1.18 introduces Sensor telemetry subscriptions and Companion support. Scoped push depends on release, permitted subscriber, a configured region, expiry and meaningful change. v1.19 expands push to the Repeater role and adds read-only credentials on supported roles. Prefer the least privilege that meets the task and verify location permissions separately. [Sensor code](https://github.com/meshcore-dev/MeshCore/tree/a2921870ce519bc05db29e1a8aa6d717ba19624c/examples/simple_sensor) · [Payload request formats](https://docs.meshcore.io/payloads/) · [Release history](release-history.md)

## Offline and lab acceptance

- Start with one synthetic LPP record `01 74 01 77`. Self channel 1, voltage type 116, big-endian integer 375 at 100 units/V yields 3.75 V. Strip response correlation fields before LPP parsing and validate the full record length. Reject a truncated field. An absent record means no reading, which is distinct from a valid zero. This fixture tests a data encoding boundary and carries no live location or keys. [Pinned LPP helpers](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/src/helpers/sensors/LPPDataHelpers.h)
- Verify the matching Companion client's sensor flow against the official app's release information, or pin an SDK that can request and decode the intended data. On authorized hardware, confirm sensor identity on serial, capture the reported battery locally, then connect the receiver and match an authorized reading by identity, timestamp and unit. Change a controlled sample, test missing-sensor handling and, if in scope, confirm a permitted subscription expires and avoids repeated sends for unchanged readings.
- Record node power configuration, rate of measurements and messages, and actual RF or receiver evidence from the bench. Avoid transferring a measured consumption figure or battery threshold to a different board, pack or firmware. Use [nRF52 power management](https://docs.meshcore.io/nrf52_power_management/) for applicable nRF52 designs. The Heltec target here is ESP32-S3.
