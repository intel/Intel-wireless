# Bluetooth Software Integration

This page describes how to integrate Intel® Bluetooth software components—including Linux kernel drivers and firmware—into a non-x86 platform. Unlike Intel® Wi-Fi, Intel® Bluetooth has no backport driver package; the Bluetooth drivers are built from the platform kernel source.

## Integrate the Bluetooth Driver

Intel® Bluetooth support is built into the Linux kernel. Make sure the platform kernel is configured with `CONFIG_BT` and `CONFIG_BT_HCIBTUSB`, which automatically selects `CONFIG_BT_INTEL`.

Upstream support for Intel® Bluetooth was added in Linux kernel 5.15 for the AX210 and in Linux kernel 6.10 for the BE200. If the platform kernel is older than the required version, port the required `btintel.c`, `btintel.h`, and `btusb.c` changes from a newer upstream kernel into the platform kernel. When backporting, also check for dependencies in the Bluetooth core, because a module-specific change may rely on related updates elsewhere in the kernel Bluetooth subsystem.

## Firmware Installation for Bluetooth

Place the Intel® Bluetooth firmware files (`*.sfi` and `*.ddc`) in `/lib/firmware/intel/` on the target file system. Use the following commands to obtain and deploy the firmware:

```bash
git clone https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git
cd linux-firmware/intel/
cp -rf ibt-*.* <target firmware path>
```

Where `<target firmware path>` is the `/lib/firmware/intel/` directory in the target root file system.

!!! note "Selecting a Firmware Release"
    By default, this clones the latest firmware. To use a specific release, check out the desired tag after cloning.

After rebooting, run the following commands to confirm that the firmware loaded and the controller is available:

```bash
sudo dmesg | grep -i bluetooth
bluetoothctl show
```

## Bluetooth Daemon and Tool Integration

BlueZ is the official Linux Bluetooth protocol stack. It is maintained by the open-source community and is not distributed or supported as part of the Intel® software package. BlueZ is typically included in the Linux distribution or in the board support package (BSP) provided by the platform SoC vendor. For more information, visit [github.com/bluez](https://github.com/bluez).
