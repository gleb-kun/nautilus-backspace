import gi
from gi.repository import Gio, GLib, GObject, Nautilus

GTK4 = not hasattr(Nautilus, "LocationWidgetProvider")
GTK_VERSION = "4.0" if GTK4 else "3.0"

gi.require_version("Gdk", GTK_VERSION)
gi.require_version("Gtk", GTK_VERSION)

from gi.repository import Gdk, Gtk


class BackspaceHistory(GObject.GObject, Nautilus.MenuProvider):
    def __init__(self):
        super(BackspaceHistory, self).__init__()
        GLib.idle_add(self._connect_to_application)

    def get_background_items(self, *_args):
        return []

    def _connect_to_application(self):
        app = Gtk.Application.get_default()
        if app is None:
            return False

        app.connect("window-added", self._setup_window)
        for window in app.get_windows():
            self._setup_window(app, window)
        return False

    def _setup_window(self, _app, window):
        if GObject.type_name(window.__gtype__) != "NautilusWindow":
            return

        if GTK4:
            controller = Gtk.EventControllerKey()
            controller.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
            controller.connect("key-pressed", self._on_gtk4_key)
            window.add_controller(controller)
        else:
            window.connect("key-press-event", self._on_gtk3_key)

    def _on_gtk4_key(self, controller, keyval, _keycode, state):
        return self._handle_key(controller.get_widget(), keyval, state)

    def _on_gtk3_key(self, window, event):
        return self._handle_key(window, event.keyval, event.state)

    def _handle_key(self, window, keyval, state):
        if keyval != Gdk.KEY_BackSpace or state & Gtk.accelerator_get_default_mod_mask():
            return False

        if isinstance(window.get_focus(), (Gtk.Editable, Gtk.TextView)):
            return False

        if GTK4 and window.activate_action("slot.back", None):
            return True

        action = window.lookup_action("back") if isinstance(window, Gio.ActionMap) else None
        if action is not None:
            if not action.get_enabled():
                return False
            action.activate(None)
            return True

        if GTK4:
            return False

        found, key = Gtk.AccelMap.lookup_entry("<Actions>/ShellActions/Back")
        if not found or not key.accel_key:
            return False
        return Gtk.accel_groups_activate(window, key.accel_key, key.accel_mods)
