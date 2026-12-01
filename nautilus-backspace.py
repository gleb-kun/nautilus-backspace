import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Nautilus", "4.0")

from gi.repository import Gdk, GObject, Gtk, Nautilus


class BackspaceHistory(GObject.GObject, Nautilus.MenuProvider):
    def __init__(self):
        super().__init__()
        app = Gtk.Application.get_default()
        app.connect("window-added", self.setup_window)

        for window in app.get_windows():
            self.setup_window(app, window)

    def get_background_items(self, _folder):
        return []

    def setup_window(self, _app, window):
        controller = Gtk.EventControllerKey()
        controller.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
        controller.connect("key-pressed", self.on_key_pressed)
        window.add_controller(controller)

    def on_key_pressed(self, controller, keyval, _keycode, state):
        if keyval != Gdk.KEY_BackSpace:
            return False

        if state & Gtk.accelerator_get_default_mod_mask():
            return False

        window = controller.get_widget()
        if isinstance(window.get_focus(), (Gtk.Editable, Gtk.TextView)):
            return False

        return window.activate_action("slot.back", None)
