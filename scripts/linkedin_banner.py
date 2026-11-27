"""Banner de LinkedIn (1584×396) con el estilo del perfil de GitHub. Uso: python scripts/linkedin_banner.py <salida.svg>"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import TEMAS, estilo_base, ancho_texto, svg  # noqa: E402

W, H = 1584, 396


def banner(t):
    # La foto de perfil tapa la franja izquierda de abajo: el texto va a la derecha.
    x0 = 700
    areas = ["Web", "Mobile", "Agentes IA", "Automatización"]
    chips, x = [], x0
    for a in areas:
        w = ancho_texto(a, 21) + 70
        chips.append(
            f'<rect x="{x}" y="232" width="{w:.1f}" height="50" rx="25" class="chip"/>'
            f'<circle cx="{x + 26}" cy="257" r="12" class="ok"/>'
            f'<path d="M{x + 20.5} 257l4 4 7-8" class="tick"/>'
            f'<text x="{x + 46}" y="264.5" class="chiptxt">{a}</text>')
        x += w + 14
    puntos = "".join(
        f'<circle cx="{40 + c * 26}" cy="{36 + f * 26}" r="1.8" class="pt"/>'
        for c in range(24) for f in range(13))
    est = estilo_base(t) + f"""
.tit{{font-size:68px;font-weight:800;fill:{t['ink']};letter-spacing:-2px}}
.sub{{font-size:27px;font-weight:400;fill:{t['muted']}}}
.chip{{fill:{t['paper2']};stroke:{t['rule']};stroke-width:1.5}}
.ok{{fill:{t['ok']}}}
.tick{{fill:none;stroke:{t['paper']};stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}}
.chiptxt{{font-size:21px;font-weight:600;fill:{t['ink']}}}
.url{{font-size:21px;font-weight:600;fill:{t['accent']}}}
.pt{{fill:{t['accent']};opacity:.16}}"""
    cuerpo = f"""<defs>
<radialGradient id="a" cx="1250" cy="120" r="620" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['accent']}" stop-opacity=".30"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx="120" cy="420" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['cyan']}" stop-opacity=".14"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>
<linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="{t['paper']}" stop-opacity="0"/><stop offset="1" stop-color="{t['paper']}"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="{t['paper']}"/>
<rect width="{W}" height="{H}" fill="url(#a)"/>
<rect width="{W}" height="{H}" fill="url(#b)"/>
{puntos}
<rect x="300" width="360" height="{H}" fill="url(#f)"/>
<text x="{x0 - 4}" y="138" class="tit">Dev full-stack + IA</text>
<text x="{x0}" y="190" class="sub">Apps web y móviles, y los agentes de IA que las construyen.</text>
{''.join(chips)}
<text x="{x0}" y="346" class="url">github.com/Hutchy147  ·  AllForOne</text>"""
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(banner(TEMAS["dark"]), encoding="utf-8")
