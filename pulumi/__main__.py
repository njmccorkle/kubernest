import pulumi
import pulumi_proxmoxve as proxmoxve

from vm_config import REQUIRED_KEYS, load_settings

DISK_SIZE_GB = 40

config = pulumi.Config()
settings = load_settings(
    {key: config.get(key) for key in (*REQUIRED_KEYS, "cores", "memory_mb")
     if config.get(key) is not None}
)

vm = proxmoxve.vm.VmLegacy(
    "rehearsal-vm",
    node_name=settings.node,
    vm_id=settings.vm_id,
    name=settings.hostname,
    description="Disposable rehearsal VM managed by Pulumi",
    tags=["kubernest", "rehearsal"],
    started=True,
    on_boot=False,
    agent=proxmoxve.vm.VmLegacyAgentArgs(enabled=False),
    cpu=proxmoxve.vm.VmLegacyCpuArgs(cores=settings.cores, type="x86-64-v2-AES"),
    memory=proxmoxve.vm.VmLegacyMemoryArgs(dedicated=settings.memory_mb),
    disks=[
        proxmoxve.vm.VmLegacyDiskArgs(
            interface="virtio0",
            datastore_id=settings.storage,
            import_from=settings.image_file_id,
            size=DISK_SIZE_GB,
            file_format="raw",
            discard="on",
        )
    ],
    network_devices=[proxmoxve.vm.VmLegacyNetworkDeviceArgs(bridge=settings.bridge)],
    initialization=proxmoxve.vm.VmLegacyInitializationArgs(
        datastore_id=settings.storage,
        ip_configs=[
            proxmoxve.vm.VmLegacyInitializationIpConfigArgs(
                ipv4=proxmoxve.vm.VmLegacyInitializationIpConfigIpv4Args(address="dhcp")
            )
        ],
        user_account=proxmoxve.vm.VmLegacyInitializationUserAccountArgs(
            username="alpine",
            keys=[settings.ssh_public_key],
        ),
    ),
)

pulumi.export("vm_id", vm.vm_id)
pulumi.export("mac_address", vm.mac_addresses)
