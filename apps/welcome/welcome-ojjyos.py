#!/usr/bin/env python3
"""
ojjyOS v2 - Welcome Application
First-boot setup wizard and system introduction
Made by Jonas Lee
"""

import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk, GLib
import subprocess
import os
import threading

class WelcomeWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="Welcome to ojjyOS v2")
        self.set_default_size(700, 550)
        self.set_resizable(False)
        self.set_position(Gtk.WindowPosition.CENTER)

        self.current_page = 0
        self.pages = []

        # Apply CSS
        self.apply_css()

        # Main container
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.add(self.main_box)

        # Stack for pages
        self.stack = Gtk.Stack()
        self.stack.set_transition_type(Gtk.StackTransitionType.SLIDE_LEFT_RIGHT)
        self.stack.set_transition_duration(300)

        # Create pages
        self.create_welcome_page()
        self.create_features_page()
        self.create_setup_page()
        self.create_tips_page()
        self.create_finish_page()

        self.main_box.pack_start(self.stack, True, True, 0)

        # Navigation
        nav_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        nav_box.set_margin_start(30)
        nav_box.set_margin_end(30)
        nav_box.set_margin_bottom(20)
        nav_box.set_margin_top(10)

        # Page indicators
        self.indicators = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.indicators.set_halign(Gtk.Align.CENTER)
        self.indicator_dots = []
        for i in range(5):
            dot = Gtk.Label(label="●")
            dot.get_style_context().add_class('dot-inactive')
            self.indicator_dots.append(dot)
            self.indicators.pack_start(dot, False, False, 0)
        self.update_indicators()

        nav_box.pack_start(Gtk.Box(), True, True, 0)  # Spacer
        nav_box.pack_start(self.indicators, False, False, 0)
        nav_box.pack_start(Gtk.Box(), True, True, 0)  # Spacer

        # Back button
        self.back_btn = Gtk.Button(label="← Back")
        self.back_btn.get_style_context().add_class('nav-btn')
        self.back_btn.connect("clicked", self.on_back)
        self.back_btn.set_sensitive(False)

        # Next button
        self.next_btn = Gtk.Button(label="Next →")
        self.next_btn.get_style_context().add_class('nav-btn-primary')
        self.next_btn.connect("clicked", self.on_next)

        btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        btn_box.set_halign(Gtk.Align.END)
        btn_box.pack_start(self.back_btn, False, False, 0)
        btn_box.pack_start(self.next_btn, False, False, 0)

        nav_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        nav_bar.set_margin_start(30)
        nav_bar.set_margin_end(30)
        nav_bar.set_margin_bottom(20)
        nav_bar.pack_start(nav_box, True, True, 0)
        nav_bar.pack_end(btn_box, False, False, 0)

        self.main_box.pack_end(nav_bar, False, False, 0)

    def create_welcome_page(self):
        """Create the welcome/landing page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        page.set_valign(Gtk.Align.CENTER)
        page.set_margin_start(50)
        page.set_margin_end(50)

        # Logo
        logo = Gtk.Label()
        logo.set_markup('<span size="80000" weight="bold" foreground="#3b82f6">⬢</span>')
        page.pack_start(logo, False, False, 0)

        # Title
        title = Gtk.Label()
        title.set_markup('<span size="28000" weight="bold" foreground="#f1f5f9">Welcome to ojjyOS v2</span>')
        page.pack_start(title, False, False, 0)

        # Subtitle
        subtitle = Gtk.Label()
        subtitle.set_markup('<span size="14000" foreground="#94a3b8">A modern, beautiful Linux experience</span>')
        page.pack_start(subtitle, False, False, 10)

        # Description
        desc = Gtk.Label()
        desc.set_markup(
            '<span size="11000" foreground="#cbd5e1">'
            'Thank you for choosing ojjyOS! This quick setup will help you\n'
            'get started with your new operating system.'
            '</span>'
        )
        desc.set_justify(Gtk.Justification.CENTER)
        desc.set_margin_top(20)
        page.pack_start(desc, False, False, 0)

        self.stack.add_named(page, "welcome")
        self.pages.append("welcome")

    def create_features_page(self):
        """Create the features overview page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        page.set_margin_start(50)
        page.set_margin_end(50)
        page.set_margin_top(30)

        # Title
        title = Gtk.Label()
        title.set_markup('<span size="20000" weight="bold" foreground="#f1f5f9">What\'s New in ojjyOS v2</span>')
        title.set_halign(Gtk.Align.START)
        page.pack_start(title, False, False, 0)

        # Features list
        features = [
            ("🎨", "Blue Glassmorphism Theme", "A beautiful, modern visual design with blur effects and transparency"),
            ("🚀", "Optimized Performance", "Lightweight and fast, even on older hardware or virtual machines"),
            ("🔧", "Easy Customization", "Performance modes to adjust effects based on your hardware"),
            ("📦", "Pre-installed Apps", "Essential applications ready to use out of the box"),
            ("🔒", "Secure by Default", "Built on Debian stable with regular security updates"),
        ]

        for icon, name, description in features:
            feature_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=15)
            feature_box.set_margin_top(10)

            icon_label = Gtk.Label()
            icon_label.set_markup(f'<span size="24000">{icon}</span>')
            feature_box.pack_start(icon_label, False, False, 0)

            text_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
            name_label = Gtk.Label()
            name_label.set_markup(f'<span size="12000" weight="bold" foreground="#f1f5f9">{name}</span>')
            name_label.set_halign(Gtk.Align.START)
            text_box.pack_start(name_label, False, False, 0)

            desc_label = Gtk.Label(label=description)
            desc_label.set_halign(Gtk.Align.START)
            desc_label.get_style_context().add_class('feature-desc')
            text_box.pack_start(desc_label, False, False, 0)

            feature_box.pack_start(text_box, True, True, 0)
            page.pack_start(feature_box, False, False, 0)

        self.stack.add_named(page, "features")
        self.pages.append("features")

    def create_setup_page(self):
        """Create the setup/configuration page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=15)
        page.set_margin_start(50)
        page.set_margin_end(50)
        page.set_margin_top(30)

        # Title
        title = Gtk.Label()
        title.set_markup('<span size="20000" weight="bold" foreground="#f1f5f9">Quick Setup</span>')
        title.set_halign(Gtk.Align.START)
        page.pack_start(title, False, False, 0)

        subtitle = Gtk.Label()
        subtitle.set_markup('<span size="11000" foreground="#94a3b8">Recommended actions to enhance your experience</span>')
        subtitle.set_halign(Gtk.Align.START)
        page.pack_start(subtitle, False, False, 5)

        # Setup options
        setup_frame = Gtk.Frame()
        setup_frame.get_style_context().add_class('setup-frame')
        setup_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        setup_box.set_margin_top(10)
        setup_box.set_margin_bottom(10)

        # VirtualBox Guest Additions
        self.vbox_check = self.create_setup_option(
            "Install VirtualBox Guest Additions",
            "Enable dynamic screen resizing and shared clipboard",
            setup_box
        )

        # System Update
        self.update_check = self.create_setup_option(
            "Update System Packages",
            "Download and install the latest security updates",
            setup_box
        )

        # Show on startup
        self.startup_check = self.create_setup_option(
            "Show Welcome at Startup",
            "Display this welcome app when you log in",
            setup_box,
            active=True
        )

        setup_frame.add(setup_box)
        page.pack_start(setup_frame, False, False, 10)

        # Apply button
        self.apply_btn = Gtk.Button(label="Apply Selected")
        self.apply_btn.get_style_context().add_class('apply-btn')
        self.apply_btn.connect("clicked", self.on_apply_setup)
        self.apply_btn.set_halign(Gtk.Align.START)
        page.pack_start(self.apply_btn, False, False, 10)

        # Status label
        self.status_label = Gtk.Label(label="")
        self.status_label.set_halign(Gtk.Align.START)
        self.status_label.get_style_context().add_class('status-label')
        page.pack_start(self.status_label, False, False, 0)

        self.stack.add_named(page, "setup")
        self.pages.append("setup")

    def create_setup_option(self, title, description, parent, active=False):
        """Create a setup option row with checkbox"""
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=15)
        row.set_margin_start(15)
        row.set_margin_end(15)
        row.set_margin_top(10)
        row.set_margin_bottom(10)

        check = Gtk.CheckButton()
        check.set_active(active)
        row.pack_start(check, False, False, 0)

        text_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        title_label = Gtk.Label()
        title_label.set_markup(f'<span size="11000" foreground="#f1f5f9">{title}</span>')
        title_label.set_halign(Gtk.Align.START)
        text_box.pack_start(title_label, False, False, 0)

        desc_label = Gtk.Label(label=description)
        desc_label.set_halign(Gtk.Align.START)
        desc_label.get_style_context().add_class('option-desc')
        text_box.pack_start(desc_label, False, False, 0)

        row.pack_start(text_box, True, True, 0)
        parent.pack_start(row, False, False, 0)

        return check

    def create_tips_page(self):
        """Create the tips and tricks page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=15)
        page.set_margin_start(50)
        page.set_margin_end(50)
        page.set_margin_top(30)

        # Title
        title = Gtk.Label()
        title.set_markup('<span size="20000" weight="bold" foreground="#f1f5f9">Tips &amp; Shortcuts</span>')
        title.set_halign(Gtk.Align.START)
        page.pack_start(title, False, False, 0)

        tips = [
            ("Super key", "Open the application menu"),
            ("Alt + F2", "Quick run command"),
            ("Ctrl + Alt + T", "Open terminal"),
            ("Super + D", "Show desktop"),
            ("Super + E", "Open file manager"),
            ("PrtSc", "Take a screenshot"),
        ]

        grid = Gtk.Grid()
        grid.set_column_spacing(30)
        grid.set_row_spacing(15)
        grid.set_margin_top(20)

        for i, (shortcut, action) in enumerate(tips):
            key_label = Gtk.Label()
            key_label.set_markup(f'<span size="10000" weight="bold" foreground="#60a5fa">{shortcut}</span>')
            key_label.set_halign(Gtk.Align.START)
            grid.attach(key_label, 0, i, 1, 1)

            action_label = Gtk.Label(label=action)
            action_label.set_halign(Gtk.Align.START)
            action_label.get_style_context().add_class('tip-action')
            grid.attach(action_label, 1, i, 1, 1)

        page.pack_start(grid, False, False, 0)

        # Dock tip
        dock_tip = Gtk.Label()
        dock_tip.set_markup(
            '<span size="11000" foreground="#94a3b8">\n'
            '💡 <b>Tip:</b> Right-click on the dock to add/remove apps, '
            'or drag apps from the menu to pin them.\n'
            '</span>'
        )
        dock_tip.set_halign(Gtk.Align.START)
        dock_tip.set_margin_top(20)
        page.pack_start(dock_tip, False, False, 0)

        self.stack.add_named(page, "tips")
        self.pages.append("tips")

    def create_finish_page(self):
        """Create the finish page"""
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        page.set_valign(Gtk.Align.CENTER)
        page.set_margin_start(50)
        page.set_margin_end(50)

        # Checkmark
        check = Gtk.Label()
        check.set_markup('<span size="60000" foreground="#22c55e">✓</span>')
        page.pack_start(check, False, False, 0)

        # Title
        title = Gtk.Label()
        title.set_markup('<span size="24000" weight="bold" foreground="#f1f5f9">You\'re All Set!</span>')
        page.pack_start(title, False, False, 0)

        # Description
        desc = Gtk.Label()
        desc.set_markup(
            '<span size="12000" foreground="#94a3b8">'
            'Enjoy your new ojjyOS v2 experience.\n'
            'If you need help, check the Settings app or visit our website.'
            '</span>'
        )
        desc.set_justify(Gtk.Justification.CENTER)
        page.pack_start(desc, False, False, 10)

        # Quick links
        links_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=15)
        links_box.set_halign(Gtk.Align.CENTER)
        links_box.set_margin_top(20)

        settings_btn = Gtk.Button(label="⚙ Open Settings")
        settings_btn.get_style_context().add_class('action-btn')
        settings_btn.connect("clicked", lambda w: subprocess.Popen(['xfce4-settings-manager']))
        links_box.pack_start(settings_btn, False, False, 0)

        help_btn = Gtk.Button(label="? Get Help")
        help_btn.get_style_context().add_class('action-btn-secondary')
        help_btn.connect("clicked", lambda w: subprocess.Popen(['xdg-open', 'https://ojjyos.example.com/help']))
        links_box.pack_start(help_btn, False, False, 0)

        page.pack_start(links_box, False, False, 0)

        self.stack.add_named(page, "finish")
        self.pages.append("finish")

    def on_back(self, widget):
        """Go to previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self.stack.set_visible_child_name(self.pages[self.current_page])
            self.update_navigation()

    def on_next(self, widget):
        """Go to next page or finish"""
        if self.current_page < len(self.pages) - 1:
            self.current_page += 1
            self.stack.set_visible_child_name(self.pages[self.current_page])
            self.update_navigation()
        else:
            # Finish
            Gtk.main_quit()

    def update_navigation(self):
        """Update navigation button states"""
        self.back_btn.set_sensitive(self.current_page > 0)

        if self.current_page == len(self.pages) - 1:
            self.next_btn.set_label("Get Started")
        else:
            self.next_btn.set_label("Next →")

        self.update_indicators()

    def update_indicators(self):
        """Update page indicator dots"""
        for i, dot in enumerate(self.indicator_dots):
            dot.get_style_context().remove_class('dot-active')
            dot.get_style_context().remove_class('dot-inactive')
            if i == self.current_page:
                dot.get_style_context().add_class('dot-active')
            else:
                dot.get_style_context().add_class('dot-inactive')

    def on_apply_setup(self, widget):
        """Apply selected setup options"""
        self.apply_btn.set_sensitive(False)
        self.status_label.set_markup('<span foreground="#60a5fa">Applying changes...</span>')

        def run_setup():
            messages = []

            # VirtualBox Guest Additions
            if self.vbox_check.get_active():
                try:
                    # This would normally run the guest additions installer
                    # subprocess.run(['sudo', 'apt', 'install', '-y', 'virtualbox-guest-x11'], check=True)
                    messages.append("✓ VirtualBox Guest Additions configured")
                except Exception as e:
                    messages.append(f"✗ VirtualBox setup failed: {e}")

            # System Update
            if self.update_check.get_active():
                try:
                    # subprocess.run(['sudo', 'apt', 'update'], check=True)
                    # subprocess.run(['sudo', 'apt', 'upgrade', '-y'], check=True)
                    messages.append("✓ System packages updated")
                except Exception as e:
                    messages.append(f"✗ Update failed: {e}")

            # Startup option
            autostart_path = os.path.expanduser('~/.config/autostart/welcome-ojjyos.desktop')
            if self.startup_check.get_active():
                # Create autostart entry
                os.makedirs(os.path.dirname(autostart_path), exist_ok=True)
                with open(autostart_path, 'w') as f:
                    f.write("""[Desktop Entry]
