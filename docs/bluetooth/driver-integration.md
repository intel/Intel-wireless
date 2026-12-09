# Bluetooth Driver Integration

This page describes how to integrate the Intel® Bluetooth driver into a non-x86 platform. Unlike Intel® Wi-Fi, Intel® Bluetooth has no backport driver package; the Bluetooth drivers are built from the platform kernel source.

## Kernel Configuration

Intel® Bluetooth support is built into the Linux kernel. Make sure the platform kernel is configured with `CONFIG_BT` and `CONFIG_BT_HCIBTUSB`, which automatically selects `CONFIG_BT_INTEL`.

## Kernel Version Requirements

Upstream support for Intel® Bluetooth was added in Linux kernel 5.15 for the AX210 and in Linux kernel 6.10 for the BE200. If the platform kernel is older than the required version, port the required `btintel.c`, `btintel.h`, and `btusb.c` changes from a newer upstream kernel into the platform kernel. When backporting, also check for dependencies in the Bluetooth core, because a module-specific change may rely on related updates elsewhere in the kernel Bluetooth subsystem.

After integrating the driver, install the firmware as described in [Bluetooth Firmware Installation](firmware-installation.md).
