#!/usr/bin/env python3
"""
ojjyOS v2 - Performance Settings
Adjust visual effects for optimal performance
Made by Jonas Lee
"""

import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
import subprocess
import os
import json

CONFIG_PATH = os.path.expanduser('~/.config/ojjyos/performance.json')

class PerformanceSettings(Gtk.Window):
    def __init__(self):
        super().__init__(title="ojjyOS Performance Settings")
        self.set_default_size(500, 450)
        self.set_resizable(False)
        self.set_position(Gtk.WindowPosition.CENTER)

        # Load current settings
        self.settings = self.load_settings()

        # Apply CSS
        self.apply_css()

        # Main container
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.add(main_box)

        # Header
        header = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        header.set_margin_top(30)
        header.set_margin_start(30)
        header.set_margin_end(30)
        header.set_margin_bottom(20)

        title = Gtk.Label()
        title.set_markup('<span size="18000" weight="bold" foreground="#f1f5f9">Performance Settings</span>')
        title.set_halign(Gtk.Align.START)
        header.pack_start(title, False, False, 0)

        subtitle = Gtk.Label()
        subtitle.set_markup('<span size="10000" foreground="#94a3b8">Adjust visual effects to match your hardware</span>')
        subtitle.set_halign(Gtk.Align.START)
        header.pack_start(subtitle, False, False, 0)

        main_box.pack_start(header, False, False, 0)

        # Presets
        presets_frame = self.create_section("Quick Presets")
        presets_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        presets_box.set_margin_top(10)
        presets_box.set_margin_bottom(10)
        presets_box.set_halign(Gtk.Align.CENTER)

        presets = [
            ("Performance", "🚀", self.apply_performance_preset),
            ("Balanced", "⚖️", self.apply_balanced_preset),
            ("Quality", "✨", self.apply_quality_preset),
        ]

        for name, icon, callback in presets:
            btn = Gtk.Button(label=f"{icon} {name}")
            btn.get_style_context().add_class('preset-btn')
            btn.connect("clicked", callback)
            presets_box.pack_start(btn, False, False, 0)

        presets_frame.pack_start(presets_box, False, False, 0)
        main_box.pack_start(presets_frame, False, False, 10)

        # Custom settings
        custom_frame = self.create_section("Custom Settings")

        # Blur
        blur_row = self.create_slider_row(
            "Blur Effect",
            "Window and panel blur intensity",
            ["Off", "Low", "Medium", "High"],
            self.settings.get('blur', 2),
            self.on_blur_changed
        )
        self.blur_slider = blur_row['slider']
        custom_frame.pack_start(blur_row['box'], False, False, 10)

        # Transparency
        trans_row = self.create_slider_row(
            "Transparency",
            "Window and panel opacity",
            ["Off", "Low", "Medium", "High"],
            self.settings.get('transparency', 2),
            self.on_transparency_changed
        )
        self.trans_slider = trans_row['slider']
        custom_frame.pack_start(trans_row['box'], False, False, 10)

        # Animations
        anim_row = self.create_slider_row(
            "Animations",
            "Window and menu animations",
            ["Off", "Reduced", "Normal", "Full"],
            self.settings.get('animations', 2),
            self.on_animations_changed
        )
        self.anim_slider = anim_row['slider']
        custom_frame.pack_start(anim_row['box'], False, False, 10)

        # Shadows
        shadow_row = self.create_toggle_row(
            "Window Shadows",
            "Shadows behind windows",
            self.settings.get('shadows', True),
            self.on_shadows_changed
        )
        self.shadow_toggle = shadow_row['toggle']
        custom_frame.pack_start(shadow_row['box'], False, False, 10)

        main_box.pack_start(custom_frame, False, False, 10)

        # Apply button
        apply_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        apply_box.set_margin_top(20)
        apply_box.set_margin_bottom(30)
        apply_box.set_margin_start(30)
        apply_box.set_margin_end(30)

        apply_btn = Gtk.Button(label="Apply Changes")
        apply_btn.get_style_context().add_class('apply-btn')
        apply_btn.connect("clicked", self.apply_changes)
        apply_box.pack_end(apply_btn, False, False, 0)

        close_btn = Gtk.Button(label="Close")
        close_btn.get_style_context().add_class('close-btn')
        close_btn.connect("clicked", lambda w: self.destroy())
        apply_box.pack_end(close_btn, False, False, 0)

        main_box.pack_end(apply_box, False, False, 0)

    def create_section(self, title):
        """Create a settings section"""
        frame = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        frame.set_margin_start(30)
        frame.set_margin_end(30)

        label = Gtk.Label()
        label.set_markup(f'<span size="11000" weight="bold" foreground="#60a5fa">{title}</span>')
        label.set_halign(Gtk.Align.START)
        frame.pack_start(label, False, False, 0)

        return frame

    def create_slider_row(self, title, description, labels, value, callback):
        """Create a setting row with slider"""
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        box.set_margin_top(5)

        # Title row
        title_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        title_label = Gtk.Label()
        title_label.set_markup(f'<span size="11000" foreground="#f1f5f9">{title}</span>')
        title_label.set_halign(Gtk.Align.START)
        title_box.pack_start(title_label, True, True, 0)

        # Current value label
        value_label = Gtk.Label(label=labels[value])
        value_label.get_style_context().add_class('value-label')
        title_box.pack_end(value_label, False, False, 0)

        box.pack_start(title_box, False, False, 0)

        # Description
        desc_label = Gtk.Label(label=description)
        desc_label.set_halign(Gtk.Align.START)
        desc_label.get_style_context().add_class('desc-label')
        box.pack_start(desc_label, False, False, 0)

        # Slider
        slider = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, len(labels) - 1, 1)
        slider.set_draw_value(False)
        slider.set_value(value)
        slider.set_margin_top(5)

        def on_value_changed(scale):
            val = int(scale.get_value())
            value_label.set_text(labels[val])
            callback(val)

        slider.connect("value-changed", on_value_changed)
        box.pack_start(slider, False, False, 0)

        return {'box': box, 'slider': slider}

    def create_toggle_row(self, title, description, value, callback):
        """Create a setting row with toggle"""
        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        box.set_margin_top(10)

        text_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        title_label = Gtk.Label()
        title_label.set_markup(f'<span size="11000" foreground="#f1f5f9">{title}</span>')
        title_label.set_halign(Gtk.Align.START)
        text_box.pack_start(title_label, False, False, 0)

        desc_label = Gtk.Label(label=description)
        desc_label.set_halign(Gtk.Align.START)
        desc_label.get_style_context().add_class('desc-label')
        text_box.pack_start(desc_label, False, False, 0)

        box.pack_start(text_box, True, True, 0)

        toggle = Gtk.Switch()
        toggle.set_active(value)
        toggle.set_valign(Gtk.Align.CENTER)
        toggle.connect("state-set", lambda w, s: callback(s))
        box.pack_end(toggle, False, False, 0)

        return {'box': box, 'toggle': toggle}

    def load_settings(self):
        """Load settings from config file"""
        default = {
            'blur': 2,
            'transparency': 2,
            'animations': 2,
            'shadows': True
        }

        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, 'r') as f:
                    return {**default, **json.load(f)}
            except:
                pass

        return default

    def save_settings(self):
        """Save settings to config file"""
        os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
        with open(CONFIG_PATH, 'w') as f:
            json.dump(self.settings, f, indent=2)

    def on_blur_changed(self, value):
        self.settings['blur'] = value

    def on_transparency_changed(self, value):
        self.settings['transparency'] = value

    def on_animations_changed(self, value):
        self.settings['animations'] = value

    def on_shadows_changed(self, value):
        self.settings['shadows'] = value

    def apply_performance_preset(self, widget):
        """Apply performance-optimized settings"""
        self.blur_slider.set_value(0)
        self.trans_slider.set_value(0)
        self.anim_slider.set_value(0)
        self.shadow_toggle.set_active(False)

    def apply_balanced_preset(self, widget):
        """Apply balanced settings"""
        self.blur_slider.set_value(1)
        self.trans_slider.set_value(2)
        self.anim_slider.set_value(2)
        self.shadow_toggle.set_active(True)

    def apply_quality_preset(self, widget):
        """Apply maximum quality settings"""
        self.blur_slider.set_value(3)
        self.trans_slider.set_value(3)
        self.anim_slider.set_value(3)
        self.shadow_toggle.set_active(True)

    def apply_changes(self, widget):
        """Apply the current settings to the system"""
        self.save_settings()

        # Generate picom config based on settings
        blur_strength = [0, 3, 6, 10][self.settings['blur']]
        opacity = [1.0, 0.95, 0.90, 0.85][self.settings['transparency']]
        fade_step = [0.1, 0.06, 0.04, 0.02][self.settings['animations']]

        picom_config = f"""# ojjyOS v2 Picom Configuration (Auto-generated)
backend = "glx";
glx-no-stencil = true;

shadow = {'true' if self.settings['shadows'] else 'false'};
shadow-radius = 20;
shadow-offset-x = -15;
shadow-offset-y = -15;
shadow-opacity = 0.5;

fading = {'true' if self.settings['animations'] > 0 else 'false'};
fade-in-step = {fade_step};
fade-out-step = {fade_step};

inactive-opacity = {opacity};
active-opacity = 1.0;

blur-background = {'true' if self.settings['blur'] > 0 else 'false'};
blur-method = "dual_kawase";
blur-strength = {blur_strength};

corner-radius = 12;
vsync = true;
"""

        config_dir = os.path.expanduser('~/.config/picom')
        os.makedirs(config_dir, exist_ok=True)

        config_path = os.path.join(config_dir, 'picom.conf')
        with open(config_path, 'w') as f:
            f.write(picom_config)

        # Restart picom
        subprocess.run(['pkill', 'picom'], capture_output=True)
        if self.settings['blur'] > 0 or self.settings['shadows'] or self.settings['animations'] > 0:
            subprocess.Popen(['picom', '--config', config_path, '-b'])

        # Show confirmation
        dialog = Gtk.MessageDialog(
            transient_for=self,
            flags=0,
            message_type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            text="Settings Applied"
        )
        dialog.format_secondary_text("Your performance settings have been applied.")
        dialog.run()
        dialog.destroy()

    def apply_css(self):
        """Apply custom CSS"""
        css = b"""
        window {
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        }

        .preset-btn {
            background: rgba(30, 41, 59, 0.6);
            border: 1px solid rgba(147, 197, 253, 0.3);
            border-radius: 10px;
            color: #f1f5f9;
            padding: 12px 20px;
            font-size: 12px;
        }

        .preset-btn:hover {
            background: rgba(59, 130, 246, 0.3);
            border-color: rgba(147, 197, 253, 0.5);
        }

        .value-label {
            color: #60a5fa;
            font-weight: 600;
            font-size: 11px;
        }

        .desc-label {
            color: #64748b;
            font-size: 10px;
        }

        scale {
            padding: 8px 0;
        }

        scale trough {
            background: rgba(30, 41, 59, 0.8);
            border-radius: 4px;
            min-height: 6px;
        }

        scale highlight {
            background: #3b82f6;
            border-radius: 4px;
        }

        scale slider {
            background: white;
            border-radius: 50%;
            min-width: 18px;
            min-height: 18px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }

        switch {
            background: rgba(30, 41, 59, 0.8);
            border-radius: 12px;
        }

        switch:checked {
            background: #3b82f6;
        }

        switch slider {
            background: white;
            border-radius: 50%;
            min-width: 20px;
            min-height: 20px;
        }

        .apply-btn {
            background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
            border: none;
            border-radius: 8px;
            color: white;
            font-weight: 600;
            padding: 10px 24px;
        }

        .apply-btn:hover {
            background: linear-gradient(180deg, #60a5fa 0%, #3b82f6 100%);
        }

        .close-btn {
            background: transparent;
            border: 1px solid rgba(147, 197, 253, 0.3);
            border-radius: 8px;
            color: #94a3b8;
            padding: 10px 20px;
        }

        .close-btn:hover {
            background: rgba(59, 130, 246, 0.2);
            color: #f1f5f9;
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
    win = PerformanceSettings()
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