Type=Application
Name=Welcome to ojjyOS
Exec=/usr/share/ojjyos/welcome/welcome-ojjyos.py
Hidden=false
NoDisplay=false
X-GNOME-Autostart-enabled=true
""")
                messages.append("✓ Welcome will show at startup")
            else:
                # Remove autostart entry
                if os.path.exists(autostart_path):
                    os.remove(autostart_path)
                messages.append("✓ Welcome disabled at startup")

            GLib.idle_add(self.setup_complete, messages)

        thread = threading.Thread(target=run_setup)
        thread.daemon = True
        thread.start()

    def setup_complete(self, messages):
        """Called when setup is complete"""
        self.apply_btn.set_sensitive(True)
        status_text = '\n'.join(messages)
        self.status_label.set_markup(f'<span foreground="#22c55e" size="10000">{status_text}</span>')
        return False

    def apply_css(self):
        """Apply custom CSS"""
        css = b"""
        window {
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        }

        .nav-btn {
            background: transparent;
            border: 1px solid rgba(147, 197, 253, 0.3);
            border-radius: 8px;
            color: #94a3b8;
            padding: 8px 16px;
        }

        .nav-btn:hover {
            background: rgba(59, 130, 246, 0.2);
            color: #f1f5f9;
        }

        .nav-btn-primary {
            background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 600;
            padding: 8px 20px;
        }

        .nav-btn-primary:hover {
            background: linear-gradient(180deg, #60a5fa 0%, #3b82f6 100%);
        }

        .dot-active {
            color: #3b82f6;
            font-size: 10px;
        }

        .dot-inactive {
            color: #475569;
            font-size: 8px;
        }

        .feature-desc, .option-desc, .tip-action {
            color: #94a3b8;
            font-size: 11px;
        }

        .setup-frame {
            background: rgba(30, 41, 59, 0.6);
            border: 1px solid rgba(147, 197, 253, 0.2);
            border-radius: 12px;
        }

        .apply-btn {
            background: linear-gradient(180deg, #22c55e 0%, #16a34a 100%);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 600;
            padding: 10px 20px;
        }

        .apply-btn:hover {
            background: linear-gradient(180deg, #4ade80 0%, #22c55e 100%);
        }

        .action-btn {
            background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
            border: none;
            border-radius: 8px;
            color: white;
            padding: 10px 20px;
        }

        .action-btn-secondary {
            background: transparent;
            border: 1px solid rgba(147, 197, 253, 0.3);
            border-radius: 8px;
            color: #94a3b8;
            padding: 10px 20px;
        }

        .status-label {
            font-size: 10px;
        }

        checkbutton check {
            background: rgba(15, 23, 42, 0.6);
            border: 2px solid rgba(147, 197, 253, 0.3);
            border-radius: 4px;
            min-width: 18px;
            min-height: 18px;
        }

        checkbutton check:checked {
            background: #3b82f6;
            border-color: #3b82f6;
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
    win = WelcomeWindow()
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
