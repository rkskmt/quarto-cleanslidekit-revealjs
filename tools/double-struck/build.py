"""Build the double-struck font that double-struck.js registers with MathJax.

MathJax v2's TeX fonts hold double-struck capitals only, so \\mathbb{w}
renders an upright w. This tool takes the double-struck letters of a
DejaVu font, maps them onto A-Z / a-z (MathJax looks up the double-struck
variant by those code points) and onto their own Unicode code points (for
text that writes the letter itself, such as a D2 diagram), scales the
small letters to the TeX x-height and the capitals to the TeX cap height,
and writes:

  _extensions/cleanslidekit/double-struck.woff2         the font
  _extensions/cleanslidekit/double-struck.LICENSE.txt   its license
  _extensions/cleanslidekit/double-struck.js            the metrics table,
                                                        between the BEGIN /
                                                        END generated lines

Usage (needs fontTools and brotli: pip install fonttools brotli):

  python tools/double-struck/build.py /path/to/DejaVuSerif.ttf

The shipped font was built from DejaVu Serif 2.37.
"""
import argparse
import re
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import cmap_format_4, cmap_format_12

EXT = Path(__file__).resolve().parents[2] / "_extensions" / "cleanslidekit"

# The family name must not contain "Bitstream" or "Vera": the Bitstream
# Vera license, which covers DejaVu, requires renaming a modified font.
FAMILY = "CSK DoubleStruck"

# Heights in thousandths of an em, from MathJax v2's TeX font tables:
# the small x of MathJax_Math-Italic and the capitals of MathJax_AMS.
TEX_XHEIGHT = 442
TEX_CAPHEIGHT = 683

# Line metrics of MathJax_Main. CommonHTML places a glyph from the font's
# ascent and descent; double-struck.js gives the matching centerline.
ASCENT, DESCENT = 900, 272

# Unicode holds five double-struck capitals in the Letterlike Symbols
# block; their slots in the Mathematical Alphanumeric block are empty.
CAPITALS = {chr(0x41 + i): 0x1D538 + i for i in range(26)}
CAPITALS.update({"C": 0x2102, "H": 0x210D, "N": 0x2115, "P": 0x2119,
                 "Q": 0x211A, "R": 0x211D, "Z": 0x2124})
SMALL = {chr(0x61 + i): 0x1D552 + i for i in range(26)}


def height(font, code_point):
    glyph_set = font.getGlyphSet()
    pen = BoundsPen(glyph_set)
    glyph_set[font.getBestCmap()[code_point]].draw(pen)
    return pen.bounds[3]


