# nautilus-backspace

Press **Backspace** in GNOME Files (Nautilus) to return to the previous location in the current tab's history.
Backspace still deletes text when a text field has focus.

## Install

Install the Nautilus Python extension loader from your distribution's packages.
It is named `nautilus-python` on Arch Linux and Fedora, and `python3-nautilus`
on Debian and Ubuntu.

On Debian and Ubuntu, also install the GTK introspection package that matches
your Nautilus version. Use `gir1.2-gtk-4.0` for Nautilus 43 and later, or
`gir1.2-gtk-3.0` for earlier GTK 3 versions.

Clone the repository and enter its directory.

```sh
git clone https://github.com/gleb-kun/nautilus-backspace.git
cd nautilus-backspace
```

### With the installer

Keep `nautilus-backspace.py` next to `install.sh` and run:

```sh
./install.sh
```

### Manually

Copy `nautilus-backspace.py` into your Nautilus Python extensions directory.
The default is `~/.local/share/nautilus-python/extensions/`. These commands
also work with a custom `XDG_DATA_HOME`.

```sh
extensions_dir="${XDG_DATA_HOME:-$HOME/.local/share}/nautilus-python/extensions"
mkdir -p "$extensions_dir"
cp nautilus-backspace.py "$extensions_dir/"
```

After either method, run `nautilus -q` and reopen Files. Visit two folders in
succession and press Backspace to return to the previous one.

## Uninstall

```sh
./uninstall.sh
nautilus -q
```

Open Files again after running these commands.

## Tested on

- Debian 13 (Trixie), with Nautilus 48.3 and GTK 4.18 libraries.
- Arch Linux (x86_64), with GNOME 51.1 on Wayland.
