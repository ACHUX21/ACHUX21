"""Reprint both profile covers with Python 3, ImageMagick 7 and librsvg."""
from base64 import b64encode
from math import atan2, hypot, tau
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAPER = "#f2e7dc"
RED = "#ee354b"
# Hand-cut condensed capitals. Each glyph occupies a 52 × 100 unit cell.
LETTERS = {
    "A": "M0 100 14 0H38L52 100H36L33 76H18L15 100ZM20 61H31L26 20Z",
    "C": "M49 5V26L32 19H21L16 24V77L21 82H32L49 74V95L37 100H13L0 87V13L13 0H36Z",
    "H": "M0 0H16V40H34V0H50V100H34V57H16V100H0Z",
    "U": "M0 0H16V77L21 83H29L34 77V0H50V86L36 100H14L0 86Z",
    "X": "M0 0H18L27 32L36 0H52L35 48L53 100H35L25 63L15 100H0L17 49Z",
    "2": "M0 7 14 0H37L50 13V40L18 82H50V100H0V80L34 35V22L29 17H20L0 28Z",
    "1": "M0 17 22 0H37V84H49V100H6V84H20V23L0 36Z",
}


def engraved_face():
    width, height = 880, 780
    pixels = run(["magick", str(HERE / "portrait.jpg"), "-resize", "1100x",
                  "-gravity", "center", "-crop", f"{width}x{height}+0+0",
                  "+repage", "-depth", "8", "rgb:-"], capture_output=True, check=True).stdout
    assert len(pixels) == width * height * 3
    result = bytearray(len(pixels))
    for y in range(height):
        for x in range(width):
            i = (y * width + x) * 3
            r, g, b = pixels[i:i + 3]
            # One Archimedean spiral, centred on the brighter, upper iris.
            dx, dy = x - 545, y - 257
            phase = (hypot(dx, dy) / 6.8 - atan2(dy, dx) / tau) % 1
            luminosity = (.4*r + .4*g + .2*b) / 255
            tone = luminosity ** .54
            coverage = min(1, max(0, (tone * .53 - abs(phase - .5)) * 6 + .25))
            # Three inks emerge in sequence: violet shadows, carmine, warm paper.
            shadow = (114, 77, 122)
            middle = (218, 52, 80)
            light = (255, 243, 227)
            low, high = (shadow, middle) if tone < .45 else (middle, light)
            mix = tone / .45 if tone < .45 else min(1, (tone - .45) / .37)
            for c, base in enumerate((18, 13, 23)):
                ink = low[c] + (high[c] - low[c]) * mix
                result[i+c] = round(base + (ink-base) * coverage)
    ppm = f"P6\n{width} {height}\n255\n".encode() + result
    png = run(["magick", "ppm:-", "png:-"], input=ppm, capture_output=True, check=True)
    return b64encode(png.stdout).decode()


def wordmark():
    glyphs = []
    for n, char in enumerate("ACHUX21"):
        ink = PAPER if n < 5 else RED
        glyphs.append(f'<path transform="translate({n*57})" fill="{ink}" '
                      f'fill-rule="evenodd" d="{LETTERS[char]}"/>')
    return ''.join(glyphs)


def imprint(width, height):
    """Set four ASCII sorts along the baseline, most significant bit first."""
    marks = []
    for group, letter in enumerate(b"IRIS"):
        for bit in range(8):
            x = width - 290 + group * 66 + bit * 7
            length = 18 if letter & (128 >> bit) else 6
            marks.append(f"M{x} {height-13}v-{length}")
    return " ".join(marks)


def print_cover(face, mobile, directory):
    w, h = (650, 690) if mobile else (1280, 530)
    # A full-bleed portrait sits behind the masthead on the narrow edition.
    px, py, pw = (80, -55, 665) if mobile else (475, -110, 855)
    title_y, scale = (488, 1.35) if mobile else (206, 1.66)
    label_y = 453 if mobile else 164
    plate = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
        width="{w}" height="{h}" viewBox="0 0 {w} {h}">
      <rect width="{w}" height="{h}" fill="#120d17"/>
      <image x="{px}" y="{py}" width="{pw}" height="{pw*780/880}" xlink:href="data:image/png;base64,{face}"/>
      <g fill="{PAPER}" font-family="Liberation Serif,serif" font-style="italic">
        <text x="38" y="{label_y}" font-size="63">Afterimage</text>
      </g>
      <g transform="translate(39 {title_y}) skewX(-3) scale({scale}  {scale*1.12})">{wordmark()}</g>
      <path d="M38 {h-43}H{w-38}" stroke="#aa848e"/>
      <g fill="{PAPER}" font-family="monospace" font-size="20" letter-spacing="2">
        <text x="38" y="{h-15}">SPIRAL PRINT</text>

      </g>
      <path d="{imprint(w, h)}" fill="none" stroke="{PAPER}" stroke-width="3"/>
    </svg>'''
    raster = directory / "cover.png"
    run(["rsvg-convert", "-o", str(raster)], input=plate.encode(), check=True)
    name = "afterimage-mobile.jpg" if mobile else "afterimage.jpg"
    run(["magick", str(raster), "-sampling-factor", "4:4:4", "-quality", "93",
         "-strip", str(HERE / name)], check=True)


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        face = engraved_face()
        for mobile in (False, True):
            print_cover(face, mobile, Path(temp))
