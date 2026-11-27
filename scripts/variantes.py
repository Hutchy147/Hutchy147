"""Variaciones del hero (sin foto) para elegir. Uso: python scripts/variantes.py <carpeta-salida>"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import TEMAS, estilo_base, ancho_texto, svg  # noqa: E402

W, H = 1200, 420


def marco(t, extra_defs="", cx=935, cy=210):
    return f"""<defs>
<radialGradient id="bl" cx="{cx}" cy="{cy}" r="430" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['bloom']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<radialGradient id="bl2" cx="80" cy="420" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{t['cyan']}" stop-opacity=".12"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>{extra_defs}
</defs>
<rect width="{W}" height="{H}" rx="28" fill="{t['paper']}"/>
<rect width="{W}" height="{H}" rx="28" fill="url(#bl)"/>
<rect width="{W}" height="{H}" rx="28" fill="url(#bl2)"/>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="27.5" fill="none" stroke="{t['rule']}" stroke-width="1.5"/>"""


def css_texto(t):
    return f"""
.nombre{{font-size:90px;font-weight:800;fill:{t['ink']};letter-spacing:-2.4px}}
.rol{{font-size:33px;font-weight:600;fill:{t['accent']};letter-spacing:-.4px}}
.bajada{{font-size:21px;font-weight:400;fill:{t['muted']}}}
.estado{{font-size:18px;font-weight:500;fill:{t['ink']}}}
.estudio{{font-size:16px;font-weight:500;fill:{t['muted']}}}
.vivo{{fill:{t['ok']}}}
.halo{{fill:{t['ok']};transform-box:fill-box;transform-origin:center;animation:halo 2.4s ease-out infinite}}
@keyframes halo{{0%{{transform:scale(1);opacity:.6}}100%{{transform:scale(2.8);opacity:0}}}}"""


TEXTO = """<text x="72" y="172" class="nombre">Mateo Gómez</text>
<text x="74" y="226" class="rol">Dev full-stack + IA</text>
<text x="74" y="282" class="bajada">Hago apps web y móviles de punta a punta,</text>
<text x="74" y="312" class="bajada">y los agentes de IA que me ayudan a construirlas.</text>
<circle cx="83" cy="362" r="6" class="halo"/><circle cx="83" cy="362" r="6" class="vivo"/>
<text x="100" y="368" class="estado">Ahora: armando AllForOne</text>
<text x="74" y="398" class="estudio">Estudiante de 3.er año · Tecnicatura en Desarrollo de Software</text>"""


# A ── Constelación con monograma: el mismo esquema, con «MG» al centro
def a_constelacion(t):
    cx, cy = 935, 210
    sat = [("Web", 790, 92, 4.0, 7, 0.0), ("Agentes IA", 1088, 96, 5.5, 6, 1.6),
           ("Mobile", 1096, 330, 3.6, 8, 0.9), ("Automatización", 770, 336, 4.8, 6, 2.4)]
    p = []
    for txt, x, y, dur, amp, des in sat:
        w = ancho_texto(txt, 19) + 36
        p.append(f'<line x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" class="hilo" style="animation-delay:-{des}s"/>')
        p.append(f'<g class="flota" style="--a:{amp}px;animation-duration:{dur}s;animation-delay:-{des}s">'
                 f'<rect x="{x - w / 2:.1f}" y="{y - 20}" width="{w:.1f}" height="40" rx="20" class="pill"/>'
                 f'<text x="{x}" y="{y + 6.5}" text-anchor="middle" class="pilltxt">{txt}</text></g>')
    est = estilo_base(t) + css_texto(t) + f"""
