# keyboard-layout

My ZSA Voyager layout, one `layout.txt` drawn in the keyboard's shape, and
`wireless.txt` for the wireless Voyager with a Navigator trackpad and
trackball: it includes `layout.txt` and adds a layer for the trackball and
the Bluetooth menu, so the two boards never drift apart.
[voyager-keymap](https://github.com/markryall/voyager-keymap) builds it into
QMK firmware and documents the format.

I'm moving to a layout made from my own typing a few keys at a time with
[very-normal](https://github.com/NIH-Industries/very-normal), whose plan
points here. Each stage of the move is a tag, `stage-1`, `stage-2` and so
on, on the commit where that stage's keys went in, so the tags are the
series: what my board looked like at each step.

## Use

With voyager-keymap checked out beside this repo:

```sh
make                  # build the wired firmware
make flash            # build and flash it with zapp
make wireless         # build the wireless firmware
make flash-wireless   # build and flash it
make diagram          # draw every layer as a page and open it
```
