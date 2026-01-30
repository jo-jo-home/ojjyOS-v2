#!/bin/bash
#
# ojjyOS v2 Custom Kernel Build Script
# Made by Jonas Lee
#
# This script downloads, configures, and builds a custom Linux kernel
# optimized for ojjyOS v2 desktop use in VirtualBox.
#

set -e

# Configuration
KERNEL_VERSION="6.6.70"  # LTS version
KERNEL_MAJOR="6.6"
KERNEL_URL="https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-${KERNEL_VERSION}.tar.xz"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_DIR="$SCRIPT_DIR/build"
JOBS=$(nproc)

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${BLUE}"
echo "╔════════════════════════════════════════════════════════════╗"
echo "║         ojjyOS v2 Custom Kernel Builder                    ║"
echo "║         Kernel Version: $KERNEL_VERSION                         ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# Check if running as root
if [[ $EUID -eq 0 ]]; then
   echo -e "${RED}Warning: Running as root. The kernel will be built but not installed.${NC}"
fi

# Install build dependencies
echo -e "${CYAN}[1/6] Installing build dependencies...${NC}"
if command -v apt &> /dev/null; then
    sudo apt-get update
    sudo apt-get install -y \
        build-essential \
        libncurses-dev \
        bison \
        flex \
        libssl-dev \
        libelf-dev \
        bc \
        dwarves \
        wget \
        xz-utils \
        cpio \
        kmod
elif command -v dnf &> /dev/null; then
    sudo dnf install -y \
        gcc \
        make \
        ncurses-devel \
        bison \
        flex \
        openssl-devel \
        elfutils-libelf-devel \
        bc \
        dwarves \
        wget \
        xz \
        cpio \
        kmod
fi

# Create build directory
echo -e "${CYAN}[2/6] Setting up build directory...${NC}"
mkdir -p "$BUILD_DIR"
cd "$BUILD_DIR"

# Download kernel source
if [ ! -f "linux-${KERNEL_VERSION}.tar.xz" ]; then
    echo -e "${CYAN}[3/6] Downloading Linux kernel ${KERNEL_VERSION}...${NC}"
    wget "$KERNEL_URL"
else
    echo -e "${CYAN}[3/6] Kernel source already downloaded.${NC}"
fi

# Extract kernel source
if [ ! -d "linux-${KERNEL_VERSION}" ]; then
    echo -e "${CYAN}[4/6] Extracting kernel source...${NC}"
    tar xf "linux-${KERNEL_VERSION}.tar.xz"
else
    echo -e "${CYAN}[4/6] Kernel source already extracted.${NC}"
fi

cd "linux-${KERNEL_VERSION}"

# Apply ojjyOS kernel configuration
echo -e "${CYAN}[5/6] Applying ojjyOS kernel configuration...${NC}"

# Start with Debian's default config if available, otherwise use defconfig
if [ -f "/boot/config-$(uname -r)" ]; then
    cp "/boot/config-$(uname -r)" .config
    echo "Based on current running kernel config"
else
    make defconfig
    echo "Using default x86_64 config"
fi

# Apply ojjyOS customizations using scripts/config
./scripts/config --set-str LOCALVERSION "-ojjyos-v2"

# Desktop responsiveness
./scripts/config --enable PREEMPT
./scripts/config --disable PREEMPT_VOLUNTARY
./scripts/config --disable PREEMPT_NONE
./scripts/config --set-val HZ 1000
./scripts/config --enable HZ_1000
./scripts/config --disable HZ_250
./scripts/config --disable HZ_300
./scripts/config --disable HZ_100

# Dynamic ticks for power efficiency
./scripts/config --enable NO_HZ_IDLE
./scripts/config --enable HIGH_RES_TIMERS

# VirtualBox guest support
./scripts/config --module VBOXGUEST
./scripts/config --module DRM_VBOXVIDEO
./scripts/config --enable DRM
./scripts/config --enable DRM_KMS_HELPER
./scripts/config --enable FB
./scripts/config --enable FRAMEBUFFER_CONSOLE

# Virtio drivers (for other hypervisors too)
./scripts/config --module VIRTIO
./scripts/config --module VIRTIO_PCI
./scripts/config --module VIRTIO_BALLOON
./scripts/config --module VIRTIO_BLK
./scripts/config --module VIRTIO_NET
./scripts/config --module VIRTIO_CONSOLE

# Sound (important for desktop)
./scripts/config --module SND
./scripts/config --module SND_HDA_INTEL
./scripts/config --module SND_HDA_CODEC_REALTEK
./scripts/config --module SND_HDA_GENERIC
./scripts/config --module SND_USB_AUDIO

# USB support
./scripts/config --enable USB
./scripts/config --module USB_XHCI_HCD
./scripts/config --module USB_EHCI_HCD
./scripts/config --module USB_OHCI_HCD
./scripts/config --module USB_STORAGE

# Filesystem support
./scripts/config --enable EXT4_FS
./scripts/config --enable BTRFS_FS
./scripts/config --module NTFS3_FS
./scripts/config --module VFAT_FS
./scripts/config --module EXFAT_FS
./scripts/config --module FUSE_FS

# Network
./scripts/config --module E1000
./scripts/config --module E1000E
./scripts/config --module R8169
./scripts/config --module IWLWIFI

# Disable debugging for smaller/faster kernel
./scripts/config --disable DEBUG_INFO
./scripts/config --disable DEBUG_INFO_DWARF4
./scripts/config --disable DEBUG_INFO_DWARF5
./scripts/config --enable DEBUG_INFO_NONE
./scripts/config --disable KGDB
./scripts/config --disable DEBUG_KERNEL
./scripts/config --disable PROFILING

# Security (keep reasonable defaults)
./scripts/config --enable SECURITY
./scripts/config --enable SECURITY_SELINUX
./scripts/config --enable SECURITY_APPARMOR
./scripts/config --set-str DEFAULT_SECURITY "apparmor"

# Update config to resolve dependencies
make olddefconfig

echo -e "${CYAN}[6/6] Building kernel...${NC}"
echo "This will take 15-60 minutes depending on your CPU..."
echo "Using $JOBS parallel jobs"

# Build the kernel
make -j$JOBS bzImage
make -j$JOBS modules

echo -e "${GREEN}"
echo "╔════════════════════════════════════════════════════════════╗"
echo "║              KERNEL BUILD SUCCESSFUL!                      ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

echo ""
echo "Kernel image: $BUILD_DIR/linux-${KERNEL_VERSION}/arch/x86/boot/bzImage"
echo "Config file:  $BUILD_DIR/linux-${KERNEL_VERSION}/.config"
echo ""
echo "To install the kernel on a Debian system:"
echo "  sudo make modules_install"
echo "  sudo make install"
echo ""
echo "To create a .deb package:"
echo "  make -j$JOBS bindeb-pkg"
echo ""

# Copy config to parent directory for reference
cp .config "$SCRIPT_DIR/ojjyos-kernel-config"
echo "Kernel config saved to: $SCRIPT_DIR/ojjyos-kernel-config"
