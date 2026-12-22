# Guidance for NVIDIA Jetson Platforms

This guide covers Intel® Wi-Fi integration on NVIDIA Jetson platforms (AGX Orin, Orin Nano, Thor) running JetPack.

!!! warning "Kernel Change Required on NVIDIA Jetson Thor"
    On NVIDIA Jetson Thor, Intel® Wi-Fi 7 BE200 requires a Linux kernel change that disables PCIe No Snoop and Relaxed Ordering on the root port above the module. Without it, the driver cannot initialize the device. Refer to [Intel® Wi-Fi 7 BE200 on NVIDIA Jetson Thor](#intel-wi-fi-7-be200-on-nvidia-jetson-thor).

## Cross-Compilation for Jetson

If building from source on an x86 host for Jetson, refer to the [Cross-Compilation](../../build/cross-compile.md) guide. The following Jetson‑specific details apply.

### Kernel Preparation

```bash
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- tegra_defconfig
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- -j$(nproc)
```

!!! warning "Full Kernel Build Required"
    NVIDIA Jetson platforms require a **full kernel build** (`make` instead of `modules_prepare`) to generate `Module.symvers`, which is needed for proper module symbol resolution. If "no symbol version" warnings or unresolved symbols occur, a full kernel build is required before proceeding.

### Building the Backport Driver

--8<-- "release.md:note"

```bash
--8<-- "release.md:clone"
cd backport-iwlwifi
make ARCH=arm64 KLIB_BUILD=<path to jetson kernel source> defconfig-iwlwifi-public
make ARCH=arm64 KLIB_BUILD=<path to jetson kernel source> CROSS_COMPILE=aarch64-linux-gnu- -j$(nproc)
```

### Deploying Modules to the Target

```bash
find . -name "*.ko" | xargs cp -t <jetson rootfs>/lib/modules/<kernel version>/extra/
depmod -a -b <jetson rootfs> <kernel version>
```

For firmware installation, refer to the [Wi-Fi Firmware Installation](../../firmware/installation.md) page.

## Intel® Wi-Fi 7 BE200 on NVIDIA Jetson Thor

Intel® Wi-Fi 7 BE200 does not preserve the PCIe No Snoop and Relaxed Ordering attributes in the completions it returns (see [No Snoop Support Limitation](../../getting-started/hardware-requirements.md#no-snoop-support-limitation)). When these attributes are enabled on the root port, the completions are rejected and the driver fails at its first register access:

```
iwlwifi 0001:01:00.0: HW_REV=0xFFFFFFFF, PCI issues?
pcieport 0001:00:00.0: DPC: containment event, status:0x3f01: unmasked uncorrectable error detected
pcieport 0001:00:00.0:    [18] MalfTLP                (First)
```

After this error, the PCIe link remains down until the system is rebooted.

### Check the Kernel

Identify the root port above the module and check its attributes:

```bash
DEV=$(lspci -D -d 8086:272b | awk '{print $1}')
RP=$(readlink -f /sys/bus/pci/devices/$DEV | grep -oE '[0-9a-f]{4}:[0-9a-f]{2}:[0-9a-f]{2}\.[0-9]' | head -1)
sudo lspci -vvv -s $RP | grep -E 'RlxdOrd|NoSnoop'
```

`RlxdOrd-` and `NoSnoop-` show that the kernel includes the change. The kernel log also reports:

```
Disabling No Snoop/Relaxed Ordering Attributes to avoid PCIe Completion erratum in <BE200 address>
```

### Apply the Kernel Change

If the kernel does not include the change, add the Intel® Wi-Fi 7 BE200 PCI quirk ([patch](https://github.com/intel/Intel-wireless/blob/main/patches/0001-PCI-Disable-NoSnoop-and-Relaxed-ordering-for-Intel-w.patch)) to the L4T kernel source. It registers the existing kernel function `quirk_disable_root_port_attributes()` for device `8086:272b`, so the root port is configured during PCI enumeration, before any driver loads.

Build and deploy the kernel as described in the *NVIDIA Jetson Linux Developer Guide* (Kernel Customization) for your L4T release. Keep the kernel release string identical to the installed kernel (`uname -r`) so that existing kernel modules continue to load.

The kernel change was verified on Jetson Linux (L4T) R38.4 and R39.2.1.
