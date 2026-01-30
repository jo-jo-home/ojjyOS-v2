#!/bin/bash
#
# ojjyOS v2 ISO Build Script
# Made by Jonas Lee
#
# This script builds a bootable ojjyOS v2 ISO using Debian live-build
#

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_DIR="$SCRIPT_DIR/build"
OUTPUT_DIR="$SCRIPT_DIR/output"
CONFIG_DIR="$SCRIPT_DIR/config"

OJJYOS_VERSION="2.0.0"
BUILD_DATE=$(date +%Y%m%d)
CODENAME="BlueWave"

echo -e "${BLUE}"
echo "╔═══════════════════════════════════════════════════════════╗"
echo "║                                                           ║"
echo "║     ██████╗      ██╗██╗██╗   ██╗ ██████╗ ███████╗        ║"
echo "║    ██╔═══██╗     ██║██║╚██╗ ██╔╝██╔═══██╗██╔════╝        ║"
echo "║    ██║   ██║     ██║██║ ╚████╔╝ ██║   ██║███████╗        ║"
echo "║    ██║   ██║██   ██║██║  ╚██╔╝  ██║   ██║╚════██║        ║"
echo "║    ╚██████╔╝╚█████╔╝██║   ██║   ╚██████╔╝███████║        ║"
echo "║     ╚═════╝  ╚════╝ ╚═╝   ╚═╝    ╚═════╝ ╚══════╝        ║"
echo "║                                                           ║"
echo "║              Version 2 ISO Builder                        ║"
echo "║              Made by Jonas Lee                            ║"
echo "║                                                           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo -e "${NC}"

# Check if running as root
if [[ $EUID -ne 0 ]]; then
   echo -e "${RED}Error: This script must be run as root (use sudo)${NC}"
   exit 1
fi

# Check if running on Debian/Ubuntu
if ! command -v apt &> /dev/null; then
    echo -e "${RED}Error: This script requires a Debian-based system${NC}"
    exit 1
fi

echo -e "${CYAN}[1/8] Installing build dependencies...${NC}"
apt-get update
apt-get install -y \
    live-build \
    debootstrap \
    squashfs-tools \
    xorriso \
    isolinux \
    syslinux-efi \
    grub-pc-bin \
    grub-efi-amd64-bin \
    mtools \
    dosfstools \
    rsync \
    git \
    curl \
    wget

echo -e "${CYAN}[2/8] Cleaning previous build...${NC}"
rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR"
mkdir -p "$OUTPUT_DIR"
cd "$BUILD_DIR"

echo -e "${CYAN}[3/8] Configuring live-build...${NC}"

# Initialize live-build configuration
lb config \
    --architecture amd64 \
    --distribution bookworm \
    --archive-areas "main contrib non-free non-free-firmware" \
    --bootappend-live "boot=live components quiet splash" \
    --bootappend-install "quiet" \
    --binary-images iso-hybrid \
    --bootloaders "grub-efi,syslinux" \
    --checksums sha256 \
    --clean \
    --debian-installer live \
    --debian-installer-gui true \
    --firmware-binary true \
    --firmware-chroot true \
    --image-name "ojjyos-v2" \
    --iso-application "ojjyOS v2" \
    --iso-preparer "Jonas Lee" \
    --iso-publisher "ojjyOS Project" \
    --iso-volume "ojjyOS v2 $OJJYOS_VERSION" \
    --linux-packages "linux-image linux-headers" \
    --memtest none \
    --security true \
    --updates true \
    --apt-recommends true \
    --cache true

echo -e "${CYAN}[4/8] Copying package lists...${NC}"
cp "$CONFIG_DIR/package-lists/"*.list.chroot config/package-lists/ 2>/dev/null || true

# Create main package list if not exists
if [ ! -f config/package-lists/ojjyos.list.chroot ]; then
    cat > config/package-lists/ojjyos.list.chroot << 'EOF'
# ojjyOS v2 Package List
# Core Desktop Environment
xfce4
xfce4-goodies
xfce4-terminal
xfce4-whiskermenu-plugin
xfce4-pulseaudio-plugin
xfce4-clipman-plugin
xfce4-screenshooter
xfce4-taskmanager
xfce4-power-manager
thunar
thunar-archive-plugin
thunar-volman

# Display Manager
lightdm
lightdm-gtk-greeter
lightdm-gtk-greeter-settings
slick-greeter

# Dock
plank

# Compositor
picom

# App Launcher
rofi

# Audio
pulseaudio
pavucontrol
alsa-utils

