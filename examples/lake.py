"""Render three editions of one landscape. Run with Python 3, no dependencies."""

from pathlib import Path
from random import Random

# Sky, sun, snow, far ridge, ridge, forest, water, reflection, foreground.
PALETTES = [
    ("dawn", 92, 78, "ffdfb1 fa6845 fff3d2 f3a16f c86a56 823e48 f69771 fff0b3 38283f"),
    ("noon", 178, 42, "94dada fff3ab fffce5 69b4bc 3d899f 245978 54babe e7f5d5 142f49"),
    ("dusk", 260, 81, "8076bc ffdba3 f5d1b9 b68dbc 775694 493e7e 6964a6 ffc3a2 242347"),
]


def panel(name, x, y, palette):
    sky, sun, snow, far, mid, wood, water, light, ink = palette.split()
    rng = Random(23)  # Geometry stays fixed across the three colorways.
    lines = []

    def path(d, color, opacity=1):
        lines.append(f'<path d="{d}" fill="#{color}" opacity="{opacity}"/>')

    def pine(px, base, height, color):
        if height < 19:
            path(f"M{px} {base-height}l-2 {height}h4Z", color)
            return
        lines.append(f'<path transform="translate({px} {base+4}) scale({height/100:.2f})" '
                     f'd="M0 -100L-10 -58L-6 -60L-14 -30L-9 -33L-18 0H18L9 -33L14 -30L6 -60L10 -58Z" fill="#{color}"/>')

    path("M0 0H360V208H0Z", sky)
    lines.append(f'<circle id="sun-{name}" cx="{x}" cy="{y}" r="33" fill="#{sun}"/>')
    path("M15 55Q67 50 92 54L133 56H15Z M213 66L273 61L343 66Z", snow, 0.55)
    path("M0 95L31 82L46 86L66 78L100 101L116 97L135 108L213 76L234 91L253 96L280 82L302 89L339 70L360 81V135H0Z", far)
    path("M0 106L56 94L88 102L117 94L156 70L168 73L196 54L213 68L224 71L271 103L306 113L360 90V139H0Z", mid)
    path("M117 94L156 70L168 73L196 54L213 68L224 71L250 89L220 77L223 84L197 65L188 82L187 72L163 89L170 79L155 77Z", snow)
    path("M196 54L213 68L224 71L271 103L303 113L241 114L197 65Z", wood, 0.33)
    for px, py, size in [(51, 31, 9), (78, 37, 6), (67, 23, 5)]:
        lines.append(f'<path transform="translate({px} {py}) scale({size})" '
                     f'd="M-1 0Q-.4 0 0 .45Q.35 -.2 1 -.35Q.3 0 0 .72Z" fill="#{ink}"/>')
    path("M0 85L176 131L360 85V139H0Z", wood)
    for px in range(0, 362, 3):
        base = int(132 - 0.26 * abs(px - 178))
        pine(px, base + 2, rng.randrange(6, 18), wood)
    path("M0 129H360V208H0Z", water)
    for row in range(21):
        cy = 129 + row * 3
        half = rng.randint(4, 26) + row // 2
        center = x + rng.randint(-10, 10)
        path(f"M{center-half} {cy}h{2*half}l-6 1.6h{-2*half}Z", light, 0.86)
    for _ in range(38):
        path(f"M{rng.randrange(360)} {rng.randrange(131, 200)}h{rng.randrange(6, 42)}l-3 1Z", snow, 0.49)
    path("M211 157H241L236 161H216Z M225 155V131H226V155Z", ink)
    path("M223 133L213 155H223Z M228 138V155H238Z", snow)
    path("M213 163H238L231 164H211Z M220 166H233L225 167Z", ink, 0.6)
    path("M0 128Q32 135 77 161L129 179L173 186L139 189L198 208H0Z M360 149L331 159L300 178L270 186L322 187L237 208H360Z", ink)
    for px, base, height in [(8, 145, 64), (25, 147, 39), (38, 155, 66), (56, 160, 42),
                             (69, 163, 32), (88, 170, 49), (100, 174, 23), (115, 180, 19),
                             (307, 180, 29), (321, 178, 51), (339, 172, 41), (353, 165, 65)]:
        pine(px, base, height, ink)
    return "\n".join(lines)


def render():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1104 208" width="1104" height="208">',
           '<title>One lake, three times of day</title>',
           '<defs><clipPath id="frame"><rect width="360" height="208" rx="10"/></clipPath></defs>']
    for i, settings in enumerate(PALETTES):
        svg.append(f'<g id="{settings[0]}" transform="translate({372*i} 0)" clip-path="url(#frame)">')
        svg.extend([panel(*settings), '</g>'])
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    Path(__file__).with_name("lake.svg").write_text(render(), encoding="utf-8")
