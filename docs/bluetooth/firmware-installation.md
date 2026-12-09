# Bluetooth Firmware Installation

Intel® Bluetooth firmware is published in the linux-firmware repository on kernel.org. AX210 and BE200 use different firmware files, so make sure the files for the installed module are on the target file system.

## Deploy Firmware Files

Place the Intel® Bluetooth firmware files (`*.sfi` and `*.ddc`) in `/lib/firmware/intel/` on the target file system. Use the following commands to obtain and deploy the firmware:

```bash
git clone https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git
cd linux-firmware/intel/
cp -rf ibt-*.* <target firmware path>
```

Where `<target firmware path>` is the `/lib/firmware/intel/` directory in the target root file system.

!!! note "Selecting a Firmware Release"
    By default, this clones the latest firmware. To use a specific release, check out the desired tag after cloning.

## Verify the Firmware

After rebooting, run the following commands to confirm that the firmware loaded and the controller is available:

```bash
sudo dmesg | grep -i bluetooth
bluetoothctl show
```

## Firmware Files

| File Pattern | Purpose |
|-------------|---------|
| `ibt-*.sfi` | Bluetooth controller firmware |
| `ibt-*.ddc` | Device-specific configuration data applied at runtime |
