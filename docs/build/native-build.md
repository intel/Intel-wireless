# Build Method 1: Native Build from Source

This method involves compiling the backport driver from source directly on the target platform. It provides more flexibility and is suitable for platforms running a vendor-customized Linux kernel.

## Clone and Build

--8<-- "release.md:note"

To clone and build the driver, run these commands:

```bash
--8<-- "release.md:clone"
cd backport-iwlwifi
make defconfig-iwlwifi-public
make -j$(nproc)
```

## Install

After the build is completed successfully, install the driver modules and update the module dependency database:

```bash
sudo make install
sudo depmod -a
```

## Firmware

For firmware installation, refer to the [Wi-Fi Firmware Installation](../firmware/installation.md) page.
