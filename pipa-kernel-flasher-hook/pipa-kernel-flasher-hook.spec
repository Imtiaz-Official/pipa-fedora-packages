Name: pipa-kernel-flasher-hook
Version: 1.3
Release: 1
Summary: Slot-safe kernel flasher hook for the Xiaomi Pad 6
Source1: 99-android-boot.install
License: MIT
BuildArch: noarch

Requires: bash
Requires: coreutils
Requires: util-linux
Requires: android-tools
Requires: dracut
Requires: qbootctl

%description
Slot-safe kernel-install hook that builds and flashes the Android boot image
for the active Fedora slot on Xiaomi Pad 6 (pipa), guarding against overwriting
Android boot_a in dual-boot layouts and flushing writes before offline reboots.

%install
install -Dm0755 "%{SOURCE1}" "%{buildroot}/usr/lib/kernel/install.d/99-android-boot.install"

%files
/usr/lib/kernel/install.d/99-android-boot.install
