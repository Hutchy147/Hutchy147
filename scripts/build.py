"""Genera los SVG del perfil (versión oscura y clara) en assets/.

Uso: python scripts/build.py
Tipografía: Bricolage Grotesque (OFL), recortada a latín y embebida en cada SVG.
"""
import base64
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"
FUENTE = base64.b64encode((RAIZ / "scripts" / "brico-sub.woff2").read_bytes()).decode()
FOTO = base64.b64encode((RAIZ / "scripts" / "foto-hero.jpg").read_bytes()).decode()

TEMAS = {
    "dark": dict(paper="#0d0b18", paper2="#16132a", rule="#2c2748", ink="#eeeaf8",
                 muted="#a7a2c2", accent="#b49cff", cyan="#5ad8ec", pink="#f28cc4",
                 ok="#5be0a4", bloom=".30"),
    "light": dict(paper="#f8f6fd", paper2="#efebf9", rule="#d8d1ee", ink="#17132b",
                  muted="#57516f", accent="#6a3fe0", cyan="#0b7f94", pink="#b8306f",
                  ok="#13895a", bloom=".16"),
}

SANS = "'Brico', 'Segoe UI', Helvetica, Arial, sans-serif"


def estilo_base(t):
    return f"""@font-face{{font-family:'Brico';src:url(data:font/woff2;base64,{FUENTE}) format('woff2');font-weight:200 800}}
text{{font-family:{SANS};font-optical-sizing:auto}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}"""


def ancho_texto(s, px):
    """Ancho aproximado de una línea en Bricolage (sirve para centrar píldoras)."""
    return sum(0.33 if c in " il.,·'" else 0.62 if c.isupper() else 0.53 for c in s) * px


def svg(w, h, cuerpo, estilo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{titulo}">'
            f"<title>{titulo}</title><style>{estilo}</style>{cuerpo}</svg>")


