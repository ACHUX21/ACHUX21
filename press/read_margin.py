"""Read the two checked-in prints. Pass --plate to typeset the partial handoff."""
import argparse
from hashlib import sha256
from pathlib import Path
from subprocess import run

HERE = Path(__file__).resolve().parent


def read_marks(path):
    # Read the lightness of the marks on the upper and lower sample rows.
    # The footer has the same right and bottom offsets in both compositions.
    pixels = run(["magick", str(path), "-gravity", "southeast", "-crop",
                  "290x32+0+0", "+repage", "-colorspace", "Gray", "-depth",
                  "8", "gray:-"], capture_output=True, check=True).stdout
    if len(pixels) != 290 * 32:
        raise ValueError("Expected a full 290 by 32 pixel footer")
    groups = []
    for group in range(4):
        bits = ""
        for bit in range(8):
            x = group * 66 + bit * 7
            if pixels[17 * 290 + x] < 180:
                raise ValueError(f"Missing baseline mark in group {group + 1}, cut {bit + 1}")
            bits += "1" if pixels[7 * 290 + x] >= 180 else "0"
        groups.append(bits)
    return groups


def candidates(bits):
    """The last measurement is withheld in the notebook passed to the reader."""
    return [chr(int(bits[:7] + tail, 2)) for tail in "01"]


def carbon_copy(bits):
    marks = []
    for i, bit in enumerate(bits[:7]):
        height = 81 if bit == "1" else 28
        x = 319 + i * 57
        marks.append(f'<path d="M{x} 145v-{height}" stroke="#322131" stroke-width="12"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="192" viewBox="0 0 800 192">
<title>Carbon copy of seven cuts from the first byte</title>
<rect width="800" height="192" rx="2" fill="#191220"/>
<path fill="#ede2d2" d="M0 0H707l-6 14 9 13-11 20 8 13-9 18 7 21-10 20 9 20-8 18 6 13-11 22H0Z"/>
<g font-family="monospace" font-size="18" letter-spacing="1" fill="#603847">
<text x="27" y="30">AFTERIMAGE PRESS</text><text x="28" y="169">BYTE 01</text></g>
<text transform="translate(23 102)" fill="#2c1c2b" font-family="Georgia,serif" font-size="67" font-style="italic">Carbon</text>
<text transform="translate(144 139) rotate(-9)" fill="#a0213e" font-family="Georgia,serif" font-size="41" font-style="italic">copy</text>
<path d="M277 16V176" stroke="#946676" stroke-dasharray="2 6"/>
<g stroke="#96384c" fill="none"><path d="M305 146H697M305 150v-9M697 150v-9"/></g>
{''.join(marks)}
<g fill="#f0c2c8" text-anchor="middle"><text x="751" y="117" font-family="Georgia,serif" font-style="italic" font-size="67">?</text></g>
</svg>
'''


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("print_file", nargs="?", type=Path, default=HERE / "afterimage.jpg")
    parser.add_argument("--plate", action="store_true", help="Regenerate the README's carbon copy")
    args = parser.parse_args()
    groups = read_marks(args.print_file)
    print("Source       ", args.print_file.name)
    print("SHA-256      ", sha256(args.print_file.read_bytes()).hexdigest())
    print("Handoff      ", groups[0][:7] + "?")
    print("Candidates   ", " or ".join(candidates(groups[0])))
    print("Full reading ", " ".join(groups))
    print("ASCII        ", "".join(chr(int(group, 2)) for group in groups))
    if args.plate:
        (HERE / "carbon-copy.svg").write_text(carbon_copy(groups[0]), encoding="utf-8")
