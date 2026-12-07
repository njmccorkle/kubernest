import pulumi
import pulumi_proxmoxve as proxmoxve

from vm_config import REQUIRED_KEYS, load_settings

DISK_SIZE_GB = 40

config = pulumi.Config()
settings = load_settings(
    {key: config.get(key) for key in (*REQUIRED_KEYS, "cores", "memory_mb")
     if config.get(key) is not None}
)

vm = proxmoxve.VmLegacy(
    "dev-vm",
    node_name=settings.node,
    vm_id=settings.vm_id,
    name=settings.hostname,
    description="Disposable dev VM managed by Pulumi",
    tags=["kubernest", "dev"],
    started=True,
    on_boot=False,
    cdrom=proxmoxve.VmLegacyCdromArgs(file_id="none"),
    agent=proxmoxve.VmLegacyAgentArgs(enabled=False),
    cpu=proxmoxve.VmLegacyCpuArgs(cores=settings.cores, type="x86-64-v2-AES"),
    memory=proxmoxve.VmLegacyMemoryArgs(dedicated=settings.memory_mb),
    disks=[
        proxmoxve.VmLegacyDiskArgs(
            interface="virtio0",
            datastore_id=settings.storage,
            import_from=settings.image_file_id,
            size=DISK_SIZE_GB,
            file_format="raw",
            discard="on",
        )
    ],
    network_devices=[proxmoxve.VmLegacyNetworkDeviceArgs(bridge=settings.bridge)],
    initialization=proxmoxve.VmLegacyInitializationArgs(
        datastore_id=settings.storage,
        ip_configs=[
            proxmoxve.VmLegacyInitializationIpConfigArgs(
                ipv4=proxmoxve.VmLegacyInitializationIpConfigIpv4Args(address="dhcp")
            )
        ],
        user_account=proxmoxve.VmLegacyInitializationUserAccountArgs(
            username="alpine",
            keys=[settings.ssh_public_key],
        ),
    ),
)

pulumi.export("vm_id", vm.vm_id)
pulumi.export("mac_address", vm.mac_addresses)
