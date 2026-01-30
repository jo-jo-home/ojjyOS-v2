#!/usr/bin/env python3
"""
ojjyOS v2 - About Application
Shows system information and credits
Made by Jonas Lee
"""

import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GdkPixbuf, Pango
import subprocess
import os
from datetime import datetime

class AboutWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="About ojjyOS v2")
        self.set_default_size(480, 600)
        self.set_resizable(False)
        self.set_position(Gtk.WindowPosition.CENTER)

        # Apply CSS styling
        self.apply_css()

        # Main container
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.add(main_box)

        # Header with logo
        header = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        header.set_margin_top(40)
        header.set_margin_bottom(20)
        header.set_halign(Gtk.Align.CENTER)

        # Logo placeholder (use actual logo if available)
        logo_label = Gtk.Label()
        logo_label.set_markup('<span size="72000" weight="bold" foreground="#3b82f6">⬢</span>')
        header.pack_start(logo_label, False, False, 0)

        # OS Name
        name_label = Gtk.Label()
        name_label.set_markup('<span size="24000" weight="bold" foreground="#f1f5f9">ojjyOS</span>')
        header.pack_start(name_label, False, False, 0)

        # Version
        version_label = Gtk.Label()
        version_label.set_markup('<span size="14000" foreground="#94a3b8">Version 2.0.0 "BlueWave"</span>')
        header.pack_start(version_label, False, False, 0)

        main_box.pack_start(header, False, False, 0)

        # System info section
        info_frame = Gtk.Frame()
        info_frame.set_margin_start(30)
        info_frame.set_margin_end(30)
        info_frame.set_margin_top(10)
        info_frame.set_margin_bottom(10)
        info_frame.get_style_context().add_class('info-frame')

        info_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        info_box.set_margin_top(20)
        info_box.set_margin_bottom(20)
        info_box.set_margin_start(20)
        info_box.set_margin_end(20)

        # System information
        system_info = self.get_system_info()
        for label, value in system_info:
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            row.set_halign(Gtk.Align.FILL)

            label_widget = Gtk.Label(label=label)
            label_widget.set_halign(Gtk.Align.START)
            label_widget.get_style_context().add_class('info-label')

            value_widget = Gtk.Label(label=value)
            value_widget.set_halign(Gtk.Align.END)
            value_widget.set_hexpand(True)
            value_widget.get_style_context().add_class('info-value')

            row.pack_start(label_widget, False, False, 0)
            row.pack_end(value_widget, False, False, 0)
            info_box.pack_start(row, False, False, 0)

        info_frame.add(info_box)
        main_box.pack_start(info_frame, False, False, 0)

        # Credits section
        credits_label = Gtk.Label()
        credits_label.set_markup(
            '<span size="12000" foreground="#94a3b8">'
            'Made with ❤️ by Jonas Lee\n'
            'Built on Debian GNU/Linux'
            '</span>'
        )
        credits_label.set_justify(Gtk.Justification.CENTER)
        credits_label.set_margin_top(20)
        main_box.pack_start(credits_label, False, False, 0)

        # Links
        links_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=20)
        links_box.set_halign(Gtk.Align.CENTER)
        links_box.set_margin_top(20)
        links_box.set_margin_bottom(30)

        website_btn = Gtk.LinkButton.new_with_label(
            "https://ojjyos.example.com",
            "Website"
        )
        links_box.pack_start(website_btn, False, False, 0)

        github_btn = Gtk.LinkButton.new_with_label(
            "https://github.com/ojjyos",
            "Source Code"
        )
        links_box.pack_start(github_btn, False, False, 0)

        main_box.pack_start(links_box, False, False, 0)

        # Close button
        close_btn = Gtk.Button(label="Close")
        close_btn.set_halign(Gtk.Align.CENTER)
        close_btn.set_size_request(120, 40)
        close_btn.get_style_context().add_class('close-btn')
        close_btn.connect("clicked", Gtk.main_quit)
        main_box.pack_end(close_btn, False, False, 30)

    def get_system_info(self):
        """Gather system information"""
        info = []

        # Kernel version
        try:
            kernel = subprocess.check_output(['uname', '-r'], text=True).strip()
        except:
            kernel = "Unknown"
        info.append(("Kernel", kernel))

        # Architecture
        try:
            arch = subprocess.check_output(['uname', '-m'], text=True).strip()
        except:
            arch = "x86_64"
        info.append(("Architecture", arch))

        # Build date (from ojjyos-release if available)
        build_date = datetime.now().strftime("%Y-%m-%d")
        if os.path.exists('/etc/ojjyos-release'):
            try:
                with open('/etc/ojjyos-release', 'r') as f:
                    for line in f:
                        if line.startswith('BUILD_DATE='):
                            build_date = line.split('=')[1].strip().strip('"')
                            break
            except:
                pass
        info.append(("Build Date", build_date))

        # Desktop environment
        desktop = os.environ.get('XDG_CURRENT_DESKTOP', 'XFCE')
        info.append(("Desktop", desktop))

        # Memory
        try:
            with open('/proc/meminfo', 'r') as f:
                for line in f:
                    if line.startswith('MemTotal:'):
                        mem_kb = int(line.split()[1])
                        mem_gb = round(mem_kb / 1024 / 1024, 1)
                        info.append(("Memory", f"{mem_gb} GB"))
                        break
        except:
            info.append(("Memory", "Unknown"))

        # CPU
        try:
            with open('/proc/cpuinfo', 'r') as f:
                for line in f:
                    if line.startswith('model name'):
                        cpu = line.split(':')[1].strip()
                        # Shorten the name
                        cpu = cpu.replace('(R)', '').replace('(TM)', '')
                        if len(cpu) > 35:
                            cpu = cpu[:32] + "..."
                        info.append(("Processor", cpu))
                        break
        except:
            info.append(("Processor", "Unknown"))

        return info

    def apply_css(self):
        """Apply custom CSS styling"""
        css = b"""
        window {
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        }

        .info-frame {
            background: rgba(30, 41, 59, 0.6);
            border: 1px solid rgba(147, 197, 253, 0.2);
            border-radius: 12px;
        }

        .info-label {
            color: #94a3b8;
            font-weight: 500;
        }

        .info-value {
            color: #f1f5f9;
            font-weight: 600;
        }

        .close-btn {
            background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 600;
        }

        .close-btn:hover {
            background: linear-gradient(180deg, #60a5fa 0%, #3b82f6 100%);
        }

        linkbutton {
            color: #60a5fa;
        }
        """

        style_provider = Gtk.CssProvider()
        style_provider.load_from_data(css)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )


def main():
    win = AboutWindow()
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
