"""PDF d'étiquette -> SVG.
  <nom>.svg        : fidèle, textes et formes en vecteurs, images d'origine intégrées, rogné au format fini (TrimBox).
  <nom>-vecto.svg  : idem, mais chaque image intégrée est vectorisée (vtracer). Seulement si le PDF contient des images.
Usage : python3 etq2svg.py fichier.pdf dossier_sortie nom [cairo|gs-mutool|mutool|inkscape]
"""
import base64, io, re, subprocess, sys, tempfile
from pathlib import Path
import vtracer
from PIL import Image

def boxes(pdf):
    out = subprocess.run(['pdfinfo', '-box', pdf], capture_output=True, text=True).stdout
    get = lambda k: [float(x) for x in re.search(k + r':\s+([\d. ]+)', out).group(1).split()]
    media = get('MediaBox')
    trim = get('TrimBox') if 'TrimBox' in out else media
    return media, trim

def to_svg(pdf, moteur):
    with tempfile.TemporaryDirectory() as d:
        if moteur == 'gs-mutool':   # pour les PDF que Cairo rend trop lourds (effets de transparence)
            subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=pdfwrite',
                            '-sColorConversionStrategy=RGB', '-dProcessColorModel=/DeviceRGB',
                            f'-o{d}/rgb.pdf', pdf], check=True)
            pdf = f'{d}/rgb.pdf'
            moteur = 'mutool'
        if moteur == 'inkscape':
            subprocess.run(['inkscape', pdf, '--export-type=svg', '--export-plain-svg', '--export-text-to-path',
                            f'--export-filename={d}/o.svg'], check=True, capture_output=True)
            return Path(d, 'o.svg').read_text()
        if moteur == 'cairo':
            subprocess.run(['pdftocairo', '-svg', '-f', '1', '-l', '1', pdf, f'{d}/o.svg'], check=True)
            return Path(d, 'o.svg').read_text()
        subprocess.run(['mutool', 'convert', '-O', 'text=path', '-o', f'{d}/o.svg', pdf, '1'],
                       check=True, capture_output=True)
        return next(Path(d).glob('o*.svg')).read_text()

def crop(svg, pdf):
    media, t = boxes(pdf)
    head = re.search(r'<svg\b[^>]*>', svg).group(0)
    k = float(re.search(r'viewBox="[\d.-]+ [\d.-]+ ([\d.]+)', head).group(1)) / (media[2] - media[0])
    mm = lambda p: f'{p * 25.4 / 72:.2f}mm'
    w, h = t[2] - t[0], t[3] - t[1]
    x, y = (t[0] - media[0]) * k, (media[3] - t[3]) * k
    new = re.sub(r'\s(width|height|viewBox)="[^"]*"', '', head)
    new = new[:-1] + f' width="{mm(w)}" height="{mm(h)}" viewBox="{x:.3f} {y:.3f} {w*k:.3f} {h*k:.3f}">'
    return svg.replace(head, new, 1)

def trace(raw):
    with tempfile.TemporaryDirectory() as d:
        im = Image.open(io.BytesIO(raw))
        if im.mode not in ('RGB', 'RGBA'):
            im = im.convert('RGBA' if 'A' in im.getbands() or 'transparency' in im.info else 'RGB')
        im.save(f'{d}/i.png')
        c = vtracer.Config()
        c.color_precision, c.layer_difference, c.filter_speckle = 8, 4, 2
        vtracer.convert_file(f'{d}/i.png', f'{d}/o.svg', c)
        body = re.search(r'<svg[^>]*>(.*)</svg>', Path(d, 'o.svg').read_text(), re.S).group(1)
        return body, im.size

def vectorise(svg):
    n = 0
    def repl(m):
        nonlocal n
        tag = m.group(0)
        data = re.search(r'(?:xlink:)?href="data:image/[a-z]+;base64,([^"]+)"', tag)
        if not data:
            return tag
        body, (pw, ph) = trace(base64.b64decode(data.group(1)))
        attrs = dict(re.findall(r'\s([\w:-]+)="([^"]*)"', tag.replace(data.group(0), '')))
        num = lambda k, d: float(re.match(r'[\d.eE+-]+', attrs.pop(k, str(d))).group(0))
        x, y, w, h = num('x', 0), num('y', 0), num('width', pw), num('height', ph)
        tr = attrs.pop('transform', '')
        for k in ('preserveAspectRatio', 'style'):
            attrs.pop(k, None)
        a = ''.join(f' {k}="{v}"' for k, v in attrs.items())   # id, mask, clip-path...
        n += 1
        return (f'<g{a} transform="{tr} translate({x} {y}) scale({w / pw} {h / ph})">{body}</g>')
    out = re.sub(r'<image\b.*?/>', repl, svg, flags=re.S)
    return out, n

def main(pdf, outdir, nom, moteur='cairo'):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    svg = crop(to_svg(pdf, moteur), pdf)
    (outdir / f'{nom}.svg').write_text(svg)
    vec, n = vectorise(svg)
    if n:
        (outdir / f'{nom}-vecto.svg').write_text(vec)
    print(f'{nom}: {n} image(s) vectorisée(s)')

if __name__ == '__main__':
    main(*sys.argv[1:])
