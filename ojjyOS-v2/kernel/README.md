# ojjyOS v2 Custom Kernel

This directory contains the configuration and build instructions for the ojjyOS v2 custom kernel.

## Kernel Version

- **Base**: Linux 6.6 LTS (Long Term Support)
- **Target**: x86_64

## Customizations

The ojjyOS kernel includes the following optimizations:

### Desktop Performance
- `CONFIG_PREEMPT=y` - Full preemption for desktop responsiveness
- `CONFIG_HZ_1000=y` - 1000Hz timer frequency for smooth animations
- `CONFIG_NO_HZ_FULL=y` - Dynamic ticks for power efficiency

### VirtualBox Support
- `CONFIG_VBOXGUEST=m` - VirtualBox Guest Additions support
- `CONFIG_DRM_VBOXVIDEO=m` - VirtualBox video driver
- `CONFIG_VIRTIO_*` - Virtio drivers for paravirtualization

### Reduced Debugging
- `CONFIG_DEBUG_INFO_NONE=y` - No debug symbols (smaller kernel)
- Disabled kernel debugging options for speed

### Branding
- Custom kernel version string: "ojjyOS-v2"
- Custom initramfs with ojjyOS boot logo

## Build Instructions

See `build-kernel.sh` for the automated build process.
