%global _commit 4e4b30b6533c498a2a87061e455330afa20dd3b6

Name: kernel-pipa
ExclusiveArch: aarch64
Version: 7.1.7
Release: 16.pipa%{?dist}
Summary: AIO package for linux kernel, modules and headers for Xiaomi Pad 6 (pipa).
URL: https://github.com/rr1111/linux-pipa
Source1: %{url}/archive/%{_commit}/linux-pipa-%{_commit}.tar.gz
Source2: pipa.config
Patch0: nanosic-hex.patch
Patch1: ov13b10-selection-api.patch
Patch2: hi846-reset-seq.patch
Patch3: pipa-pps-charging.patch
Patch4: pipa-refresh-rates-hdr.patch
Patch5: dispcc-sm8250-pll1-fix.patch
Patch6: qcom-pmic-typec-suspend-pdphy-fixes.patch
Patch7: qcom-pm8150b-charger-sleep-pd-fixes.patch
Patch8: qcom-fg-charge-full-now.patch
Patch9: dwc3-qcom-legacy-skip-resume.patch
Patch10: qcom-pm8150b-taper-charging-status.patch
Patch11: bq2597x-pps-control.patch
Patch12: nt36523-shutdown-panel-follower-uaf.patch
Patch13: 0222-soc-qcom-smp2p-reset-inbound-state-only-on-restart.patch
Patch14: nanosic-803-async-resume.patch
Patch15: pipa-hi846-landscape-rotation.patch
Patch16: pipa-nt36532-double-tap-wake.patch
Patch17: nu1665-silence-pen-soc-log-spam.patch
Patch18: aw88261-cancel-start-work-and-quiet-pll-poll.patch
Patch19: nt36523-fix-probe-and-resume-wakelock-leak.patch
Patch20: hi846-add-hflip-vflip-controls.patch
Patch21: aw88261-fix-runtime-sysst-storm.patch
Patch22: nt36523-quiet-eprobe-defer.patch
License: GPL-2.0-only

BuildRequires: kmod, bash, coreutils, tar, git-core, which
BuildRequires: bzip2, xz, findutils, m4, perl-interpreter, perl-Carp, perl-devel, perl-generators, make, diffutils, gawk
BuildRequires: zstd
BuildRequires: gcc, binutils, redhat-rpm-config, hmaccalc, bison, flex, gcc-c++
BuildRequires: net-tools, hostname, bc, elfutils-devel
BuildRequires: dwarves
BuildRequires: python3
BuildRequires: python3-devel
BuildRequires: python3-pyyaml
BuildRequires: glibc-static
BuildRequires: rsync
BuildRequires: opencsd-devel >= 1.0.0
BuildRequires: openssl-devel

Requires: dracut
Requires: bash
Requires: coreutils
Requires: systemd
Requires: %{name}-core = %{version}-%{release}
Requires: %{name}-modules = %{version}-%{release}



%description
Mainline kernel for Xiaomi Pad 6 (pipa).

%prep
tar -xzf %{SOURCE1}
cd linux-pipa-%{_commit}
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1
%patch -P 3 -p1
%patch -P 4 -p1
%patch -P 5 -p1
%patch -P 6 -p1
%patch -P 7 -p1
%patch -P 8 -p1
%patch -P 9 -p1
%patch -P 10 -p1
%patch -P 11 -p1
%patch -P 12 -p1
%patch -P 13 -p1
%patch -P 14 -p1
%patch -P 15 -p1
%patch -P 16 -p1
%patch -P 17 -p1
%patch -P 18 -p1
%patch -P 19 -p1
%patch -P 20 -p1
%patch -P 21 -p1
%patch -P 22 -p1
cp %{SOURCE2} .config

%build
cd linux-pipa-%{_commit}
cp %{SOURCE2} .config
make olddefconfig

make EXTRAVERSION="-%{release}" -j%{_smp_build_ncpus} Image.gz modules dtbs

%install
cd linux-pipa-%{_commit}
kernel_version=$(make EXTRAVERSION="-%{release}" kernelrelease)

mkdir -p %{buildroot}/boot/
cp arch/arm64/boot/Image.gz %{buildroot}/boot/vmlinuz-$kernel_version
cp System.map %{buildroot}/boot/System.map-$kernel_version
cp .config %{buildroot}/boot/config-$kernel_version

make EXTRAVERSION="-%{release}" modules_install INSTALL_MOD_PATH=%{buildroot}/usr DEPMOD=true
cp arch/arm64/boot/dts/qcom/sm8250-xiaomi-pipa.dtb %{buildroot}/usr/lib/modules/$kernel_version/devicetree
ln -s ./devicetree %{buildroot}/usr/lib/modules/$kernel_version/dtb
cp arch/arm64/boot/Image.gz %{buildroot}/usr/lib/modules/$kernel_version/vmlinuz
make EXTRAVERSION="-%{release}" headers_install INSTALL_HDR_PATH=%{buildroot}/usr
rm -f %{buildroot}/usr/lib/modules/$kernel_version/build
rm -f %{buildroot}/usr/lib/modules/$kernel_version/source

%files


%package core
License: GPL-2.0-only
Summary: AIO package for linux kernel, modules and headers for Xiaomi Pad 6 (pipa).


%description core
Mainline kernel for Xiaomi Pad 6 (pipa).

%files core
/boot/System.map-%{version}-%{release}
/boot/config-%{version}-%{release}
/boot/vmlinuz-%{version}-%{release}

%posttrans core
/sbin/depmod -a %{version}-%{release}
dracut -f --kver %{version}-%{release} /usr/lib/modules/%{version}-%{release}/initramfs.img
kernel-install add %{version}-%{release} /usr/lib/modules/%{version}-%{release}/vmlinuz /usr/lib/modules/%{version}-%{release}/initramfs.img


%postun core
kernel-install remove %{version}-%{release} /usr/lib/modules/%{version}-%{release}/vmlinuz


%package modules
License: GPL-2.0-only
Summary: AIO package for linux kernel, modules and headers for Xiaomi Pad 6 (pipa).
Requires: %{name}-core = %{version}-%{release}

%description modules
Mainline kernel for Xiaomi Pad 6 (pipa).

%files modules
/usr/lib/modules/%{version}-%{release}/

%package headers
License: GPL-2.0-only
Summary: AIO package for linux kernel, modules and headers for Xiaomi Pad 6 (pipa).

%description headers
Mainline kernel headers for Xiaomi Pad 6 (pipa).

%files headers
/usr/include/
