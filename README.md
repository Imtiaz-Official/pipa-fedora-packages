# pipa-fedora-packages

RPM specs and patches for **Xiaomi Pad 6 (`pipa`, SM8250)** on Fedora 45 (`Imtiaz-Official` fork of [`rr1111/pipa-fedora-packages`](https://github.com/rr1111/pipa-fedora-packages)).

## Included Packages & Patches
- **`kernel` (`kernel-pipa`, `7.1.7`):**
  - Kernel base source: [`rr1111/linux-pipa`](https://github.com/rr1111/linux-pipa) (based on [`pipadb/linux`](https://github.com/pipadb/linux/))
  - `ov13b10-selection-api.patch`: V4L2 selection API support + `CONFIG_VIDEO_OV13B10=m` for rear camera `libcamera`
  - `hi846-reset-seq.patch`: `hi846` front-camera reset GPIO sequencing fix
  - `pipa-pps-charging.patch`: 9.5V Xiaomi PPS (`sc8551`) fast-charging DTOs
  - `nanosic-hex.patch`: Xiaomi keyboard/folio support
- **`libcamera` (`0.7.2`):**
  - `0003-libipa-Add-OV13B10-and-Hi846-camera-sensor-helpers.patch`
  - `0004-libcamera-sensor-Add-OV13B10-sensor-properties.patch`
- **`pipa-metapkg`:** Pulls `kernel-pipa`, `xiaomi-pipa-firmware`, `pipa-dracut`, `pipa-sound-conf`, `bootmac`, `pipa-sensors`, `pipa-sensor-restart`, `pipa-kernel-flasher-hook`, and `qbootctl`.
- **`pipa-sound-conf` & `pipa-sensor-restart`:** PipeWire/ALSA UCM routing (`aw88261` x4 + `wcd938x`) and post-suspend sensor restart hook.
