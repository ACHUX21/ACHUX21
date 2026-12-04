"""Render the single profile card from the original portrait."""
from base64 import b64encode
from pathlib import Path
from subprocess import run

HERE = Path(__file__).resolve().parent


def render():
    portrait = b64encode((HERE / "portrait.jpg").read_bytes()).decode()
    plate = f'''<svg xmlns="http://www.w3.org/2000/svg"
        xmlns:xlink="http://www.w3.org/1999/xlink"
        width="1600" height="720" viewBox="0 0 800 360">
      <defs>
        <linearGradient id="edge">
          <stop stop-color="#080609"/>
          <stop offset=".38" stop-color="#080609"/>
          <stop offset=".60" stop-color="#080609" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <rect width="800" height="360" fill="#080609"/>
      <image x="294" y="-10" width="540" height="384"
        xlink:href="data:image/jpeg;base64,{portrait}"/>
      <rect width="800" height="360" fill="url(#edge)"/>
      <g transform="translate(40)" font-family="DejaVu Sans,sans-serif">
        <text y="118" font-family="Liberation Serif,serif" font-size="42"
          letter-spacing="2" fill="#e9e1df">ACHUX<tspan fill="#c27988">21</tspan></text>
        <g font-size="21" fill="#d0c3c8">
          <text y="162">Web security, CTFs</text>
          <text y="191">&amp; AI agent harnesses.</text>
        </g>
        <text y="297" font-family="Liberation Serif,serif" font-style="italic"
          font-size="23" fill="#caabb5">Achraf’s field notes ↗</text>
      </g>
    </svg>'''
    png = run(["rsvg-convert"], input=plate.encode(), capture_output=True, check=True)
    run(["magick", "png:-", "-sampling-factor", "4:4:4", "-quality", "92",
         "-strip", str(HERE / "profile.jpg")], input=png.stdout, check=True)


if __name__ == "__main__":
    render()
