# Wi-Fi Firmware Installation

This page applies to the "Native Build from Source" and "Cross-Compilation from Source" methods. For Bluetooth firmware, refer to [Bluetooth Software Integration](../bluetooth/software-integration.md#firmware-installation-for-bluetooth).

## Deploy Firmware Files

Place the Intel® Wi-Fi firmware files in `/lib/firmware/` on the target file system. Use the following commands to obtain and deploy the firmware:

```bash
git clone https://git.kernel.org/pub/scm/linux/kernel/git/iwlwifi/linux-firmware.git
cd linux-firmware/intel/iwlwifi
cp -rf iwlwifi-*.* <target firmware path>
```

Where `<target firmware path>` is the firmware folder in the target root file system (typically `/lib/firmware/`).

!!! note "Selecting a Firmware Release"
    By default, this clones the latest firmware. To use a specific release, check out the desired tag after cloning: `git checkout <tag>` (e.g., `git checkout iwlwifi-fw-2026-03-17`).

## Firmware Files

| File Pattern | Purpose |
|-------------|---------|
| `iwlwifi-*.ucode` | Wi-Fi firmware binary |
| `*.pnvm` | Platform and regulatory configuration data |
