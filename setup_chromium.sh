#!/bin/sh
# Render the jaehu-shop page at mobile width using Playwright's bundled Chromium.
# The container lacks several shared libraries, so Debian packages are fetched once
# and unpacked into .build/chromium-libs; LD_LIBRARY_PATH points Chromium at them.
set -e
ROOT=/workspace
LIBS="$ROOT/.build/chromium-libs"
DEBS="$ROOT/.build/chromium-debs"
mkdir -p "$LIBS" "$DEBS"

if [ ! -f "$DEBS/.done" ]; then
  python3 - <<'PY'
import urllib.request, lzma, pathlib, subprocess, sys
url = "http://deb.debian.org/debian/dists/trixie/main/binary-amd64/Packages.xz"
txt = lzma.decompress(urllib.request.urlopen(url, timeout=180).read()).decode()
want = ["libnspr4","libnss3","libatk1.0-0t64","libatk-bridge2.0-0t64","libdbus-1-3",
        "libxcomposite1","libxdamage1","libxfixes3","libxrandr2","libxkbcommon0",
        "libasound2t64","libatspi2.0-0t64","libx11-6","libxext6","libxi6","libxtst6",
        "libxrender1","libxcb1","libglib2.0-0t64","libdrm2","libgbm1","libexpat1",
        "libxau6","libxdmcp6","libbsd0","libmd0","libpcre2-8-0","libffi8","libselinux1","libstdc++6"]
files = {}
for block in txt.split("\n\n"):
    d = {}
    for line in block.split("\n"):
        if line[:1] == " " or ":" not in line:
            continue
        k, v = line.split(":", 1)
        d[k] = v.strip()
    if d.get("Package") in want:
        files[d["Package"]] = d["Filename"]
for p, f in files.items():
    print(p, f, flush=True)
pathlib.Path("/workspace/.build/want.txt").write_text("\n".join(files.values()))
PY
  while read -r f; do
    [ -z "$f" ] && continue
    n=$(basename "$f")
    [ -f "$DEBS/$n" ] || curl -sS -m 120 -o "$DEBS/$n" "http://deb.debian.org/debian/$f"
    dpkg-deb -x "$DEBS/$n" "$LIBS"
  done < "$ROOT/.build/want.txt"
  touch "$DEBS/.done"
fi

export LD_LIBRARY_PATH="$LIBS/usr/lib/x86_64-linux-gnu:$LIBS/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH"
cd "$ROOT/work/jaehu-shop"
python3 render.py
