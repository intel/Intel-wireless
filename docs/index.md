# Guidance for Integrating Intel® Wireless into Non‑x86 Platforms

## Introduction

### Scope of The Document

This document provides guidance for integrating Intel® wireless solutions, including Wi-Fi and Bluetooth, into non-x86 platforms. It covers hardware considerations, software integration, platform configuration, and debugging. The intended audience includes system architects and software engineers responsible for integrating Intel® wireless modules into non-x86 system-on-chip (SoC) platforms. Platform-specific reference designs and validation results are outside the scope of this document.

### Hardware Support Scope

The hardware scope includes the following Intel® discrete wireless modules. Each module uses a standard PCIe interface for Wi-Fi and a USB interface for Bluetooth:

- Intel® Wi-Fi 7 BE200
- Intel® Wi-Fi 6E AX210

### Software Support Scope

The software scope includes Linux-based operating systems. Intel provides the Wi-Fi and Bluetooth drivers and firmware required for customer integration. However, Intel is not responsible for maintaining platform-specific Linux kernels or platform-specific kernel modifications.

## About Wireless Driver and Firmware

Intel® wireless modules support both Wi-Fi and Bluetooth, and both functions are natively supported in Linux. Intel upstreams the Wi-Fi and Bluetooth drivers to the Linux kernel and publishes the corresponding firmware in the linux-firmware repository on kernel.org. This allows customers to integrate Intel® wireless modules without proprietary driver packages.

Intel also provides a Wi-Fi backport driver that supports multiple kernel versions. This driver benefits customers who need newer Wi-Fi driver features on older kernels. Bluetooth has no backport driver; the Bluetooth drivers are built from the platform kernel source. This guide covers integrating the Intel® Wi-Fi backport driver ([Wi-Fi Integration](build/index.md)) and Intel® Bluetooth ([Bluetooth Integration](bluetooth/index.md)).

## Quick Links

- [Hardware Considerations](getting-started/hardware-requirements.md) — PCIe Root Complex considerations for Wi-Fi
- [Wi-Fi Integration](build/index.md) — Wi-Fi software stack and hardware integration
- [Wi-Fi Driver Integration](build/driver/index.md) — Native build or cross-compilation from source
- [Wi-Fi Firmware Installation](firmware/installation.md) — Deploy Wi-Fi firmware to target
- [Bluetooth Integration](bluetooth/index.md) — Bluetooth driver, firmware, and BlueZ
- [Platform Guides](platforms/jetson/index.md) — NVIDIA Jetson
- [Wi-Fi Configuration](configuration/index.md) — UEFI, ACPI, and Device Tree settings
- [Debugging](troubleshooting/index.md) — Wi-Fi and Bluetooth log collection and support
