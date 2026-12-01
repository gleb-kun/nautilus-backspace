#!/bin/sh
set -eu

script_dir=$(CDPATH='' cd -P -- "$(dirname -- "$0")" && pwd)
extensions_dir="${XDG_DATA_HOME:-$HOME/.local/share}/nautilus-python/extensions"

mkdir -p -- "$extensions_dir"
tmp_file=$(mktemp "$extensions_dir/.backspace_history.XXXXXX")
trap 'rm -f -- "$tmp_file"' EXIT

install -m 0644 -- "$script_dir/backspace_history.py" "$tmp_file"
mv -f -- "$tmp_file" "$extensions_dir/backspace_history.py"

printf '%s\n' 'Extension installed. Run nautilus -q and reopen Files.'
