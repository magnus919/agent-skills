import contextlib
import importlib.util
import io
import json
import os
import subprocess
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

SCRIPT = Path(__file__).with_name("mqtt_probe.py")
SPEC = importlib.util.spec_from_file_location("mqtt_probe", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
mqtt_probe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mqtt_probe)


class ProbeTests(unittest.TestCase):
    def test_version_uses_only_sys_topic_and_an_empty_client_config(self):
        def receive(command, **kwargs):
            self.assertEqual(command[:5], ["mosquitto_sub", "-h", "127.0.0.1", "-p", "18883"])
            self.assertIn("$SYS/broker/version", command)
            config = Path(kwargs["env"]["XDG_CONFIG_HOME"])
            self.assertTrue(config.is_dir())
            self.assertEqual(list(config.iterdir()), [])
            self.assertNotEqual(str(config), os.environ.get("XDG_CONFIG_HOME"))
            return subprocess.CompletedProcess(command, 0, b"mosquitto version 2.1.4\n")

        with (
            patch.object(mqtt_probe.subprocess, "run", side_effect=receive),
            contextlib.redirect_stdout(io.StringIO()) as output,
        ):
            self.assertEqual(mqtt_probe.main(["version", "--port", "18883"]), 0)
        self.assertEqual(json.loads(output.getvalue())["version"], "mosquitto version 2.1.4")

    def test_publish_retries_without_retaining_and_requires_matching_payload(self):
        with (
            patch.object(mqtt_probe.subprocess, "Popen") as popen,
            patch.object(mqtt_probe.subprocess, "run") as run,
        ):
            subscriber = popen.return_value.__enter__.return_value
            subscriber.poll.return_value = None
            subscriber.returncode = 0

            def publish(command, **kwargs):
                self.assertNotIn("-r", command)
                self.assertIn(command[command.index("-t") + 1], popen.call_args.args[0])
                nonce = command[command.index("-m") + 1]
                if run.call_count == 1:
                    subscriber.communicate.side_effect = [
                        subprocess.TimeoutExpired("mosquitto_sub", 0.25),
                        ((nonce + "\n").encode(), None),
                        (b"", None),
                    ]
                return subprocess.CompletedProcess(command, 0)

            run.side_effect = publish
            result = mqtt_probe.roundtrip([], 2, {})
            self.assertTrue(result["topic"].startswith("health/mosquitto/"))
            self.assertEqual(run.call_count, 2)

    def test_incorrect_payload_fails_and_reaps_active_subscriber(self):
        subscriber = MagicMock()
        subscriber.poll.return_value = None
        subscriber.returncode = 0
        subscriber.communicate.return_value = (b"wrong\n", None)
        with (
            patch.object(mqtt_probe.subprocess, "Popen") as popen,
            patch.object(mqtt_probe.subprocess, "run") as run,
        ):
            popen.return_value.__enter__.return_value = subscriber
            run.return_value.returncode = 0
            with self.assertRaisesRegex(RuntimeError, "expected nonce"):
                mqtt_probe.roundtrip([], 2, {})
        subscriber.kill.assert_called_once()
        self.assertEqual(subscriber.communicate.call_count, 2)

    def test_times_out_with_structured_failure(self):
        with (
            patch.object(
                mqtt_probe.subprocess, "run", side_effect=subprocess.TimeoutExpired("sub", 1)
            ),
            contextlib.redirect_stdout(io.StringIO()) as output,
        ):
            self.assertEqual(mqtt_probe.main(["version", "--port", "18883", "--timeout", "1"]), 1)
        self.assertEqual(
            json.loads(output.getvalue()),
            {
                "ok": False,
                "mode": "version",
                "error": "MQTT probe timed out",
            },
        )


if __name__ == "__main__":
    unittest.main()
