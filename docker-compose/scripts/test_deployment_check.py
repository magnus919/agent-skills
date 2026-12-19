import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

DOCTOR = Path(__file__).with_name("compose-doctor.sh").resolve()
FAKE = """#!/usr/bin/env python3
import json, os, sys
a = sys.argv[1:]
if a == ['compose', 'version']:
    sys.exit()
if a == ['compose', 'config', '--services']:
    print('web')
    sys.exit()
if a == ['compose', 'config', '--quiet']:
    sys.exit()
assert a[:2] == ['--context','target']
a = a[2:]
mode = os.environ['MODE']
if mode == 'fail':
    sys.exit('PRIVATE')
img = 'app@sha256:' + '1'*64
if a[0] == 'compose':
    assert a[1:] == ['-p','shop','--file','a','--file','b','config','--format','json']
    print(json.dumps(dict(name='shop',services=dict(web=dict(image=img,
        environment=dict(TOKEN='PRIVATE'),volumes=[dict(type='volume',source='data',target='/db')])),
        volumes=dict(data=dict(name='shop_data')))))
elif a == ['info','--format','{{.ID}}']:
    print('daemon')
elif a == ['ps','-aq','--no-trunc','--filter','label=com.docker.compose.project=shop']:
    if mode != 'empty':
        print('cid')
elif a == ['container','inspect','cid']:
    print(json.dumps([dict(Config=dict(Image=img,Env=['PRIVATE'],Labels={
        'com.docker.compose.project':'shop','com.docker.compose.service':'web'}),
        Image='sha256:abc',State=dict(Status='running',Running=True),
        Mounts=[dict(Type='volume',Destination='/db',RW=True,
            Name='old_data' if mode == 'changed' else 'shop_data')])]))
else:
    sys.exit(3)
"""


class TestInventory(unittest.TestCase):
    def check_mode(self, mode, code):
        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / "docker"
            exe.write_text(FAKE)
            exe.chmod(0o700)
            args = ["--json"] if mode == "legacy" else [
                "--deployment", "--context", "target", "--project", "shop",
                "--file", "a", "--file", "b"]
            proc = subprocess.run(["bash", str(DOCTOR), *args], cwd=d,
                                  env=dict(os.environ, MODE=mode, PATH=d + ":" + os.environ["PATH"]),
                                  text=True, capture_output=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            self.assertNotIn("PRIVATE", proc.stdout + proc.stderr)
            return json.loads(proc.stdout) if proc.stdout else None

    def test_match(self):
        self.assertEqual(self.check_mode("match", 0)["owner"], "unknown")

    def test_changed_mount(self):
        self.assertIn("web: mount change", self.check_mode("changed", 1)["review"])

    def test_missing_project(self):
        self.assertIn("web: missing service", self.check_mode("empty", 1)["review"])

    def test_private_failure(self):
        self.assertIsNone(self.check_mode("fail", 2))

    def test_original_json(self):
        self.assertEqual(self.check_mode("legacy", 0), {"config_valid": True, "services": ["web"]})


if __name__ == "__main__":
    unittest.main()
