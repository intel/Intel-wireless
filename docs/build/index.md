# Wi-Fi Integration

## Wi-Fi Software Stack

The Wi-Fi backport driver supports multiple kernel versions and is validated against recent long-term-support kernels. The following diagram shows the primary Linux components used for Intel® Wi-Fi integration.

![Wi-Fi software stack](../assets/images/software-stack-diagram.png)

### Wi-Fi Tool and Daemon Components

These components include the `iw` wireless configuration tool, the `wpa_supplicant` client daemon, and the `hostapd` access-point daemon. These open-source components are not maintained by Intel. Refer to the following open-source community websites for details:

| Name | Purpose | Open-Source Community Website |
|------|---------|-------------------------------|
| wpa_supplicant | Daemon for controlling Wi-Fi in STA mode | [Documentation](https://wireless.docs.kernel.org/en/latest/en/users/documentation/wpa_supplicant.html) |
| hostapd | Daemon for controlling Wi-Fi in soft access point mode | [Documentation](https://wireless.docs.kernel.org/en/latest/en/users/documentation/hostapd.html) |
| iw tool | Tool for query and control Wi-Fi settings | [Documentation](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html) |

### Intel Wi-Fi Driver Components

The driver components include the Linux wireless framework modules (`mac80211.ko` and `cfg80211.ko`), the backport compatibility layer (`compat.ko`), and the Intel driver modules (`iwlwifi.ko`, `iwlmld.ko`, and `iwlmvm.ko`).

### Intel Wi-Fi Firmware Components

The firmware components include Wi-Fi firmware files (`*.ucode`) and platform and regulatory configuration files (`*.pnvm`).

## Intel® Wi-Fi Integration

This section describes the recommended workflow for enabling and integrating Intel® Wi-Fi on the target platform. A high-level flow diagram is shown below.

![Integration workflow](../assets/images/integration-workflow.png)

### Hardware Integration Phase

During this phase, the platform firmware scans the PCIe bus. The PCIe root complex (RC) reads the vendor ID and device ID from the device configuration space and establishes the PCIe link between the host and the Intel® Wi-Fi endpoint. This phase does not involve the Intel® Wi-Fi driver or firmware; it is managed by the platform PCIe host controller.

Run the following command to verify that the module is detected and enumerated correctly:

```bash
lspci
```

The following is an example output:

```
6e:00.0 Network controller: Intel Corporation Device 2725
```

![PCIe detection output](../assets/images/pcie-detection-output.png)

- `6e:00.0` — The PCIe bus, device, and function (BDF) address.
- `8086` — Intel's PCI vendor ID.
- `2725` — The device ID of the installed Intel® Wi-Fi module. In this example, device ID 0x2725 identifies an Intel® Wi-Fi 6E AX210 module.

The following table lists the device IDs for the supported Intel® discrete Wi-Fi modules:

| Wi-Fi Device | Device ID |
|-------------|-----------|
| AX210 | 0x2725 |
| BE200 | 0x272b |

### Software Integration Phase

This phase describes how to integrate Intel® Wi-Fi software components—including Linux kernel drivers and firmware—into a non-x86 platform.

The Intel® Wi-Fi backport driver is a self-contained, out-of-tree kernel module package. It includes its own compatible `cfg80211` and `mac80211` wireless subsystem layers, allowing it to work independently of the kernel's built-in wireless stack. This makes it suitable for a wide range of kernel versions and vendor-customized kernels. The driver can be built either natively on the target platform or cross-compiled from an x86 host, depending on platform capability and development environment.

#### Install Prerequisites

Building the backport driver requires standard Linux kernel build tools, including a C compiler, `make`, `flex`, `bison`, `bc`, and the kernel header and cryptographic development libraries. Install these tools on the system that will perform the build: either the target platform for a native build or the x86 host for cross-compilation.

Cross-compilation also requires a toolchain for the target architecture.

For example, run the following commands to install the prerequisites on Ubuntu:

```bash
sudo apt update
sudo apt install git build-essential bc flex bison libssl-dev libelf-dev
```

For other distributions or building environments, install the equivalent packages using your platform's package manager.

!!! note "Network Connectivity"
    If an apt command or git clone operation fails because of a timeout, name-resolution error, or connection error, verify that the build system can reach the applicable package and source-code servers. Some network environments require proxy configuration; contact the network administrator for the required settings.

#### Build Methods

Choose the build method that best fits your platform:

| Method | Best For | Details |
|--------|----------|---------|
| [Native Build from Source](native-build.md) | Vendor-customized kernels | Build directly on the target platform |
| [Cross-Compilation from Source](cross-compile.md) | Embedded/resource-limited targets | Build on x86 host, deploy to target |

After building the driver, install the firmware as described in [Wi-Fi Firmware Installation](../firmware/installation.md).
