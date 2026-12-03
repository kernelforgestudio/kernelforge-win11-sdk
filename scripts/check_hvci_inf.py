#!/usr/bin/env python3
"""check_hvci_inf.py - Lightweight Windows 11 HVCI / WinUSB INF Static Linter (MIT)"""
import pathlib, re, sys
def audit_inf(path: pathlib.Path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    errors, warnings = [], []
    if not re.search(r"^\s*PnpLockdown\s*=\s*1\b", text, re.I | re.M):
        errors.append("Missing 'PnpLockdown = 1' in [Version] (required for Windows 11 driver isolation).")
    if not re.search(r"^\s*CatalogFile\s*=\s*\S+\.cat\b", text, re.I | re.M):
        errors.append("Missing 'CatalogFile = <name>.cat' in [Version] (required for attestation/WHQL signing).")
    if not re.search(r"USB\\VID_[0-9A-F]{4}&PID_[0-9A-F]{4}", text, re.I):
        warnings.append("No standard 'USB\\VID_xxxx&PID_xxxx' hardware ID detected.")
    if re.search(r"^\s*ServiceType\s*=\s*1\b", text, re.I | re.M) and not re.search(r"winusb\.inf", text, re.I):
        warnings.append("Ring-0 kernel ServiceType=1 detected without WinUSB delegation.")
    if not re.search(r"winusb\.inf|WUDFRd", text, re.I):
        warnings.append("Neither WinUSB (winusb.inf) nor UMDF 2.0 (WUDFRd) reference found.")
    if not re.search(r"DeviceInterfaceGUIDs", text, re.I):
        warnings.append("No DeviceInterfaceGUIDs registry entry found.")
    return errors, warnings
def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python scripts/check_hvci_inf.py <path-to-file.inf>")
        return 2
    p = pathlib.Path(sys.argv[1])
    if not p.is_file():
        print(f"ERROR: File not found: {p}")
        return 2
    errors, warnings = audit_inf(p)
    print(f"Audited: {p.name}")
    for e in errors: print(f"  [FAIL] {e}")
    for w in warnings: print(f"  [WARN] {w}")
    if not errors and not warnings: print("  [PASS] Windows 11 HVCI / WinUSB static checks passed (0 errors, 0 warnings).")
    return 1 if errors else 0
if __name__ == "__main__":
    raise SystemExit(main())
