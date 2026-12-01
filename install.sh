#!/bin/sh
set -eu

script_dir=$(CDPATH='' cd -P -- "$(dirname -- "$0")" && pwd)
extensions_dir="${XDG_DATA_HOME:-$HOME/.local/share}/nautilus-python/extensions"
source_file="$script_dir/nautilus-backspace.py"
target_file="$extensions_dir/nautilus-backspace.py"

if [ ! -f "$source_file" ]; then
    printf 'Cannot find %s. Keep it alongside install.sh.\n' "$source_file" >&2
    exit 1
fi

if [ -d "$target_file" ]; then
    printf 'Cannot install the extension because %s is a directory.\n' "$target_file" >&2
    exit 1
fi

mkdir -p -- "$extensions_dir"
tmp_file=$(mktemp "$extensions_dir/.nautilus-backspace.XXXXXX")
trap 'rm -f -- "$tmp_file"' EXIT

install -m 0644 -- "$source_file" "$tmp_file"
mv -fT -- "$tmp_file" "$target_file"

loader_found=false
for loader in /usr/lib*/nautilus/extensions-*/libnautilus-python.so \
    /usr/lib/*/nautilus/extensions-*/libnautilus-python.so \
    /usr/local/lib*/nautilus/extensions-*/libnautilus-python.so \
    /usr/local/lib/*/nautilus/extensions-*/libnautilus-python.so; do
    if [ -f "$loader" ]; then
        loader_found=true
        break
    fi
done

printf '%s\n' 'Extension file installed.'
if [ "$loader_found" = true ]; then
    printf '%s\n' 'Run nautilus -q and reopen Files.'
else
    printf '%s\n' \
        'Warning: Nautilus Python loader not found in standard library paths.' \
        'Install nautilus-python (Arch/Fedora) or python3-nautilus (Debian/Ubuntu).' \
        'Then run nautilus -q and reopen Files.' >&2
fi
