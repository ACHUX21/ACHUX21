"""Render the profile image with Python, librsvg and ImageMagick 7."""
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


def render(directory):
    source = b64encode((HERE / "portrait.jpg").read_bytes()).decode()
    plate = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="1680" height="1080" viewBox="0 0 840 540">
      <defs>
        <image id="frame" x="85" y="-175" width="910" height="647"
          xlink:href="data:image/jpeg;base64,{source}"/>
        <linearGradient id="fade" x2="0" y2="1">
          <stop offset=".24" stop-color="#0e0609" stop-opacity="0"/>
          <stop offset=".70" stop-color="#0e0609"/>
        </linearGradient>
        <pattern id="scan" patternUnits="userSpaceOnUse" width="5" height="4">
          <path d="M0 0h5" stroke="#190c12" stroke-width="1"/>
        </pattern>
        <clipPath id="slip"><path d="M0 50h840v6H0zM0 128h840v3H0z"/></clipPath>
      </defs>
      <rect width="840" height="540" fill="#0e0609"/>
      <use xlink:href="#frame"/>
      <g clip-path="url(#slip)"><use xlink:href="#frame" transform="translate(12)"/></g>
      <rect width="840" height="540" fill="url(#scan)" opacity=".4"/>
      <rect width="840" height="540" fill="url(#fade)"/>
      <g transform="translate(48 166) skewX(-4) scale(1.75 1.56)">{wordmark()}</g>
      <path d="M36 348h768" stroke="#713348" stroke-width="2"/>
      <g font-family="DejaVu Sans,sans-serif" fill="#e6e5e7">
        <text x="36" y="394" font-size="34">Achraf · Cybersecurity student in Dalian</text>
        <text x="36" y="445" font-size="33" fill="#d3bdc5">Web bug bounties, CTFs and AI agent harnesses.</text>
        <text x="36" y="505" font-size="30" font-style="italic" font-family="Liberation Serif,serif">Field notes ↗</text>
      </g>
    </svg>'''
    proof = directory / "frame.png"
    run(["rsvg-convert", "-o", str(proof)], input=plate.encode(), check=True)
    run(["magick", str(proof), "-sampling-factor", "4:4:4", "-quality", "92",
         "-strip", str(HERE / "profile.jpg")], check=True)


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        render(Path(directory))