.pill{{fill:{t['paper2']};stroke:{t['rule']};stroke-width:1.5}}
.pilltxt{{font-size:19px;font-weight:600;fill:{t['ink']}}}
.hilo{{stroke:{t['accent']};stroke-width:1.4;stroke-dasharray:5 9;opacity:.5;animation:fluye 2.4s linear infinite}}
@keyframes fluye{{to{{stroke-dashoffset:-56}}}}
.flota{{animation:flota 4s ease-in-out infinite alternate}}
@keyframes flota{{from{{transform:translateY(calc(var(--a) * -1))}}to{{transform:translateY(var(--a))}}}}
.orbita{{fill:none;stroke:{t['accent']};stroke-width:1.5;stroke-dasharray:2 10;stroke-linecap:round;opacity:.7;transform-origin:{cx}px {cy}px;animation:gira 40s linear infinite}}
.orbita2{{fill:none;stroke:{t['cyan']};stroke-width:1.2;stroke-dasharray:1 14;stroke-linecap:round;opacity:.6;transform-origin:{cx}px {cy}px;animation:gira 60s linear infinite reverse}}
@keyframes gira{{to{{transform:rotate(360deg)}}}}
.nucleo{{fill:{t['paper2']};stroke:{t['accent']};stroke-width:2.5}}
.late{{fill:{t['accent']};opacity:.18;transform-box:fill-box;transform-origin:center;animation:late 3.2s ease-in-out infinite}}
@keyframes late{{50%{{transform:scale(1.08);opacity:.3}}}}
.mg{{font-size:64px;font-weight:800;fill:{t['ink']};letter-spacing:-2px}}"""
    cuerpo = marco(t) + TEXTO + "".join(p) + f"""
<circle cx="{cx}" cy="{cy}" r="140" class="orbita2"/>
<circle cx="{cx}" cy="{cy}" r="112" class="orbita"/>
<circle cx="{cx}" cy="{cy}" r="88" class="late"/>
<circle cx="{cx}" cy="{cy}" r="72" class="nucleo"/>
<text x="{cx}" y="{cy + 22}" text-anchor="middle" class="mg">MG</text>"""
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


# B ── Monograma que se dibuja
def b_monograma(t):
    cx, cy = 912, 228
    est = estilo_base(t) + css_texto(t) + f"""
.trazo{{font-size:220px;font-weight:800;letter-spacing:-8px;fill:{t['ink']};fill-opacity:1;stroke:{t['accent']};stroke-width:2.5;stroke-dasharray:1400;stroke-dashoffset:0;animation:dibuja 9s cubic-bezier(.65,0,.35,1) infinite}}
@keyframes dibuja{{0%{{stroke-dashoffset:1400;fill-opacity:0}}28%{{stroke-dashoffset:0;fill-opacity:0}}40%,88%{{stroke-dashoffset:0;fill-opacity:1}}100%{{stroke-dashoffset:0;fill-opacity:0}}}}
.sombra{{font-size:220px;font-weight:800;letter-spacing:-8px;fill:none;stroke:{t['rule']};stroke-width:1.5}}
.areas{{font-size:19px;font-weight:600;fill:{t['muted']};letter-spacing:.4px}}
.sep{{fill:{t['accent']};font-weight:800}}"""
    sep = f'<tspan class="sep"> · </tspan>'
    partes = [f'<text x="{cx}" y="{cy + 100}" text-anchor="middle" class="areas">' + sep.join(["Web", "Mobile", "Agentes IA", "Automatización"]) + '</text>']
    cuerpo = marco(t, cx=cx, cy=cy - 30) + TEXTO + f"""
<text x="{cx}" y="{cy + 40}" text-anchor="middle" class="sombra">MG</text>
<text x="{cx}" y="{cy + 40}" text-anchor="middle" class="trazo">MG</text>
{''.join(partes)}"""
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


# C ── Lo que hago, con checks que se van completando
def c_checklist(t):
    filas = [("Web", "React · Vite · Supabase"), ("Mobile", "React Native · Expo"),
             ("Agentes IA", "Claude Code · MCP · skills"), ("Automatización", "Python · bots · scraping")]
    x0, y0, w, h, gap = 700, 62, 440, 66, 12
    dur = 8.0
    p = [f'<rect x="{x0 - 22}" y="{y0 - 22}" width="{w + 44}" height="{4 * h + 3 * gap + 44}" rx="22" class="panel"/>']
    kf = []
    for i, (tit, sub) in enumerate(filas):
        y = y0 + i * (h + gap)
        a = 4 + i * 16          # empieza a cargar
        b = a + 12              # listo
        kf.append(f"@keyframes c{i}{{0%,{a}%{{opacity:0;transform:scale(.4)}}{b}%{{opacity:1;transform:scale(1.15)}}{b + 3}%,92%{{opacity:1;transform:scale(1)}}100%{{opacity:0;transform:scale(1)}}}}")
        kf.append(f"@keyframes b{i}{{0%,{a}%{{transform:scaleX(0)}}{b}%,92%{{transform:scaleX(1)}}100%{{transform:scaleX(1);opacity:0}}}}")
        kf.append(f"@keyframes r{i}{{0%,{a - 1}%{{stroke:{t['rule']}}}{a}%,{b}%{{stroke:{t['accent']}}}{b + 6}%,100%{{stroke:{t['rule']}}}}}")
        p.append(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="14" class="fila" style="animation-name:r{i}"/>'
                 f'<rect x="{x0 + 1}" y="{y + h - 4}" width="{w - 2}" height="3" class="barra" style="animation-name:b{i}"/>'
                 f'<circle cx="{x0 + 36}" cy="{y + h / 2}" r="14" class="aro"/>'
                 f'<g class="check" style="animation-name:c{i}"><circle cx="{x0 + 36}" cy="{y + h / 2}" r="14" class="okbg"/>'
                 f'<path d="M{x0 + 29} {y + h / 2}l5 5 9-10" class="tick"/></g>'
                 f'<text x="{x0 + 66}" y="{y + 30}" class="ftit">{tit}</text>'
                 f'<text x="{x0 + 66}" y="{y + 52}" class="fsub">{sub}</text>')
    est = estilo_base(t) + css_texto(t) + f"""
