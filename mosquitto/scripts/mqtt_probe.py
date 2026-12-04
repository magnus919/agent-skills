#!/usr/bin/env python3
"""Bounded MQTT diagnostics for an explicitly selected, disposable IPv4 loopback broker."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid


def roundtrip(connection, timeout, env):
    nonce = uuid.uuid4().hex
    topic = f"health/mosquitto/{nonce}"
    subscribe = [
        "mosquitto_sub",
        *connection,
        "-t",
        topic,
        "-q",
        "1",
        "-C",
        "1",
    ]
    publish = [
        "mosquitto_pub",
        *connection,
        "-t",
        topic,
        "-q",
        "1",
        "-m",
        nonce,
    ]
    deadline = time.monotonic() + timeout
    with subprocess.Popen(
        subscribe,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        env=env,
    ) as subscriber:
        try:
            while time.monotonic() < deadline:
                if subscriber.poll() is None:
                    remaining = deadline - time.monotonic()
                    publisher = subprocess.run(
                        publish,
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        timeout=max(0.001, remaining),
                        env=env,
                    )
                    if publisher.returncode:
                        raise RuntimeError(f"publisher exited with status {publisher.returncode}")
                # A subscriber can still be connecting when the first publish arrives.
                # Retry the same nonce only within the disposable test namespace.
                remaining = deadline - time.monotonic()
                try:
                    output, _ = subscriber.communicate(
                        timeout=max(0.001, min(0.25, remaining)),
                    )
                except subprocess.TimeoutExpired:
                    continue
                if subscriber.returncode != 0 or output != (nonce + "\n").encode("ascii"):
                    raise RuntimeError("subscriber did not return the expected nonce")
                return {"topic": topic}
            raise RuntimeError("no matching delivery before timeout")
        finally:
            if subscriber.poll() is None:
                subscriber.kill()
                subscriber.communicate()


def read_version(connection, timeout, env):
    result = subprocess.run(
        ["mosquitto_sub", *connection, "-t", "$SYS/broker/version", "-C", "1"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        timeout=timeout,
        env=env,
    )
    value = result.stdout.decode("utf-8", errors="replace").strip()
    if result.returncode != 0 or not value:
        raise RuntimeError("broker version not received; check listener, ACL and sys_interval")
    return {"version": value}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["roundtrip", "version"])
    parser.add_argument(
        "--port",
        required=True,
        type=int,
        metavar="PORT",
        help="explicit loopback MQTT port (1-65535)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=8,
        metavar="SECONDS",
        help="deadline from 1 to 60 seconds (default 8)",
    )
    args = parser.parse_args(argv)
    if os.name != "posix":
        parser.error("the probe requires Unix-style client config isolation")
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    if args.port == 8883:
        parser.error("port 8883 enables implicit TLS in Mosquitto clients; use the lab port")
    if not 1 <= args.timeout <= 60:
        parser.error("--timeout must be between 1 and 60 seconds")

    connection = ["-h", "127.0.0.1", "-p", str(args.port), "-V", "mqttv311"]
    try:
        # Do not inherit a stored user identity, persistent client ID, or retain flag.
        with tempfile.TemporaryDirectory(prefix="mosquitto-probe-") as config:
            env = dict(os.environ, XDG_CONFIG_HOME=config)
            operation = roundtrip if args.mode == "roundtrip" else read_version
            details = operation(connection, args.timeout, env)
    except subprocess.TimeoutExpired:
        print(json.dumps({"ok": False, "mode": args.mode, "error": "MQTT probe timed out"}))
        return 1
    except (OSError, RuntimeError) as error:
        print(json.dumps({"ok": False, "mode": args.mode, "error": str(error)}))
        return 1
    print(json.dumps({"ok": True, "mode": args.mode, **details}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