# Network
network-manager
network-manager-gnome

# Bluetooth
blueman
pulseaudio-module-bluetooth

# Printing
cups
system-config-printer

# Graphics & Theming
gtk2-engines-murrine
gtk2-engines-pixbuf
papirus-icon-theme
fonts-noto
fonts-liberation2
fonts-dejavu
lxappearance

# File Management
gvfs
gvfs-backends
gvfs-fuse
file-roller
p7zip-full
unzip
unrar

# Web Browser
firefox-esr

# Text Editor
mousepad
geany

# Image Viewer
ristretto
gpicview

# Media
vlc
ffmpeg

# PDF
evince

# System Tools
gparted
gnome-disk-utility
htop
neofetch
inxi
lshw

# Terminal Tools
bash-completion
nano
vim-tiny
curl
wget
git
rsync
openssh-client

# VirtualBox Guest Support
virtualbox-guest-x11
virtualbox-guest-utils
virtualbox-guest-dkms

# Installer
calamares
calamares-settings-debian

# Polkit
policykit-1-gnome

# Miscellaneous
xdg-utils
xdg-user-dirs
xdg-user-dirs-gtk
dbus-x11
at-spi2-core
zenity
yad
notification-daemon
dunst
libnotify-bin

# Python for custom apps
python3
python3-gi
python3-gi-cairo
gir1.2-gtk-3.0
gir1.2-webkit2-4.1

# Plymouth boot splash
plymouth
plymouth-themes
EOF
fi

echo -e "${CYAN}[5/8] Setting up hooks...${NC}"
mkdir -p config/hooks/live
mkdir -p config/hooks/normal

# Copy chroot hook
cp "$SCRIPT_DIR/hooks/0500-ojjyos-setup.hook.chroot" config/hooks/normal/ 2>/dev/null || \
cat > config/hooks/normal/0500-ojjyos-setup.hook.chroot << 'HOOKEOF'
#!/bin/bash
# ojjyOS v2 Chroot Setup Hook
set -e

echo ">>> Setting up ojjyOS v2 customizations..."

# Create ojjyOS user directories structure
mkdir -p /etc/skel/.config/{xfce4,plank,picom,rofi,gtk-3.0,autostart}
mkdir -p /etc/skel/.local/share/{applications,icons,themes}
mkdir -p /etc/skel/Documents
mkdir -p /etc/skel/Downloads
mkdir -p /etc/skel/Pictures/Wallpapers
mkdir -p /etc/skel/Music
mkdir -p /etc/skel/Videos

# Set hostname
echo "ojjyos" > /etc/hostname

# Create ojjyOS release info
cat > /etc/ojjyos-release << EOF
DISTRIB_ID="ojjyOS"
DISTRIB_RELEASE="2.0.0"
DISTRIB_CODENAME="BlueWave"
DISTRIB_DESCRIPTION="ojjyOS v2 (BlueWave)"
BUILT_BY="Jonas Lee"
BUILD_DATE="$(date +%Y-%m-%d)"
EOF

# Create /etc/os-release override
cat > /etc/os-release << EOF
PRETTY_NAME="ojjyOS v2 (BlueWave)"
NAME="ojjyOS"
VERSION_ID="2.0"
VERSION="2.0 (BlueWave)"
VERSION_CODENAME=BlueWave
ID=ojjyos
ID_LIKE=debian
HOME_URL="https://ojjyos.example.com"
SUPPORT_URL="https://ojjyos.example.com/support"
BUG_REPORT_URL="https://ojjyos.example.com/bugs"
EOF

# Create lsb-release
cat > /etc/lsb-release << EOF
DISTRIB_ID=ojjyOS
DISTRIB_RELEASE=2.0.0
DISTRIB_CODENAME=BlueWave
DISTRIB_DESCRIPTION="ojjyOS v2"
EOF

# Enable services
systemctl enable lightdm
systemctl enable NetworkManager
systemctl enable cups
systemctl enable bluetooth

# Configure LightDM
mkdir -p /etc/lightdm
cat > /etc/lightdm/lightdm.conf << EOF
[Seat:*]
greeter-session=slick-greeter
user-session=xfce
greeter-hide-users=false
EOF

# Configure Plank autostart
cat > /etc/skel/.config/autostart/plank.desktop << EOF
[Desktop Entry]
Type=Application
Name=Plank
Exec=plank
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
EOF

