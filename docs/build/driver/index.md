# Wi-Fi Driver Integration

This phase describes how to integrate the Intel® Wi-Fi driver into a non-x86 platform.

The Intel® Wi-Fi backport driver is a self-contained, out-of-tree kernel module package. It includes its own compatible `cfg80211` and `mac80211` wireless subsystem layers, allowing it to work independently of the kernel's built-in wireless stack. This makes it suitable for a wide range of kernel versions and vendor-customized kernels. The driver can be built either natively on the target platform or cross-compiled from an x86 host, depending on platform capability and development environment.

## Install Prerequisites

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

## Build Methods

Choose the build method that best fits your platform:

| Method | Best For | Details |
|--------|----------|---------|
| [Native Build from Source](../native-build.md) | Vendor-customized kernels | Build directly on the target platform |
| [Cross-Compilation from Source](../cross-compile.md) | Embedded/resource-limited targets | Build on x86 host, deploy to target |

After building the driver, install the firmware as described in [Wi-Fi Firmware Installation](../../firmware/installation.md).
