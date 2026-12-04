"""Draws layout.txt (and wireless.txt's layers over it) as a reference page.

Usage: python3 diagram/diagram.py layout.txt wireless.txt > tmp/diagram.html

Reads each `layer` with its `lights`, and the `color` lines' #hex comments,
and puts them into template.html, which draws the board in the browser.
A later file's layer replaces an earlier one of the same name, as in the
firmware build.
"""
import datetime
import json
import os
import re
import sys


def parse(path, layers, colors, order):
    lines = open(path).read().split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"color\s+(\w+)\s*=.*#([0-9A-Fa-f]{6})", line)
        if m:
            colors[m.group(1)] = "#" + m.group(2).upper()
        m = re.match(r"layer\s+(\w+)", line)
        if not m:
            i += 1
            continue
        name, rows, lights = m.group(1), [], None
        i += 1
        while i < len(lines) and lines[i].startswith("  "):
            rows.append(lines[i].split())
            i += 1
        if i < len(lines) and lines[i].strip() == "lights":
            lights = []
            i += 1
            while i < len(lines) and lines[i].startswith("  "):
                lights.append(lines[i].split())
                i += 1
        if name not in order:
            order.append(name)
        layers[name] = {"keys": rows, "lights": lights}


def main(paths):
    layers, colors, order = {}, {}, []
    for p in paths:
        parse(p, layers, colors, order)
    data = json.dumps({"order": order, "layers": layers, "colors": colors})
    # Keep the page's script intact whatever a key is called.
    data = data.replace("</", "<\\/")
    today = datetime.date.today()
    template = open(os.path.join(os.path.dirname(__file__), "template.html")).read()
    sys.stdout.write(
        template.replace("__DATA__", data).replace("__DATE__", f"{today.day} {today:%B %Y}")
    )


if __name__ == "__main__":
    main(sys.argv[1:])
