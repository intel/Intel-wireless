# Frequently Asked Questions (FAQ)

## Q: Why does cross-compiling the backport driver produce the following kconf error: `./kconf/conf: 1: Syntax error: "(" unexpected`. What is the cause and resolution?

In several non-x86 SoC SDKs that are based on Poky/Yocto, it is necessary to run the required steps to set up the cross-compilation environment. Those steps overwrite important Makefile variables. This causes the compilation of the kconf component to fail in the host machine. To resolve the problem, unset those environment variables:

```bash
unset CC CXX LD CFLAGS CXXFLAGS LDFLAGS
```

Then re-run the build commands.

## Q: On NVIDIA Jetson Thor, why does the driver fail with `HW_REV=0xFFFFFFFF, PCI issues?` and a `MalfTLP` error?

The kernel does not disable PCIe No Snoop and Relaxed Ordering on the root port above the Intel® Wi-Fi 7 BE200 module. The root port rejects the completions returned by the module, and the PCIe link remains down until the system is rebooted. Apply the kernel change described in [Intel® Wi-Fi 7 BE200 on NVIDIA Jetson Thor](../platforms/jetson/index.md#intel-wi-fi-7-be200-on-nvidia-jetson-thor).
