"""Verify the small DXF subset emitted by this bench. No general CAD parsing."""
from plate import Plate


def inspect_dxf(text, plate=Plate()):
    lines = text.splitlines()
    if len(lines) % 2:
        raise ValueError("incomplete group")
    pairs = list(zip(lines[::2], lines[1::2]))
    header = [("0","SECTION"), ("2","HEADER"), ("9","$INSUNITS"),
              ("70","4"), ("0","ENDSEC"), ("0","SECTION"), ("2","ENTITIES")]
    if pairs[:7] != header or pairs[-2:] != [("0","ENDSEC"),("0","EOF")]:
        raise ValueError("expected millimetres and a complete drawing")
    entities = []
    for code, value in pairs[7:-2]:
        if code == "0":
            entities.append({})
        if not entities or code in entities[-1]:
            raise ValueError("missing entity or duplicate group")
        entities[-1][code] = value
    edges, holes = [], []
    for e in entities:
        if e.get("0") == "LINE" and e.get("8") == "OUTLINE" and set(e) == {"0","8","10","20","11","21"}:
            edges.append(tuple(float(e[k]) for k in ("10","20","11","21")))
        elif e.get("0") == "CIRCLE" and set(e) == {"0","8","10","20","40"}:
            holes.append((e["8"],float(e["10"]),float(e["20"]),float(e["40"])))
        else:
            raise ValueError("unsupported drawing entity")
    w, h = plate.width, plate.height
    if edges != [(0,0,w,0),(w,0,w,h),(w,h,0,h),(0,h,0,0)]:
        raise ValueError("outline mismatch")
    if sorted(holes) != sorted(plate.holes):
        raise ValueError("hole mismatch")
    return len(edges), len(holes)
