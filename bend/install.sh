#!/bin/sh
# Installs the Bend release in bend/bend.pin (or $1, a pin file) into ~/.bend,
# refusing an archive whose sha256 differs from the pin.
set -eu
. "${1:-$(dirname "$0")/bend.pin}"
name="bend-$VER-linux-x64.tar.gz"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL -o "$tmp/$name" "https://github.com/bendlang/bend/releases/download/v$VER/$name"
echo "$SHA_LINUX_X64  $tmp/$name" | sha256sum -c -
tar -xzf "$tmp/$name" -C "$tmp"
home="$HOME/.bend"
mkdir -p "$home/bin"
rm -rf "$home/bend2" "$home/guide"
mv "$tmp/bend/bend2" "$tmp/bend/guide" "$home/"
mv -f "$tmp/bend/bin/bend" "$home/bin/bend"
"$home/bin/bend" version
