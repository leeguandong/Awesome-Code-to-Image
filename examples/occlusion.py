"""Two SVGs look identical until the cabin moves. Python 3.9+, no model needed."""

import argparse
from io import BytesIO
from pathlib import Path
from subprocess import PIPE, run

OUTPUT = Path(__file__).with_suffix(".svg")
FRAME = '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="200" viewBox="0 0 320 200">'


def scene(cabin_x, cutout):
    # The incomplete sun omits a 60 x 42 rectangle entirely behind the cabin.
    hole = "M90 64h60v42H90Z" if cutout else ""
    return f"""
  <rect width="320" height="200" fill="#ffefd1"/>
  <path fill="#ed6447" fill-rule="evenodd" d="M55 84a65 65 0 1 0 130 0a65 65 0 1 0 -130 0Z{hole}"/>
  <path fill="#87bcaf" d="M0 87L36 111L58 100L106 137L156 117L173 121L226 73L236 82L246 79L320 127V200H0Z"/>
  <path fill="#fff8de" d="M186 109L226 73L236 82L246 79L283 103L247 89L238 94L227 84L213 103L214 94Z"/>
  <path fill="#368287" d="M0 106L52 121L106 157L173 135L206 141L320 89V200H0Z"/>
  <path fill="#185060" d="M0 139L99 163L173 176L320 122V200H0Z"/>
  <path fill="#112f41" d="M0 158L12 160L23 111L34 164L42 166L51 135L60 169L69 171L76 146L82 174L186 193L239 185L254 148L264 178L274 174L288 116L300 166L320 158V200H0Z"/>
  <path stroke="#112f41" stroke-width="2" d="M0 32H320"/>
  <g transform="translate({cabin_x} 0)" fill="#112f41">
    <rect x="-14" y="28" width="28" height="7" rx="3"/>
    <path d="M-3 32L-9 46H-3V57H3V41H-1L3 32Z"/>
    <rect x="-31" y="51" width="62" height="10" rx="5"/>
    <rect x="-41" y="56" width="82" height="59" rx="15"/>
    <rect x="-38" y="59" width="76" height="52" rx="12" fill="#ffc34a"/>
    <path d="M-29 68H-14V89H-32V74Q-32 68 -29 68ZM-10 68H10V89H-10ZM14 68H29Q32 68 32 74V89H14Z"/>
    <path d="M-27 85L-19 72M18 85L26 72" stroke="#47858a" stroke-width="3"/>
    <path d="M-36 96H36" stroke="#fff8de" stroke-width="4"/>
    <rect x="-9" y="101" width="18" height="4" rx="2"/>
  </g>"""


def triptych():
    panels = (scene(120, False), scene(236, False), scene(236, True))
    groups = [f'<g transform="translate({i * 332} 0)" clip-path="url(#panel)">{svg}\n</g>'
              for i, svg in enumerate(panels)]
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="984" height="200" viewBox="0 0 984 200">',
        '<title>Moving a cable car reveals a missing part of the sun in the last panel</title>',
        '<defs><clipPath id="panel"><rect width="320" height="200" rx="9"/></clipPath></defs>',
        *groups, "</svg>", "",
    ])


def check():
    # Render each scene separately so gutters and offsets do not affect the count.
    from PIL import Image, ImageChops

    def render(x, cutout):
        source = FRAME + scene(x, cutout) + "</svg>"
        png = run(["rsvg-convert"], input=source.encode(), stdout=PIPE, check=True).stdout
        return Image.open(BytesIO(png)).convert("RGB")

    for x, expected in [(120, 0), (236, 60 * 42)]:
        diff = ImageChops.difference(render(x, False), render(x, True))
        count = sum(rgb != (0, 0, 0) for rgb in diff.getdata())
        box = (90, 64, 150, 106) if expected else None
        print(f"cabin_x={x}  different pixels={count}  bounds={diff.getbbox()}")
        if count != expected or diff.getbbox() != box:
            raise SystemExit("Unexpected difference between the complete and incomplete scenes")
    if OUTPUT.read_text(encoding="utf-8") != triptych():
        raise SystemExit("Run python3 examples/occlusion.py to refresh the SVG")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare RGB pixels using Pillow and rsvg-convert")
    if parser.parse_args().check:
        check()
    else:
        OUTPUT.write_text(triptych(), encoding="utf-8")
