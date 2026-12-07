import pytest

from vm_config import load_settings

REQUIRED = {
    "node": "pve",
    "storage": "ssd2",
    "bridge": "vmbr0",
    "pool_id": "kubernest/dev",
    "image_file_id": "local:import/alpine.qcow2",
    "vm_id": "9000",
    "hostname": "kubernest-dev",
    "ssh_public_key": "ssh-ed25519 AAAA test",
}


def test_missing_required_key_names_key():
    values = {k: v for k, v in REQUIRED.items() if k != "storage"}
    with pytest.raises(ValueError, match="storage"):
        load_settings(values)


def test_public_key_is_stripped():
    values = {**REQUIRED, "ssh_public_key": "ssh-ed25519 AAAA test\r\n"}
    assert load_settings(values).ssh_public_key == "ssh-ed25519 AAAA test"


def test_defaults_are_2_vcpu_4096_mib():
    settings = load_settings(REQUIRED)
    assert (settings.cores, settings.memory_mb) == (2, 4096)
    assert settings.vm_id == 9000
