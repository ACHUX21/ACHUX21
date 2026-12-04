# Printing Afterimage

The portrait is cut from one Archimedean spiral. Follow a turn around the upper iris and it returns one line farther out. The avatar's brightness controls how much ink each part of the turn receives. Even the white of the eye is made of the same line.

The seven letters and digits of the masthead are drawn as paths. The marks under the rule carry four ASCII characters. Both covers use the same plate, with the lettering moved below the eyes in the narrow edition.

To pull both prints again, run `python3 press/print.py` from the repository root. The script reads [the source portrait](./portrait.jpg) and writes the two JPEGs beside it. It uses ImageMagick 7 (`magick`), librsvg (`rsvg-convert`), Liberation Serif Italic and the system monospace font. GitHub serves the finished prints directly.
