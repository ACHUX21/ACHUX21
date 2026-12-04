"""Render the self-contained profile banners with Python, librsvg and ImageMagick 7."""
from base64 import b64encode
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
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


def wordmark():
    paths = []
    for index, letter in enumerate("ACHUX21"):
        ink = "#e6e5e7" if index < 5 else "#d4556a"
        paths.append(f'<path transform="translate({index*57})" fill="{ink}" '
                     f'fill-rule="evenodd" d="{LETTERS[letter]}"/>')
    return ''.join(paths)


def render(narrow, directory):
    width, height = (720, 640) if narrow else (1440, 470)
    # Place both eyes above the title in the tall crop. The wide crop places
    # the line of sight across the page, with the title on the opposite side.
    px, py, pw = (-5, -112, 760) if narrow else (528, -198, 1060)
    tx, ty, scale = (37, 349, 1.65) if narrow else (47, 135, 1.94)
    # The lower-case signature is quiet enough to leave the handle dominant.
    label = "FIELD NOTES" if narrow else "SECURITY RESEARCH  /  FIELD NOTES"
    source = b64encode((HERE / 'portrait.jpg').read_bytes()).decode()
    ph = pw * 1080 / 1520
    # Two narrow time-shifted bands at the edge of the visible signal.
    band = 119 if narrow else 65
    left = 0 if narrow else 495
    plate = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="{width}" height="{height}" viewBox="0 0 {width} {height}">
      <defs>
        <image id="frame" x="{px}" y="{py}" width="{pw}" height="{ph}" xlink:href="data:image/jpeg;base64,{source}"/>
        <linearGradient id="shade" x2="{0 if narrow else 1}" y2="{1 if narrow else 0}">
          <stop offset="0" stop-color="#0e0609" stop-opacity="{0 if narrow else 1}"/>
          <stop offset="{'.45' if narrow else '.34'}" stop-color="#0e0609" stop-opacity="{.03 if narrow else 1}"/>
          <stop offset="{'.71' if narrow else '.64'}" stop-color="#0e0609" stop-opacity="{1 if narrow else .03}"/>
          <stop offset="1" stop-color="#0e0609" stop-opacity="{1 if narrow else .1}"/>
        </linearGradient>
        <pattern id="scan" patternUnits="userSpaceOnUse" width="8" height="5">
          <path d="M0 0h8" stroke="#0e0609" stroke-width="1.2"/>
        </pattern>
        <clipPath id="slip"><path d="M{left} {band}h{width}v9H{left}z M{left} {band+108}h{width}v3H{left}z"/></clipPath>
      </defs>
      <rect width="100%" height="100%" fill="#0e0609"/>
      <use xlink:href="#frame"/>
      <g clip-path="url(#slip)"><use xlink:href="#frame" transform="translate(19)"/></g>
      <rect width="100%" height="100%" fill="url(#scan)" opacity=".42"/>
      <rect width="100%" height="100%" fill="url(#shade)"/>
      <path d="M0 {ty-13}H{tx-12}" stroke="#a73c51" stroke-width="3"/>
      <text x="{tx}" y="{ty-22}" fill="#d6c8c8" font-family="monospace" font-size="{21 if narrow else 20}" letter-spacing="3">{label}</text>
      <g transform="translate({tx+9} {ty}) skewX(-4) scale({scale} {scale*1.13})">{wordmark()}</g>
      <path d="M{tx} {height-72}H{width-tx}" stroke="#915461"/>
      <text x="{tx}" y="{height-29}" fill="#e6e5e7" font-family="Liberation Serif,serif" font-style="italic" font-size="34">Achraf</text>
      <text x="{width-tx}" y="{height-29}" fill="#c8b9bb" font-family="monospace" font-size="20" text-anchor="end" letter-spacing="2">DALIAN, CN</text>
    </svg>'''
    proof = directory / 'frame.png'
    run(['rsvg-convert', '-o', str(proof)], input=plate.encode(), check=True)
    name = 'signal-narrow.jpg' if narrow else 'signal.jpg'
    run(['magick', str(proof), '-sampling-factor', '4:4:4', '-quality', '92',
         '-strip', str(HERE / name)], check=True)


if __name__ == '__main__':
    with TemporaryDirectory() as directory:
        for narrow in (False, True):
            render(narrow, Path(directory))
