# nautilus-backspace

Press **Backspace** in GNOME Files (Nautilus) to return to the previous location in the current tab's history.
Backspace still deletes text when a text field has focus.

## Install

Install the Nautilus Python extension loader from your distribution's packages.
It is named `nautilus-python` on Arch Linux and Fedora, and `python3-nautilus`
on Debian and Ubuntu.

Keep `nautilus-backspace.py` next to `install.sh`. From this directory, run:

```sh
./install.sh
nautilus -q
```

Open Files again. Visit two folders in succession and press Backspace to
return to the previous one.

## Uninstall

```sh
./uninstall.sh
nautilus -q
```

Open Files again after running these commands.