.panel{{fill:{t['paper2']};stroke:{t['rule']};stroke-width:1.5;opacity:.9}}
.fila{{fill:{t['paper']};stroke:{t['rule']};stroke-width:1.5;animation-duration:{dur}s;animation-iteration-count:infinite}}
.barra{{fill:{t['accent']};transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation-duration:{dur}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.65,0,.35,1)}}
.aro{{fill:none;stroke:{t['rule']};stroke-width:2}}
.okbg{{fill:{t['ok']}}}
.tick{{fill:none;stroke:{t['paper']};stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}}
.check{{transform-box:fill-box;transform-origin:center;animation-duration:{dur}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.34,1.56,.64,1)}}
.ftit{{font-size:21px;font-weight:700;fill:{t['ink']}}}
.fsub{{font-size:16px;font-weight:400;fill:{t['muted']}}}
{''.join(kf)}"""
    cuerpo = marco(t, cx=920) + TEXTO + "".join(p)
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


# D ── Solo texto, con la palabra que rota
def d_rotativo(t):
    palabras = ["apps web", "apps móviles", "agentes de IA", "automatizaciones"]
    n, dur = len(palabras), 10.0
    seg = 100 / n
    kf, ps = [], []
    for i, pal in enumerate(palabras):
        a = i * seg
        kf.append(f"@keyframes w{i}{{0%,100%{{opacity:0;transform:translateY(26px)}}"
                  f"{max(a, 0.01):.2f}%{{opacity:0;transform:translateY(26px)}}{a + 3:.2f}%,{a + seg - 3:.2f}%{{opacity:1;transform:translateY(0)}}"
                  f"{a + seg:.2f}%{{opacity:0;transform:translateY(-26px)}}}}")
        ps.append(f'<text x="194" y="300" class="rota" style="animation-name:w{i}">{pal}.</text>')
    # grilla de puntos de fondo con un barrido suave
    puntos = []
    for col in range(32):
        for fil in range(9):
            x, y = 640 + col * 18, 60 + fil * 36
            if x > 1170:
                continue
            puntos.append(f'<circle cx="{x}" cy="{y}" r="2.2" class="pt" style="animation-delay:{col * 0.09 + fil * 0.03:.2f}s"/>')
    est = estilo_base(t) + f"""
