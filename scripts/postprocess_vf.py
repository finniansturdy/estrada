#!/usr/bin/env python3
"""Make the exported variable TTF meet the Google Fonts spec.

Usage: python3 scripts/postprocess_vf.py <input.ttf> <output.ttf>

Fixes applied (none of them change the drawing):
  * flatten nested components (gvar deltas merged)
  * HVAR, identity avar, gasp, smart-dropout prep
  * name table: PostScript/full names, no typographic names, designer/URLs, no Mac records
  * STAT: an axis value for every fvar instance weight, plus wdth 75/87.5/112.5/125
  * fvar instances: PostScript names (Estrada-Light etc.)
  * fvar instances: Light..Bold at CRSB 0, wdth 100, in weight order
  * meta table script tags
Re-run after every export from Glyphs.
"""
import sys
from collections import OrderedDict
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._f_v_a_r import NamedInstance
from fontTools.varLib.hvar import add_HVAR
from gftools.fix import fix_unhinted_font

FAMILY = "Estrada"
COPYRIGHT = "Copyright 2026 The Estrada Project Authors (https://github.com/finniansturdy/estrada)"
URL = "https://estradafont.com"
DESIGNER = "Finnian Sturdy"
INSTANCES = [("Light", 300), ("Regular", 400), ("Medium", 500),
             ("SemiBold", 600), ("Bold", 700)]
# STAT wdth values required by Google Fonts for the 75-125 range
WIDTHS = [("Condensed", 75.0), ("SemiCondensed", 87.5),
          ("SemiExpanded", 112.5), ("Expanded", 125.0)]


def flatten_components(font):
    glyf, gvar = font["glyf"], font["gvar"]
    done = set()

    def is_comp(n):
        return glyf[n].isComposite()

    def flatten(name):
        if name in done:
            return
        g = glyf[name]
        if not g.isComposite():
            done.add(name)
            return
        for c in g.components:
            flatten(c.glyphName)
        if not any(is_comp(c.glyphName) for c in g.components):
            done.add(name)
            return
        # tuples of this glyph, keyed by region
        def key(axes):
            return tuple(sorted(axes.items()))
        n_old = len(g.components)
        tuples = OrderedDict()
        for tv in gvar.variations.get(name, []):
            coords = list(tv.coordinates)
            tuples[key(tv.axes)] = (dict(tv.axes), [
                (0, 0) if p is None else tuple(p) for p in coords])
        # build the new component list and index map
        new_comps, mapping = [], []   # mapping[i] = list of new indices
        extra = []                    # (child name, child comp idx, new idx, parent comp idx)
        for i, c in enumerate(g.components):
            child = glyf[c.glyphName]
            if child.isComposite():
                idxs = []
                for j, d in enumerate(child.components):
                    assert not (hasattr(c, "transform") or hasattr(d, "transform")), "transform"
                    assert not (hasattr(c, "firstPt") or hasattr(d, "firstPt")), "point matching"
                    d2 = type(d)()
                    d2.__dict__.update(d.__dict__)
                    d2.x, d2.y = c.x + d.x, c.y + d.y
                    d2.flags = d.flags & ~0x0200
                    if c.flags & 0x0200 and j == 0:
                        d2.flags |= 0x0200
                    idxs.append(len(new_comps))
                    extra.append((c.glyphName, j, len(new_comps)))
                    new_comps.append(d2)
                mapping.append(idxs)
            else:
                mapping.append([len(new_comps)])
                new_comps.append(c)
        n_new = len(new_comps)
        new_tuples = OrderedDict()
        def add(k, axes, idx, dx, dy):
            if k not in new_tuples:
                new_tuples[k] = (axes, [[0, 0] for _ in range(n_new + 4)])
            new_tuples[k][1][idx][0] += dx
            new_tuples[k][1][idx][1] += dy
        # parent's own deltas, copied to every expansion
        for k, (axes, coords) in tuples.items():
            for i in range(n_old):
                for ni in mapping[i]:
                    add(k, axes, ni, *coords[i])
            for p in range(4):
                add(k, axes, n_new + p, *coords[n_old + p])
        # child's deltas
        for cname, j, ni in extra:
            for tv in gvar.variations.get(cname, []):
                k = key(tv.axes)
                p = tv.coordinates[j]
                if p is not None:
                    add(k, dict(tv.axes), ni, *p)
        # write back
        from fontTools.ttLib.tables.TupleVariation import TupleVariation
        out = []
        for k, (axes, coords) in new_tuples.items():
            if any(x or y for x, y in coords):
                out.append(TupleVariation(axes, [tuple(p) for p in coords]))
        g.components = new_comps
        g.numberOfContours = -1
        if out:
            gvar.variations[name] = out
        else:
            gvar.variations.pop(name, None)
        done.add(name)

    for n in font.getGlyphOrder():
        flatten(n)