# ───────────────────────── hero ─────────────────────────
def hero(t):
    cx, cy = 935, 210
    satelites = [  # (texto, x, y, duración, amplitud, desfase)
        ("Web", 790, 92, 4.0, 7, 0.0),
        ("Agentes IA", 1088, 96, 5.5, 6, 1.6),
        ("Mobile", 1096, 330, 3.6, 8, 0.9),
        ("Automatización", 770, 336, 4.8, 6, 2.4),
    ]
    piezas = []
    for i, (txt, x, y, dur, amp, des) in enumerate(satelites):
        w = ancho_texto(txt, 19) + 36
        piezas.append(
            f'<line x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" class="hilo" style="animation-delay:-{des}s"/>')
        piezas.append(
            f'<g class="flota" style="--a:{amp}px;animation-duration:{dur}s;animation-delay:-{des}s">'
            f'<rect x="{x - w / 2:.1f}" y="{y - 20}" width="{w:.1f}" height="40" rx="20" class="pill"/>'
            f'<text x="{x}" y="{y + 6.5}" text-anchor="middle" class="pilltxt">{txt}</text></g>')
    estilo = estilo_base(t) + f"""
.nombre{{font-size:90px;font-weight:800;fill:{t['ink']};letter-spacing:-2.4px}}
.rol{{font-size:33px;font-weight:600;fill:{t['accent']};letter-spacing:-.4px}}
.bajada{{font-size:21px;font-weight:400;fill:{t['muted']}}}
.estado{{font-size:18px;font-weight:500;fill:{t['ink']}}}
.pill{{fill:{t['paper2']};stroke:{t['rule']};stroke-width:1.5}}
.pilltxt{{font-size:19px;font-weight:600;fill:{t['ink']}}}
.hilo{{stroke:{t['accent']};stroke-width:1.4;stroke-dasharray:5 9;opacity:.5;animation:fluye 2.4s linear infinite}}
@keyframes fluye{{to{{stroke-dashoffset:-56}}}}
.flota{{animation:flota 4s ease-in-out infinite alternate}}
@keyframes flota{{from{{transform:translateY(calc(var(--a) * -1))}}to{{transform:translateY(var(--a))}}}}
.orbita{{fill:none;stroke:{t['accent']};stroke-width:1.5;stroke-dasharray:2 10;stroke-linecap:round;opacity:.7;transform-origin:{cx}px {cy}px;animation:gira 40s linear infinite}}
@keyframes gira{{to{{transform:rotate(360deg)}}}}
.vivo{{fill:{t['ok']}}}
.halo{{fill:{t['ok']};transform-box:fill-box;transform-origin:center;animation:halo 2.4s ease-out infinite}}
@keyframes halo{{0%{{transform:scale(1);opacity:.6}}100%{{transform:scale(2.8);opacity:0}}}}"""
    cuerpo = f"""<defs>
<radialGradient id="bl" cx="{cx}" cy="{cy}" r="430" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['bloom']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<radialGradient id="bl2" cx="80" cy="420" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['cyan']}" stop-opacity=".12"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>
<clipPath id="cf"><circle cx="{cx}" cy="{cy}" r="90"/></clipPath>
</defs>
<rect width="1200" height="420" rx="28" fill="{t['paper']}"/>
<rect width="1200" height="420" rx="28" fill="url(#bl)"/>
<rect width="1200" height="420" rx="28" fill="url(#bl2)"/>
<rect x=".75" y=".75" width="1198.5" height="418.5" rx="27.5" fill="none" stroke="{t['rule']}" stroke-width="1.5"/>
<text x="72" y="172" class="nombre">Mateo Gómez</text>
<text x="74" y="226" class="rol">Dev full-stack + IA</text>
<text x="74" y="282" class="bajada">Hago apps web y móviles de punta a punta,</text>
<text x="74" y="312" class="bajada">y los agentes de IA que me ayudan a construirlas.</text>
<circle cx="83" cy="362" r="6" class="halo"/><circle cx="83" cy="362" r="6" class="vivo"/>
<text x="100" y="368" class="estado">Ahora: armando AllForOne</text>
{''.join(piezas)}
<circle cx="{cx}" cy="{cy}" r="116" class="orbita"/>
<circle cx="{cx}" cy="{cy}" r="95" fill="{t['paper']}" stroke="{t['accent']}" stroke-width="2.5"/>
<image href="data:image/jpeg;base64,{FOTO}" xlink:href="data:image/jpeg;base64,{FOTO}" x="{cx - 90}" y="{cy - 90}" width="180" height="180" clip-path="url(#cf)" preserveAspectRatio="xMidYMid slice"/>"""
    return svg(1200, 420, cuerpo, estilo, "Mateo Gómez, dev full-stack + IA")


# ───────────────────────── flujo de trabajo ─────────────────────────
ICONOS = {
    "plan": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 2.5h6v3H9z"/><path d="M9 13.2l2 2 4-4.2"/>',
    "codigo": '<path d="M8 7.5L3.5 12 8 16.5M16 7.5l4.5 4.5-4.5 4.5M13.6 5l-3.2 14"/>',
    "revision": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "qa": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18"/><path d="M9 14.6l2 2 4-4.2"/>',
    "entrega": '<circle cx="6" cy="5.5" r="2.2"/><circle cx="6" cy="18.5" r="2.2"/><circle cx="18" cy="8.5" r="2.2"/><path d="M6 7.7v8.6"/><path d="M18 10.7c0 4.3-5 5.3-9.9 6.6"/>',
}

ESTACIONES = [
    ("plan", "Planificar", ["Criterios y casos tristes", "antes de escribir código"]),
    ("codigo", "Construir", ["Cambio mínimo, en etapas,", "con agentes de IA"]),
    ("revision", "Revisar", ["Revisión en frío, con", "ojos que no lo escribieron"]),
    ("qa", "Probar", ["QA con Playwright,", "de celular a escritorio"]),
    ("entrega", "Entregar", ["PR con cada criterio", "verificado y explicado"]),
]


