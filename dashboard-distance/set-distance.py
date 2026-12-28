#!/usr/bin/env python3
"""Set the Steam Frame's default Steam window distance, in metres.

Usage: sudo python3 set-distance.py [metres]    (default 0.66; stock is 1.15)
Takes effect after a reboot from the headset menu. Rerun after an update undoes it.
"""
import re, subprocess, sys

PATH = "/opt/steamvr/resources/webinterface/dashboard/systemui.js"
PATTERN = re.compile(rb"(\[\w+\.eod\.VRGamepadUI\]:)(\d*\.?\d+)")

def main():
    metres = float(sys.argv[1]) if len(sys.argv) > 1 else 0.66
    if not 0.3 <= metres <= 4:
        sys.exit("Distance must be between 0.3 and 4 metres.")
    path = sys.argv[2] if len(sys.argv) > 2 else PATH
    with open(path, "rb") as f:
        data = f.read()
    found = PATTERN.findall(data)
    if len(found) != 1:
        sys.exit(f"Expected one distance value, found {len(found)}; SteamVR changed. Nothing written.")
    new = PATTERN.sub(lambda m: m[1] + f"{metres:g}".encode(), data)
    # SteamOS keeps the system partition read-only; unlock it only if it is locked.
    locked = path == PATH and b"ro=true" in subprocess.run(
        ["btrfs", "property", "get", "/", "ro"], capture_output=True).stdout
    if locked:
        subprocess.run(["steamos-readonly", "disable"], check=True)
    try:
        with open(path, "wb") as f:
            f.write(new)
    finally:
        if locked:
            subprocess.run(["steamos-readonly", "enable"], check=True)
    print(f"Distance: {found[0][1].decode()} -> {metres:g} m.\nTo apply, reboot the Frame from the menu in the headset.")

if __name__ == "__main__":
    main()
