# Cómo se regeneran los SVG

```bash
pip install fonttools brotli   # solo si cambiás la fuente
python scripts/build.py
```

- Colores y textos: `scripts/build.py` (temas `dark` y `light`).
- Foto del hero: `scripts/foto-hero.jpg` (300×300).
- Fuente: Bricolage Grotesque (SIL Open Font License), recortada a latín en `scripts/brico-sub.woff2`.
- Principios de diseño tomados de [impeccable](https://github.com/pbakaus/impeccable) y [motion-design-skill](https://github.com/LottieFiles/motion-design-skill), ambos en [AllForOne](https://github.com/Hutchy147/AllForOne).
