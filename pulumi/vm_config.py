from dataclasses import dataclass
from typing import Mapping

REQUIRED_KEYS = (
    "node",
    "storage",
    "bridge",
    "pool_id",
    "image_file_id",
    "vm_id",
    "hostname",
    "ssh_public_key",
)


@dataclass(frozen=True)
class VmSettings:
    node: str
    storage: str
    bridge: str
    pool_id: str
    image_file_id: str
    vm_id: int
    hostname: str
    ssh_public_key: str
    cores: int = 2
    memory_mb: int = 4096


def load_settings(values: Mapping[str, str]) -> VmSettings:
    for key in REQUIRED_KEYS:
        if not values.get(key):
            raise ValueError(f"Missing required config key: {key}")
    return VmSettings(
        node=values["node"],
        storage=values["storage"],
        bridge=values["bridge"],
        pool_id=values["pool_id"],
        image_file_id=values["image_file_id"],
        vm_id=int(values["vm_id"]),
        hostname=values["hostname"],
        ssh_public_key=values["ssh_public_key"].strip(),
        cores=int(values.get("cores", 2)),
        memory_mb=int(values.get("memory_mb", 4096)),
    )
