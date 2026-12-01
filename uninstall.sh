#!/bin/sh
set -eu

extensions_dir="${XDG_DATA_HOME:-$HOME/.local/share}/nautilus-python/extensions"

rm -f -- "$extensions_dir/nautilus-backspace.py"

printf '%s\n' 'Extension removed. Run nautilus -q and reopen Files.'
