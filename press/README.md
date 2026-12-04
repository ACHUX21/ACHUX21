# Printing Afterimage

The portrait is cut from one Archimedean spiral. Follow a turn around the upper iris and it returns one line farther out. The avatar's brightness controls how much ink each part of the turn receives. Even the white of the eye is made of the same line.

The seven letters and digits of the masthead are drawn as paths. The marks under the rule carry four ASCII characters. Both covers use the same plate, with the lettering moved below the eyes in the narrow edition.

To pull both prints again, run `python3 press/print.py` from the repository root. The script reads [the source portrait](./portrait.jpg) and writes the two JPEGs beside it. It uses ImageMagick 7 (`magick`), librsvg (`rsvg-convert`), Liberation Serif Italic and the system monospace font. GitHub serves the finished prints directly.

## Reading the margin

From the repository root, run `python3 press/read_margin.py`. The reader takes the rightmost 290 pixels of the last 32 rows. Each cut crosses the lower sample row. Only tall cuts cross the upper row. Eight measurements make a byte, with the leftmost cut carrying the most significant bit. The SHA-256 digest identifies the exact JPEG sampled.

The carbon copy is a typeset enlargement of the first seven readings. The tear withholds the eighth. Run `python3 press/read_margin.py --plate` after reprinting to regenerate [the copy](./carbon-copy.svg). To read the phone edition, pass `press/afterimage-mobile.jpg` as the filename. Both editions carry the same cuts.

[The BASIT illustration](./basit.svg) is a schematic drawn for the case notes. Its red line changes from a packet trace to the seam of an archive to the outline of an eye.