def build(source):
    # Keep the source's timestamps, so that rebuilding from the same source
    # writes the same bytes.
    font = TTFont(source, recalcTimestamp=False)
    upm = font["head"].unitsPerEm
    missing = [chr(cp) for cp in [*CAPITALS.values(), *SMALL.values()]
               if cp not in font.getBestCmap()]
    if missing:
        raise SystemExit(f"{source} lacks double-struck letters: {''.join(missing)}")
    origin = f"{font['name'].getDebugName(4)} {font['name'].getDebugName(5)}"
    scale = {"small": TEX_XHEIGHT * upm / 1000 / height(font, SMALL["x"]),
             "capital": TEX_CAPHEIGHT * upm / 1000 / height(font, CAPITALS["H"])}

    options = Options()
    options.hinting = False
    options.layout_features = []
    options.name_IDs = ["*"]
    options.notdef_outline = True
    subsetter = Subsetter(options)
    subsetter.populate(unicodes=[*CAPITALS.values(), *SMALL.values()])
    subsetter.subset(font)

    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    glyf, hmtx = font["glyf"], font["hmtx"]
    letters, metrics = {}, {}
    for case, table in (("capital", CAPITALS), ("small", SMALL)):
        s = scale[case]
        for letter, code_point in table.items():
            name = cmap[code_point]
            recording = DecomposingRecordingPen(glyph_set)
            glyph_set[name].draw(recording)
            pen = TTGlyphPen(None)
            recording.replay(TransformPen(pen, (s, 0, 0, s, 0, 0)))
            glyph = pen.glyph()
            glyph.recalcBounds(glyf)
            glyf[name] = glyph
            advance = round(hmtx[name][0] * s)
            hmtx[name] = (advance, glyph.xMin)
            letters[ord(letter)] = name
            # MathJax's table: height, depth, width, left and right
            # bearing, in thousandths of an em.
            k = 1000 / upm
            metrics[ord(letter)] = [round(glyph.yMax * k), round(-glyph.yMin * k),
                                    round(advance * k), round(glyph.xMin * k),
                                    round(glyph.xMax * k)]

    # Map each glyph twice: at its ASCII letter for MathJax, and at its own
    # Unicode code point (U+1D552 for the small w) for text that writes
    # the letter itself, such as a D2 diagram's SVG. Code points past
    # U+FFFF need a format 12 subtable; format 4 keeps the BMP ones.
    unicode = dict(letters)
    for case_table in (CAPITALS, SMALL):
        for letter, code_point in case_table.items():
            unicode[code_point] = letters[ord(letter)]
    bmp = cmap_format_4(4)
    bmp.platformID, bmp.platEncID, bmp.language = 3, 1, 0
    bmp.cmap = {cp: g for cp, g in unicode.items() if cp <= 0xFFFF}
    full = cmap_format_12(12)
    full.platformID, full.platEncID, full.language = 3, 10, 0
    full.cmap = unicode
    font["cmap"].tables = [bmp, full]

    asc, desc = round(ASCENT * upm / 1000), round(DESCENT * upm / 1000)
    hhea, os2 = font["hhea"], font["OS/2"]
    hhea.ascent, hhea.descent, hhea.lineGap = asc, -desc, 0
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = asc, -desc, 0
    os2.usWinAscent, os2.usWinDescent = asc, desc

    names = font["name"]
    renamed = {1: FAMILY, 2: "Regular", 3: f"{FAMILY} Regular", 4: FAMILY,
               6: FAMILY.replace(" ", "") + "-Regular", 16: FAMILY, 17: "Regular"}
    for record in list(names.names):
        if record.nameID in renamed:
            names.setName(renamed[record.nameID], record.nameID, record.platformID,
                          record.platEncID, record.langID)
    license_text = f"{names.getDebugName(13)}\n\n{names.getDebugName(14)}\n"

    font.flavor = "woff2"
    font.save(EXT / "double-struck.woff2")
    (EXT / "double-struck.LICENSE.txt").write_text(
        f"double-struck.woff2 is a modified subset of {origin}.\n\n{license_text}",
        encoding="utf-8")
    write_metrics(metrics, origin)
    print(f"built from {origin}: small x{scale['small']:.3f}, capitals x{scale['capital']:.3f}")


def write_metrics(metrics, origin):
    path = EXT / "double-struck.js"
    lines = [f"  // BEGIN generated by tools/double-struck/build.py from {origin}",
             "  var METRICS = {"]
    for i, (code, row) in enumerate(sorted(metrics.items())):
        comma = "," if i < len(metrics) - 1 else ""
        lines.append(f"    0x{code:02X}: [{', '.join(map(str, row))}]{comma}  // {chr(code)}")
    lines += ["  };", "  // END generated"]
    source = path.read_text(encoding="utf-8")
    pattern = re.compile(r"^  // BEGIN generated.*?^  // END generated$", re.M | re.S)
    if len(pattern.findall(source)) != 1:
        raise SystemExit(f"{path}: expected one BEGIN/END generated block")
    path.write_text(pattern.sub(lambda _: "\n".join(lines), source), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", help="DejaVu Serif .ttf (DejaVuSerif.ttf)")
    build(parser.parse_args().source)