def flujo(t):
    xs = [120, 360, 600, 840, 1080]
    y = 104
    dur = 9.0
    mov, pausa = 0.13, 0.07  # fracciones del ciclo
    # posiciones del punto: llega a cada estación, se queda, sigue
    frames, llegadas = [], []
    f = 0.04
    frames.append((0.0, 0, 0))
    frames.append((f, 0, 1))
    llegadas.append(f)
    for i in range(1, 5):
        frames.append((f + pausa, xs[i - 1] - xs[0], 1))
        f += pausa + mov
        frames.append((f, xs[i] - xs[0], 1))
        llegadas.append(f)
    frames.append((f + 0.08, xs[-1] - xs[0], 1))
    frames.append((f + 0.12, xs[-1] - xs[0], 0))
    frames.append((1.0, xs[-1] - xs[0], 0))
    kf_punto = "".join(
        f"{p * 100:.1f}%{{transform:translateX({dx}px);opacity:{o}}}" for p, dx, o in frames)
    kf_est = []
    for i, ll in enumerate(llegadas):
        a, b, c = max(ll - 0.005, 0), ll + 0.01, min(ll + pausa + 0.18, 0.99)
        kf_est.append(
            f"@keyframes e{i}{{0%,{a * 100:.1f}%{{stroke:{t['rule']};fill:{t['paper2']}}}"
            f"{b * 100:.1f}%{{stroke:{t['accent']};fill:{t['paper']}}}"
            f"{c * 100:.1f}%,100%{{stroke:{t['rule']};fill:{t['paper2']}}}}}")
    estilo = estilo_base(t) + f"""
.riel{{stroke:{t['rule']};stroke-width:2}}
.est{{stroke:{t['rule']};stroke-width:2;fill:{t['paper2']};animation-duration:{dur}s;animation-iteration-count:infinite;animation-timing-function:ease-out}}
.ico{{fill:none;stroke:{t['ink']};stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
.etq{{font-size:25px;font-weight:700;fill:{t['ink']};letter-spacing:-.3px}}
.cap{{font-size:18px;font-weight:400;fill:{t['muted']}}}
.punto{{animation:viaja {dur}s cubic-bezier(.65,0,.35,1) infinite}}
@keyframes viaja{{{kf_punto}}}
{''.join(kf_est)}"""
    partes = [f'<line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" class="riel"/>']
    partes.append(
        f'<g class="punto"><circle cx="{xs[0]}" cy="{y}" r="14" fill="{t["accent"]}" opacity=".22"/>'
        f'<circle cx="{xs[0]}" cy="{y}" r="6" fill="{t["accent"]}"/></g>')
    for i, (x, (ico, etq, cap)) in enumerate(zip(xs, ESTACIONES)):
        partes.append(
            f'<circle cx="{x}" cy="{y}" r="42" class="est" style="animation-name:e{i}"/>'
            f'<g transform="translate({x - 19.2} {y - 19.2}) scale(1.6)" class="ico">{ICONOS[ico]}</g>'
            f'<text x="{x}" y="{y + 92}" text-anchor="middle" class="etq">{etq}</text>'
            f'<text x="{x}" y="{y + 126}" text-anchor="middle" class="cap">{cap[0]}</text>'
            f'<text x="{x}" y="{y + 150}" text-anchor="middle" class="cap">{cap[1]}</text>')
    return svg(1200, 280, "".join(partes), estilo,
               "Cómo trabajo: planificar, construir, revisar, probar y entregar")


