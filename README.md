# Intel® Wireless Integration Guide for Non-x86 Platforms

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![GitHub Pages](https://img.shields.io/badge/docs-GitHub%20Pages-blue)](https://intel.github.io/Intel-wireless/)

This repository provides documentation, patches, and integration guidance for enabling Intel® wireless modules (Wi-Fi and Bluetooth) on non-x86 platforms (ARM, RISC-V). It is intended for system architects and software engineers integrating Intel® wireless modules into embedded and SoC-based systems.

## 📖 Documentation

Full documentation is available at: **[intel.github.io/Intel-wireless](https://intel.github.io/Intel-wireless/)**

## Topics Covered

- **Hardware Considerations** — PCIe Root Complex considerations for Wi-Fi (MSI-X, de-emphasis, relaxed ordering, tags, No Snoop)
- **Wi-Fi Driver Build Methods** — Native build from source and cross-compilation
- **Wi-Fi Firmware Installation** — Deploying `*.ucode` and `*.pnvm` files to the target
- **Bluetooth Integration** — Kernel driver configuration, firmware (`*.sfi`, `*.ddc`), BlueZ
- **Platform-Specific Guidance** — NVIDIA Jetson (Orin, Thor)
- **Wi-Fi Configuration** — UEFI variables, ACPI methods, Device Tree
- **Troubleshooting** — Wi-Fi and Bluetooth log collection, FAQ

## Repository Structure

```
Intel-wireless/
├── docs/                          # Documentation source (Markdown)
│   ├── index.md                   # Home page
│   ├── getting-started/           # Hardware considerations
│   ├── build/                     # Wi-Fi integration, native build, cross-compilation
│   ├── firmware/                  # Wi-Fi firmware installation
│   ├── bluetooth/                 # Bluetooth integration
│   ├── platforms/                 # Platform-specific guides
│   │   └── jetson/                #   NVIDIA Jetson specifics
│   ├── configuration/             # Wi-Fi configuration settings
│   ├── troubleshooting/           # Debugging, log collection, FAQ
│   └── releases/                  # Release notes per signed build
├── patches/                       # Patches not yet upstream (GPL-2.0-only)
├── mkdocs.yml                     # MkDocs site configuration
└── .github/workflows/             # CI/CD for GitHub Pages
```

## Building the Documentation Locally

```bash
pip install mkdocs mkdocs-material
mkdocs serve
```

Then open [http://localhost:8000/Intel-wireless/](http://localhost:8000/Intel-wireless/) in your browser.

## Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

## Security

To report a security vulnerability, please refer to [SECURITY.md](SECURITY.md).

## License

Documentation in this repository is licensed under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).
Patches and code are licensed under [GPL-2.0-only](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) (inheriting from the upstream Linux kernel).
