import runpy
from pathlib import Path

import pulumi
from pulumi.runtime import Mocks, set_all_config, set_mocks


class ResourceMocks(Mocks):
    def __init__(self):
        self.vm_inputs = None

    def new_resource(self, args):
        if args.typ == "proxmoxve:index/vmLegacy:VmLegacy":
            self.vm_inputs = args.inputs
        return args.name, args.inputs

    def call(self, args):
        return args.args


@pulumi.runtime.test
def test_vm_does_not_request_host_cdrom():
    mocks = ResourceMocks()
    set_mocks(mocks, project="kubernest", stack="dev", preview=True)
    set_all_config({
        "kubernest:node": "pve",
        "kubernest:storage": "ssd2",
        "kubernest:bridge": "vmbr0",
        "kubernest:pool_id": "kubernest/dev",
        "kubernest:image_file_id": "local:import/alpine.qcow2",
        "kubernest:vm_id": "9000",
        "kubernest:hostname": "kubernest-dev",
        "kubernest:ssh_public_key": "ssh-ed25519 AAAA test",
    })
    program = runpy.run_path(str(Path(__file__).parents[1] / "__main__.py"))

    def check(_):
        assert mocks.vm_inputs is not None
        assert (mocks.vm_inputs.get("cdrom") or {}).get("fileId") == "none"

    return program["vm"].id.apply(check)


@pulumi.runtime.test
def test_vm_is_placed_in_dev_pool():
    mocks = ResourceMocks()
    set_mocks(mocks, project="kubernest", stack="dev", preview=True)
    set_all_config({
        "kubernest:node": "pve",
        "kubernest:storage": "ssd2",
        "kubernest:bridge": "vmbr0",
        "kubernest:pool_id": "kubernest/dev",
        "kubernest:image_file_id": "local:import/alpine.qcow2",
        "kubernest:vm_id": "9000",
        "kubernest:hostname": "kubernest-dev",
        "kubernest:ssh_public_key": "ssh-ed25519 AAAA test",
    })
    program = runpy.run_path(str(Path(__file__).parents[1] / "__main__.py"))

    def check(_):
        assert mocks.vm_inputs["poolId"] == "kubernest/dev"

    return program["vm"].id.apply(check)
