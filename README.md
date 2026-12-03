# KernelForge Win11 SDK (WinUSB & UMDF 2.0 Reference)

Public C++ header definitions, `PnpLockdown=1` INF reference templates, and a lightweight Windows 11 HVCI (Core Isolation) static INF checker for hardware teams migrating off legacy Ring-0 WDM USB drivers.

- **Interactive Browser Synthesizer & Licensing:** [KernelForge Win11 Driver Studio](https://kernelforge-studio.pages.dev/)
- **Architecture Guide:** [Windows 11 HVCI-Safe WinUSB & UMDF 2.0 Driver Generator](https://kernelforge-studio.pages.dev/win11-hvci-winusb-umdf-driver-generator.html)

## Why User-Mode WinUSB / UMDF 2.0 on Windows 11

Windows 11 Memory Integrity (HVCI) blocks unsigned or non-compliant Ring-0 kernel binaries (`windrvr` / custom WDM filters). Moving USB bulk, interrupt, and high-polling-rate HID devices (1000Hz / 4000Hz / 8000Hz) to user-mode `MS_COMP_WINUSB` and UMDF 2.0 eliminates Ring-0 BSOD vectors while passing enterprise Core Isolation baselines.

## Repository Contents

| Path | Purpose |
|---|---|
| `include/KernelForgeBridge.h` | Public x64 C++ ABI header for the compiled KernelForge bridge DLL |
| `templates/winusb_hvci_sample.inf` | Reference Windows 11 `PnpLockdown=1` WinUSB INF template |
| `scripts/check_hvci_inf.py` | Zero-dependency Python linter that flags common HVCI / INF compliance gaps |

## Quickstart: Audit Your Existing `.inf` for Windows 11 HVCI

```bash
python scripts/check_hvci_inf.py templates/winusb_hvci_sample.inf
```

## Licensing

- **This Public SDK & Linter (`include/`, `templates/`, `scripts/`):** MIT License.
- **KernelForge Pro Synthesizer + Compiled x64 C++ Bridge DLL:**
  - **R&D Lab License:** `$129/mo` (up to 25 bench PCs)
  - **Production Line License:** `$1,439/yr` (up to 10,000 customer endpoints)
  - Full details at [kernelforge-studio.pages.dev](https://kernelforge-studio.pages.dev/)