.nombre{{font-size:128px;font-weight:800;fill:{t['ink']};letter-spacing:-4px}}
.hago{{font-size:46px;font-weight:500;fill:{t['muted']};letter-spacing:-.8px}}
.rota{{font-size:46px;font-weight:700;fill:{t['accent']};letter-spacing:-.8px;opacity:0;animation-duration:{dur}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.22,1,.36,1)}}
.rol{{font-size:20px;font-weight:600;fill:{t['ink']};letter-spacing:2.5px}}
.pt{{fill:{t['accent']};opacity:.12;animation:barre 5s ease-in-out infinite}}
@keyframes barre{{0%,100%{{opacity:.10}}18%{{opacity:.55}}36%{{opacity:.10}}}}
.vivo{{fill:{t['ok']}}}
.halo{{fill:{t['ok']};transform-box:fill-box;transform-origin:center;animation:halo 2.4s ease-out infinite}}
@keyframes halo{{0%{{transform:scale(1);opacity:.6}}100%{{transform:scale(2.8);opacity:0}}}}
.estado{{font-size:18px;font-weight:500;fill:{t['muted']}}}
{''.join(kf)}
@media (prefers-reduced-motion: reduce){{.rota{{opacity:0}}.rota:first-of-type{{opacity:1}}}}"""
    cuerpo = marco(t, cx=1000, cy=120) + "".join(puntos) + f"""
<text x="74" y="104" class="rol">DEV FULL-STACK + IA</text>
<text x="66" y="222" class="nombre">Mateo Gómez</text>
<text x="74" y="300" class="hago">Hago</text>
{''.join(ps)}
<circle cx="83" cy="362" r="6" class="halo"/><circle cx="83" cy="362" r="6" class="vivo"/>
<text x="100" y="368" class="estado">Ahora: armando AllForOne</text>"""
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


# E ── Grilla de contribuciones que escribe «MG»
M = ["10001", "11011", "10101", "10101", "10001", "10001", "10001"]
G = ["01110", "10001", "10000", "10111", "10001", "10001", "01110"]


def e_grilla(t):
    cols, filas, cel, gap = 17, 7, 22, 6
    paso = cel + gap
    x0 = 1200 - 64 - cols * paso + gap
    y0 = (H - filas * paso + gap) / 2
    letras = {}
    for f in range(7):
        for c in range(5):
            if M[f][c] == "1":
                letras[(f, 3 + c)] = True
            if G[f][c] == "1":
                letras[(f, 9 + c)] = True
    niveles = [t['paper2'], t['rule']]
    p = []
    for f in range(filas):
        for c in range(cols):
            x, y = x0 + c * paso, y0 + f * paso
            d = c * 0.11 + f * 0.04
            if (f, c) in letras:
                p.append(f'<rect x="{x}" y="{y}" width="{cel}" height="{cel}" rx="5" class="on" style="animation-delay:{d:.2f}s"/>')
            else:
                lvl = niveles[(c * 7 + f * 3) % 5 == 0]
                p.append(f'<rect x="{x}" y="{y}" width="{cel}" height="{cel}" rx="5" fill="{lvl}" class="off" style="animation-delay:{d:.2f}s"/>')
    est = estilo_base(t) + css_texto(t) + f"""
.on{{fill:{t['accent']};animation:ola 4.5s ease-in-out infinite}}
@keyframes ola{{0%,100%{{opacity:1}}12%{{opacity:.55}}24%{{opacity:1}}}}
.off{{animation:ola2 4.5s ease-in-out infinite}}
@keyframes ola2{{0%,100%{{opacity:1}}12%{{fill:{t['cyan']};opacity:.5}}24%{{opacity:1}}}}"""
    cuerpo = marco(t, cx=x0 + cols * paso / 2) + TEXTO + "".join(p)
    return svg(W, H, cuerpo, est, "Mateo Gómez, dev full-stack + IA")


VARIANTES = {
    "a": ("Constelación con monograma", "Se queda el esquema que te gustó, con tus iniciales en vez de la foto y una segunda órbita.", a_constelacion),
    "b": ("Monograma que se dibuja", "Tus iniciales gigantes que se trazan y se rellenan en loop; las áreas abajo, en una línea.", b_monograma),
    "c": ("Lo que hago, en verde", "Un panel con las cuatro áreas y su stack: cada fila se completa con un check, una tras otra.", c_checklist),
    "d": ("Texto protagonista", "Sin ilustración: tu nombre enorme y «Hago …» que va rotando entre lo que hacés.", d_rotativo),
    "e": ("Grilla que escribe MG", "Una grilla tipo contribuciones de GitHub con tus iniciales; una ola la recorre. Combina con la viborita.", e_grilla),
}

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for k, (_, _, fn) in VARIANTES.items():
        for tema, t in TEMAS.items():
            (out / f"hero-{k}-{tema}.svg").write_text(fn(t), encoding="utf-8")
    print("ok", len(VARIANTES))
