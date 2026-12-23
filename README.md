<div align="center">

# `pipa-fedora-packages`

**RPM Specs & Hardware Patches for Xiaomi Pad 6 (`pipa` / SM8250) on Fedora 45**

[![Fedora 45](https://img.shields.io/badge/Fedora-45%20aarch64-51A2DA?style=for-the-badge&logo=fedora&logoColor=white)](https://fedoraproject.org/)
[![Kernel](https://img.shields.io/badge/kernel--pipa-7.1.7-2EA44F?style=for-the-badge&logo=linux&logoColor=white)](./kernel/)
[![libcamera](https://img.shields.io/badge/libcamera-0.7.2%20SoftISP-FF6900?style=for-the-badge)](./libcamera/)

</div>

Forked from [`rr1111/pipa-fedora-packages`](https://github.com/rr1111/pipa-fedora-packages) and maintained for [`Imtiaz-Official/pipa-fedora-builder-45`](https://github.com/Imtiaz-Official/pipa-fedora-builder-45).

---

## Packages & Patches

| Package | Contents |
| :--- | :--- |
| **[`kernel/`](./kernel/)** | `kernel-pipa` (`7.1.7`, based on [`rr1111/linux-pipa`](https://github.com/rr1111/linux-pipa) / [`pipadb/linux`](https://github.com/pipadb/linux/)) with `ov13b10-selection-api.patch` + `CONFIG_VIDEO_OV13B10=m`, `hi846-reset-seq.patch`, `pipa-pps-charging.patch` (9.5V `sc8551` DTOs), and `nanosic-hex.patch`. |
| **[`libcamera/`](./libcamera/)** | Patches for Fedora `libcamera v0.7.2` SoftISP: `0003-libipa-Add-OV13B10-and-Hi846-camera-sensor-helpers.patch` and `0004-libcamera-sensor-Add-OV13B10-sensor-properties.patch`. |
| **[`pipa-metapkg/`](./pipa-metapkg/)** | Meta-package pulling `kernel-pipa`, `xiaomi-pipa-firmware`, `pipa-dracut`, `pipa-sound-conf`, `bootmac`, `pipa-sensors`, `pipa-sensor-restart`, `pipa-kernel-flasher-hook`, and `qbootctl`. |
| **[`pipa-sound-conf/`](./pipa-sound-conf/)** | PipeWire / ALSA UCM audio profiles (`aw88261` quad speakers, `wcd938x` headset & top-side mics, HDMI). |
| **[`pipa-sensor-restart/`](./pipa-sensor-restart/)** | `systemd-sleep` hook restarting `hexagonrpcd-sdsp` and `iio-sensor-proxy` after resume. |
