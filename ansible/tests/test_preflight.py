import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
PREFLIGHT_PLAYBOOK = REPOSITORY_ROOT / "ansible" / "playbooks" / "preflight.yml"
INVENTORY_EXAMPLE = REPOSITORY_ROOT / "ansible" / "inventory" / "dev" / "hosts.yml.example"


class PreflightTests(unittest.TestCase):
    def run_preflight(self, distribution, version="3.25.0"):
        with tempfile.TemporaryDirectory() as inventory_directory:
            inventory = Path(inventory_directory) / "inventory.ini"
            inventory.write_text(
                "[k3s_nodes]\nlocalhost ansible_connection=local\n",
                encoding="utf-8",
            )
            extra_vars = {
                "ansible_distribution": distribution,
                "ansible_distribution_version": version,
                "ansible_processor_vcpus": 2,
                "ansible_memtotal_mb": 2900,
                "ansible_mounts": [
                    {
                        "mount": "/",
                        "size_total": 40 * 1073741824,
                    }
                ],
            }
            return subprocess.run(
                [
                    "ansible-playbook",
                    "-i",
                    str(inventory),
                    str(PREFLIGHT_PLAYBOOK),
                    "-e",
                    json.dumps(extra_vars),
                ],
                cwd=REPOSITORY_ROOT,
                capture_output=True,
                text=True,
                check=False,
            )

    @unittest.skipIf(os.name == "nt", "Ansible control-node runtime tests require Linux")
    def test_alpine_is_supported_at_resource_floors(self):
        result = self.run_preflight("Alpine")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    @unittest.skipIf(os.name == "nt", "Ansible control-node runtime tests require Linux")
    def test_ubuntu_2404_remains_supported(self):
        result = self.run_preflight("Ubuntu", "24.04")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    @unittest.skipIf(os.name == "nt", "Ansible control-node runtime tests require Linux")
    def test_unsupported_distribution_is_rejected_clearly(self):
        result = self.run_preflight("Debian", "12")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "Preflight requires Alpine or Ubuntu 24.04.",
            result.stdout + result.stderr,
        )

    def test_preflight_declares_alpine_and_ubuntu_support(self):
        playbook = PREFLIGHT_PLAYBOOK.read_text(encoding="utf-8")

        self.assertIn('ansible_distribution == "Alpine"', playbook)
        self.assertIn('ansible_distribution == "Ubuntu"', playbook)
        self.assertIn('ansible_distribution_version is match("^24\\\\.04")', playbook)

    def test_dev_inventory_example_uses_k3s_nodes_without_credentials(self):
        inventory = INVENTORY_EXAMPLE.read_text(encoding="utf-8")

        self.assertIn("k3s_nodes:", inventory)
        self.assertNotIn("ansible_password:", inventory)
        self.assertNotIn("ansible_private_key_file:", inventory)


if __name__ == "__main__":
    unittest.main()