# ───────────────────────── tarjeta AllForOne ─────────────────────────
def allforone(t):
    cx, cy = 985, 172
    nodos = [  # (dx, dy, color, dur, desfase)
        (-150, -70, "accent", 4.2, 0), (-40, -118, "cyan", 5.4, 1.1), (95, -95, "pink", 3.8, 2.0),
        (150, 10, "accent", 4.9, .6), (100, 105, "cyan", 4.4, 1.7), (-25, 120, "pink", 5.1, .3),
        (-140, 60, "cyan", 3.9, 2.5),
    ]
    partes = []
    for dx, dy, col, dur, des in nodos:
        x, y = cx + dx, cy + dy
        partes.append(f'<line x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" stroke="{t[col]}" class="hilo" style="animation-delay:-{des}s"/>')
        partes.append(
            f'<g class="flota" style="animation-duration:{dur}s;animation-delay:-{des}s">'
            f'<circle cx="{x}" cy="{y}" r="11" fill="{t["paper"]}" stroke="{t[col]}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y}" r="4" fill="{t[col]}"/></g>')
    tags = ["Claude Code", "MCP", "Skills", "Plugins"]
    x = 64
    for tg in tags:
        w = ancho_texto(tg, 17) + 30
        partes.append(f'<rect x="{x}" y="226" width="{w:.1f}" height="34" rx="17" class="tag"/>'
                      f'<text x="{x + w / 2:.1f}" y="248.5" text-anchor="middle" class="tagtxt">{tg}</text>')
        x += w + 10
    estilo = estilo_base(t) + f"""
.tit{{font-size:58px;font-weight:800;fill:{t['ink']};letter-spacing:-1.6px}}
.desc{{font-size:22px;font-weight:400;fill:{t['muted']}}}
.tag{{fill:none;stroke:{t['rule']};stroke-width:1.5}}
.tagtxt{{font-size:17px;font-weight:600;fill:{t['ink']}}}
.cta{{font-size:21px;font-weight:700;fill:{t['accent']}}}
.hilo{{stroke-width:1.4;stroke-dasharray:5 9;opacity:.55;animation:fluye 2.2s linear infinite}}
@keyframes fluye{{to{{stroke-dashoffset:-56}}}}
.flota{{animation:flota 4s ease-in-out infinite alternate}}
@keyframes flota{{from{{transform:translateY(-6px)}}to{{transform:translateY(6px)}}}}
.orbe{{transform-box:fill-box;transform-origin:center;animation:late 3s ease-in-out infinite}}
@keyframes late{{50%{{transform:scale(1.05)}}}}"""
    cuerpo = f"""<defs><radialGradient id="g" cx="{cx}" cy="{cy}" r="260" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['bloom']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient></defs>
<rect x=".75" y=".75" width="1198.5" height="338.5" rx="24" fill="{t['paper2']}" stroke="{t['rule']}" stroke-width="1.5"/>
<rect x="720" y="1" width="479" height="338" fill="url(#g)"/>
<text x="62" y="104" class="tit">AllForOne</text>
<text x="64" y="152" class="desc">Los repos que los reels te piden «comentá X» para pasártelos.</text>
<text x="64" y="184" class="desc">Acá, gratis, verificados y listos para instalar.</text>
{''.join(partes[-len(tags):])}
<text x="64" y="304" class="cta">+140 repos · 12 áreas · español e inglés  →</text>
{''.join(partes[:-len(tags)])}
<circle cx="{cx}" cy="{cy}" r="30" fill="{t['accent']}" class="orbe"/>
<circle cx="{cx}" cy="{cy}" r="12" fill="{t['paper']}"/>"""
    return svg(1200, 340, cuerpo, estilo, "AllForOne: repos de Claude Code verificados")


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    from variantes import c_checklist  # portada elegida: la C
    for nombre, fn in [("hero", c_checklist), ("flujo", flujo), ("allforone", allforone)]:
        for tema, t in TEMAS.items():
            p = ASSETS / f"{nombre}-{tema}.svg"
            p.write_text(fn(t), encoding="utf-8")
            print(p.relative_to(RAIZ), f"{p.stat().st_size // 1024} KB")
