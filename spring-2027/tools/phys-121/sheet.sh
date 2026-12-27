#!/bin/sh
# Contact sheet of figures for a visual check. Usage: ./sheet.sh out.png id1 id2 ...
out=$1; shift; IMG=/home/claude/mcf-samples/spring-2027/phys-121/assets/images; H=/home/claude/work/phys-121/sheet.html
echo '<body style="margin:4px;background:#888;display:flex;flex-wrap:wrap;gap:6px">' > $H
for i in "$@"; do echo "<img src='data:image/svg+xml;base64,$(base64 -w0 $IMG/$i.svg)' style='width:360px;height:auto;background:#fff'>" >> $H; done
timeout 60 node /home/claude/work/phys-121/shot.cjs $H $out && ls -la $out