def fix_names(font):
    name = font["name"]
    for nid in (16, 17, 21, 22, 25):
        name.removeNames(nameID=nid)
    def setn(nid, s):
        name.removeNames(nameID=nid)
        name.setName(s, nid, 3, 1, 0x409)
    setn(0, COPYRIGHT)
    setn(4, f"{FAMILY} Regular")
    setn(6, f"{FAMILY}-Regular")
    setn(9, DESIGNER)
    setn(11, URL)
    setn(12, URL)
    setn(13, "This Font Software is licensed under the SIL Open Font License, "
             "Version 1.1. This license is available with a FAQ at: https://openfontlicense.org")
    setn(14, "https://openfontlicense.org")
    # unique id, e.g. 1.000;STUR;Estrada-Regular
    ver = name.getDebugName(5) or "Version 1.000"
    setn(3, f"{ver.replace('Version ', '').split(';')[0]};STUR;{FAMILY}-Regular")


def ps_name_id(name, ps):
    for rec in name.names:
        if rec.nameID > 255 and rec.platformID == 3 and rec.toUnicode() == ps:
            return rec.nameID
    return name.addName(ps, platforms=((3, 1, 0x409),))


def fix_instances(font):
    fvar, name = font["fvar"], font["name"]
    axes = {a.axisTag: a for a in fvar.axes}
    fvar.instances = []
    for style, w in INSTANCES:
        nid = None
        for rec in name.names:
            if rec.nameID > 255 and rec.toUnicode() == style:
                nid = rec.nameID
                break
        if nid is None:
            nid = name.addName(style, platforms=((3, 1, 0x409),))
        inst = NamedInstance()
        inst.subfamilyNameID = nid
        inst.coordinates = {"wght": float(w), "CRSB": axes["CRSB"].defaultValue,
                            "wdth": axes["wdth"].defaultValue}
        inst.postscriptNameID = ps_name_id(name, f"{FAMILY}-{style}")
        fvar.instances.append(inst)


def fix_stat(font):
    """Every fvar instance weight needs a STAT axis value; wdth needs the GF compulsory values."""
    from fontTools.ttLib.tables import otTables as ot
    stat, name = font["STAT"].table, font["name"]
    axis_index = {a.AxisTag: i for i, a in enumerate(stat.DesignAxisRecord.Axis)}
    values = stat.AxisValueArray.AxisValue
    have = {(v.AxisIndex, v.Value) for v in values
            if v.Format in (1, 3) and hasattr(v, "Value")}
    for style, w in INSTANCES:
        if (axis_index["wght"], float(w)) in have:
            continue
        v = ot.AxisValue()
        v.Format = 1
        v.AxisIndex = axis_index["wght"]
        v.Flags = 0
        v.Value = float(w)
        v.ValueNameID = name.addName(style, platforms=((3, 1, 0x409),))
        values.append(v)
    values.sort(key=lambda v: (v.AxisIndex, getattr(v, "Value", 0)))
    for label, wd in WIDTHS:
        if (axis_index["wdth"], wd) in have:
            continue
        v = ot.AxisValue()
        v.Format = 1
        v.AxisIndex = axis_index["wdth"]
        v.Flags = 0
        v.Value = wd
        v.ValueNameID = name.addName(label, platforms=((3, 1, 0x409),))
        values.append(v)
    values.sort(key=lambda v: (v.AxisIndex, getattr(v, "Value", 0)))
    stat.AxisValueCount = len(values)


def drop_mac_names(font):
    """Platform 1 (Mac) name records are obsolete; Google Fonts rejects them."""
    name = font["name"]
    name.names = [n for n in name.names if n.platformID != 1]


def main(src, dst):
    font = TTFont(src)
    flatten_components(font)
    fix_names(font)
    fix_instances(font)
    fix_stat(font)
    drop_mac_names(font)
    if "HVAR" not in font:
        add_HVAR(font)
    if "avar" not in font:
        avar = newTable("avar")
        avar.segments = {a.axisTag: {-1.0: -1.0, 0.0: 0.0, 1.0: 1.0}
                         for a in font["fvar"].axes}
        font["avar"] = avar
    fix_unhinted_font(font)           # gasp + smart dropout prep
    m = newTable("meta")
    m.data = {"dlng": "Latn", "slng": "Latn"}
    font["meta"] = m
    font.save(dst)
    print("wrote", dst)


if __name__ == "__main__":
    main(*sys.argv[1:3])
