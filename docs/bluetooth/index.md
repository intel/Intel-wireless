# Bluetooth Integration

## Bluetooth Software Stack

Intel® Bluetooth uses the Linux Bluetooth subsystem, the generic USB transport driver (`btusb`), and Intel vendor-specific support (`btintel`) to initialize the controller and load the required firmware. These drivers are maintained in the upstream Linux kernel. Intel® Bluetooth firmware is published in the linux-firmware repository and must match the installed Intel® wireless module.

![Bluetooth software stack](../assets/images/bluetooth-software-stack.png)

### Bluetooth Tool and Daemon Components

BlueZ is the open-source Linux Bluetooth protocol stack. It supports both Bluetooth BR/EDR (Classic) and Bluetooth Low Energy (LE). Its user-space components include the `bluetoothd` daemon, management utilities such as `bluetoothctl` and `btmgmt`, and profile support. BlueZ is maintained by the open-source community and is not distributed or supported as part of the Intel® software package.

### Linux Bluetooth Subsystem Components

The Linux Bluetooth subsystem (`bluetooth.ko`) provides the HCI core, the management interface, and core protocols such as L2CAP and SMP. The transport driver registers the HCI device and carries HCI packets between the host and the Bluetooth controller. Intel® AX210 and BE200 modules connect Bluetooth over USB, so they use the `btusb.ko` transport driver.

### Intel Bluetooth Driver Components

Intel vendor-specific Bluetooth support is provided by `btintel.ko`, which works with the `btusb.ko` transport driver. It handles Intel controller initialization, firmware download, and post-boot configuration. Intel does not distribute `btintel` as a separate package.

### Intel Bluetooth Firmware Components

Intel® Bluetooth firmware includes `*.sfi` files, which contain the controller firmware, and `*.ddc` files, which contain device-specific configuration data applied at runtime. The `btintel` driver picks the correct file names from the version information the controller reports. AX210 and BE200 use different firmware files, so make sure the files for the installed module are on the target file system.

## Intel® Bluetooth Integration

This section describes the recommended workflow for enabling and integrating Intel® Bluetooth on the target platform.

![Bluetooth integration workflow](../assets/images/bluetooth-integration-workflow.png)

### Hardware Integration Phase

Intel® Bluetooth connects to the host through the USB interface on the M.2 module connector. During USB enumeration, the host controller detects the device, assigns it an address, and reads its vendor ID (VID) and product ID (PID). Enumeration must be completed successfully before the Bluetooth transport driver can initialize the controller. This phase does not involve the Intel® Bluetooth driver or firmware; it is managed by the platform USB host controller.

!!! warning "USB Data Lines Required"
    Make sure the USB data lines (USB_D+ and USB_D–) of the M.2 slot are connected. Otherwise, the Bluetooth function is not enumerated.

Run the following command to verify that the Bluetooth function is detected and enumerated correctly:

```bash
lsusb
```

The following fields appear in the example output:

![USB detection output](../assets/images/usb-detection-output.png)

- `Bus 001` — The USB bus number assigned by Linux.
- `Device 002` — The device address assigned during USB enumeration.
- `8087` — Intel's USB vendor ID for Bluetooth. This is different from the PCI vendor ID (0x8086) used by Intel® Wi-Fi.
- `0036` — The product ID of the installed Intel® Bluetooth function. In this example, product ID 0x0036 identifies an Intel® Wi-Fi 7 BE200 module.

The following table lists the USB product IDs for the Bluetooth function of the supported Intel® wireless modules:

| Module | Product ID (PID) |
|--------|------------------|
| AX210 | 0x0032 |
| BE200 | 0x0036 |

### Software Integration Phase

This phase describes how to integrate Intel® Bluetooth software components—including Linux kernel drivers and firmware—into a non-x86 platform:

1. [Driver Integration](driver-integration.md) — configure the platform kernel for Intel® Bluetooth.
2. [Firmware Installation](firmware-installation.md) — deploy the Bluetooth firmware files to the target.

### Bluetooth Daemon and Tool Integration

BlueZ is the official Linux Bluetooth protocol stack. It is maintained by the open-source community and is not distributed or supported as part of the Intel® software package. BlueZ is typically included in the Linux distribution or in the board support package (BSP) provided by the platform SoC vendor. For more information, visit [github.com/bluez](https://github.com/bluez).
