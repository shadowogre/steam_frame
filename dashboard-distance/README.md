# dashboard-distance

Changes how far away the Steam window opens on the Steam Frame. Stock is 1.15 m.

```bash
sudo python3 set-distance.py        # 0.66 m
sudo python3 set-distance.py 0.9    # any value from 0.3 to 4
sudo python3 set-distance.py 1.15   # back to stock
```

Then reboot the Frame from the menu in the headset.

This edits a SteamVR file (`systemui.js`), unlocking the read-only system partition
for the write and locking it again. It is unsupported by Valve, and an update may
undo it; run the command again if so. It sets a default distance and does not
remember where you last dragged the window.