# Configure Picom autostart
cat > /etc/skel/.config/autostart/picom.desktop << EOF
[Desktop Entry]
Type=Application
Name=Picom Compositor
Exec=picom --config ~/.config/picom/picom.conf -b
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
EOF

# Configure Dunst autostart
cat > /etc/skel/.config/autostart/dunst.desktop << EOF
[Desktop Entry]
Type=Application
Name=Dunst
Exec=dunst
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
EOF

# Set up PolicyKit agent autostart
cat > /etc/skel/.config/autostart/polkit-gnome.desktop << EOF
[Desktop Entry]
Type=Application
Name=PolicyKit Authentication Agent
Exec=/usr/lib/policykit-1-gnome/polkit-gnome-authentication-agent-1
Hidden=false
NoDisplay=true
X-GNOME-Autostart-enabled=true
EOF

echo ">>> ojjyOS v2 setup complete!"
HOOKEOF
chmod +x config/hooks/normal/0500-ojjyos-setup.hook.chroot

echo -e "${CYAN}[6/8] Copying theme and configuration files...${NC}"

# Create includes.chroot directory for files to include in the ISO
mkdir -p config/includes.chroot/usr/share/themes
mkdir -p config/includes.chroot/usr/share/icons
mkdir -p config/includes.chroot/usr/share/backgrounds/ojjyos
mkdir -p config/includes.chroot/usr/share/applications
mkdir -p config/includes.chroot/usr/share/ojjyos
mkdir -p config/includes.chroot/etc/skel/.config/{xfce4/xfconf/xfce-perchannel-xml,plank/dock1/launchers,picom,rofi,gtk-3.0,dunst}
mkdir -p config/includes.chroot/etc/skel/.local/share/plank/themes

# Copy theme files from parent directories
if [ -d "$SCRIPT_DIR/../theme" ]; then
    echo "Copying theme files..."
    cp -r "$SCRIPT_DIR/../theme/gtk/"* config/includes.chroot/usr/share/themes/ 2>/dev/null || true
    cp -r "$SCRIPT_DIR/../theme/icons/"* config/includes.chroot/usr/share/icons/ 2>/dev/null || true
    cp -r "$SCRIPT_DIR/../theme/wallpapers/"* config/includes.chroot/usr/share/backgrounds/ojjyos/ 2>/dev/null || true
    cp -r "$SCRIPT_DIR/../theme/plank/"* config/includes.chroot/etc/skel/.local/share/plank/themes/ 2>/dev/null || true
fi

# Copy desktop config files
if [ -d "$SCRIPT_DIR/../desktop" ]; then
    echo "Copying desktop configuration..."
    cp -r "$SCRIPT_DIR/../desktop/"* config/includes.chroot/etc/skel/.config/ 2>/dev/null || true
fi

# Copy custom applications
if [ -d "$SCRIPT_DIR/../apps" ]; then
    echo "Copying custom applications..."
    cp -r "$SCRIPT_DIR/../apps/"* config/includes.chroot/usr/share/ojjyos/ 2>/dev/null || true
fi

echo -e "${CYAN}[7/8] Building ISO...${NC}"
echo "This may take 15-30 minutes depending on your internet speed..."

lb build 2>&1 | tee "$OUTPUT_DIR/build.log"

echo -e "${CYAN}[8/8] Moving ISO to output directory...${NC}"
if [ -f "ojjyos-v2-amd64.hybrid.iso" ]; then
    mv ojjyos-v2-amd64.hybrid.iso "$OUTPUT_DIR/ojjyos-v2-$OJJYOS_VERSION-amd64.iso"

    # Generate checksums
    cd "$OUTPUT_DIR"
    sha256sum "ojjyos-v2-$OJJYOS_VERSION-amd64.iso" > "ojjyos-v2-$OJJYOS_VERSION-amd64.iso.sha256"

    echo -e "${GREEN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║                  BUILD SUCCESSFUL!                        ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    echo ""
    echo "ISO Location: $OUTPUT_DIR/ojjyos-v2-$OJJYOS_VERSION-amd64.iso"
    echo "SHA256 Sum:   $OUTPUT_DIR/ojjyos-v2-$OJJYOS_VERSION-amd64.iso.sha256"
    echo ""
    echo "ISO Size: $(du -h "$OUTPUT_DIR/ojjyos-v2-$OJJYOS_VERSION-amd64.iso" | cut -f1)"
    echo ""
else
    echo -e "${RED}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║                   BUILD FAILED!                           ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    echo "Check the build log at: $OUTPUT_DIR/build.log"
    exit 1
fi
