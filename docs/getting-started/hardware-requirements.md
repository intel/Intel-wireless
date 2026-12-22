# Hardware Considerations

Intel® wireless modules connect to the host processor through a standard PCIe interface for Wi-Fi and a USB interface for Bluetooth. This page currently applies to Wi-Fi only. For the Bluetooth USB connection, refer to [Bluetooth Hardware Integration Phase](../bluetooth/index.md#hardware-integration-phase).

## PCIe Root Complex Considerations for Wi-Fi

Intel® Wi-Fi functions as a PCIe endpoint and is designed to comply with the applicable PCIe specifications. A platform should operate correctly when its interface design and implementation meet these requirements. However, PCIe root complexes (RCs) may differ in their capabilities and constraints. The following table summarizes the key PCIe RC capabilities required to support the listed Intel® Wi-Fi modules. The subsequent sections provide additional details.

Please consult your SoC/platform vendor for the information about PCIe root complex.

### PCIe Root Complex Capabilities Summary

| Capability | AX210 | BE200 |
|-----------|:-----:|:-----:|
| MSI-X interrupt support | ✓ | ✓ |
| PCIe de-emphasis control | ✓ | ✓ |
| PCIe relaxed ordering control | ✓ | ✓ |
| PCIe 5-bit tag support | ✓ | ✓ |
| Disable No Snoop | — | ✓ |

### MSI‑X Interrupt Support

Intel® Wi-Fi uses PCIe MSI-X (Message Signaled Interrupts Extended) for interrupt handling. The driver does not support legacy line-based (INTx) interrupts. Because MSI-X support is optional for PCIe Gen2 platforms, verify that the platform root complex and interrupt controller support MSI-X.

To verify that the platform supports and enables MSI-X, run the following command:

```bash
sudo lspci -vvv
```

In the output for the Intel® Wi-Fi device, verify that the MSI-X capability line shows `Enable+`.

### PCIe De‑emphasis Control

For PCIe Gen2 operation, Intel recommends disabling PCIe de-emphasis on the link to the Intel® Wi-Fi module. This configuration helps prevent PCIe device enumeration issues.

### PCIe Relaxed Ordering Control

Intel® Wi-Fi does not support PCIe relaxed ordering. For PCIe Gen2 configurations, make sure relaxed ordering is disabled in the PCIe root complex.

### PCIe 5‑Bit Tag Support

Intel® Wi-Fi supports only 5-bit tags. Some PCIe root complexes enable 8-bit or 10-bit tags by default. If either capability is enabled, disable 8-bit and 10-bit tag support.

### No Snoop Support Limitation

Intel® Wi-Fi 7 BE200 does not support the PCIe No Snoop attribute. Make sure No Snoop is disabled in the PCIe root complex (RC).

Some platforms require a Linux kernel change to disable No Snoop on the root port. For NVIDIA Jetson Thor, refer to [Intel® Wi-Fi 7 BE200 on NVIDIA Jetson Thor](../platforms/jetson/index.md#intel-wi-fi-7-be200-on-nvidia-jetson-thor).
