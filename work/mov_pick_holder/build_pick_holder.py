"""Build the mov aluminum guitar-pick holder for CNC machining.

Run with FreeCAD's command-line Python:
  freecadcmd build_pick_holder.py

All dimensions are millimetres.
"""

from pathlib import Path

import FreeCAD as App
import Part
import importSVG


HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "outputs"

# Main design parameters
WIDTH = 90.0
DEPTH = 32.0
HEIGHT = 14.0
CORNER_RADIUS = 3.0
EDGE_CHAMFER = 0.6

SLOT_COUNT = 7
SLOT_WIDTH = 2.2
SLOT_DEPTH = 5.0
SLOT_STRAIGHT_LENGTH = 14.0
SLOT_Y0 = 14.0
SLOT_CENTERS_X = [15.0, 25.0, 35.0, 45.0, 55.0, 65.0, 75.0]

LOGO_WIDTH = 28.0
LOGO_DEPTH = 0.35
LOGO_CENTER_X = WIDTH / 2.0
LOGO_MIN_Y = 3.0


def rounded_rectangle_prism(width, depth, height, radius):
    """Make a rectangular prism with R corners in plan view."""
    a = Part.makeBox(width - 2.0 * radius, depth, height, App.Vector(radius, 0, 0))
    b = Part.makeBox(width, depth - 2.0 * radius, height, App.Vector(0, radius, 0))
    shape = a.fuse(b)
    for x in (radius, width - radius):
        for y in (radius, depth - radius):
            shape = shape.fuse(Part.makeCylinder(radius, height, App.Vector(x, y, 0)))
    return shape.removeSplitter()


def chamfer_outer_rims(shape, amount):
    """Chamfer the top and bottom perimeter while leaving vertical corner arcs intact."""
    rim_edges = []
    for edge in shape.Edges:
        zs = [vertex.Point.z for vertex in edge.Vertexes]
        if zs and max(zs) - min(zs) < 1e-6 and (abs(zs[0]) < 1e-6 or abs(zs[0] - HEIGHT) < 1e-6):
            rim_edges.append(edge)
    return shape.makeChamfer(amount, rim_edges)


def capsule_slot(center_x, y0, straight_length, width, cut_depth):
    """Flat-ended CNC slot with semicircular ends matching the cutter radius."""
    radius = width / 2.0
    z0 = HEIGHT - cut_depth
    cut_height = cut_depth + 0.5
    middle = Part.makeBox(width, straight_length, cut_height,
                          App.Vector(center_x - radius, y0, z0))
    end_a = Part.makeCylinder(radius, cut_height, App.Vector(center_x, y0, z0))
    end_b = Part.makeCylinder(radius, cut_height,
                              App.Vector(center_x, y0 + straight_length, z0))
    return middle.fuse(end_a).fuse(end_b).removeSplitter()


def imported_logo_faces():
    """Import the official SVG and return planar filled faces for its three glyphs."""
    logo_doc = App.newDocument("mov_logo_import")
    importSVG.insert(str(HERE / "mov_logo.svg"), logo_doc.Name)
    logo_doc.recompute()

    faces = []
    for obj in logo_doc.Objects:
        if not hasattr(obj, "Shape") or obj.Shape.isNull():
            continue
        wire_faces = [Part.Face(wire) for wire in obj.Shape.Wires]
        wire_faces.sort(key=lambda face: face.Area, reverse=True)
        glyph = wire_faces[0]
        # Only the 'o' has a counter; subtract any inner wire(s).
        for inner in wire_faces[1:]:
            glyph = glyph.cut(inner)
        faces.append(glyph)

    App.closeDocument(logo_doc.Name)
    return faces


def transformed_logo_cutters():
    faces = imported_logo_faces()
    combined = Part.makeCompound(faces)
    bbox = combined.BoundBox
    scale = LOGO_WIDTH / bbox.XLength

    matrix = App.Matrix()
    matrix.scale(scale, scale, 1.0)
    scaled = [face.transformGeometry(matrix) for face in faces]
    scaled_bbox = Part.makeCompound(scaled).BoundBox

    dx = LOGO_CENTER_X - (scaled_bbox.XMin + scaled_bbox.XMax) / 2.0
    dy = LOGO_MIN_Y - scaled_bbox.YMin
    cutters = []
    for face in scaled:
        face.translate(App.Vector(dx, dy, HEIGHT - LOGO_DEPTH))
        cutters.append(face.extrude(App.Vector(0, 0, LOGO_DEPTH + 0.5)))
    return cutters


def build():
    doc = App.newDocument("mov_pick_holder")

    body_shape = rounded_rectangle_prism(WIDTH, DEPTH, HEIGHT, CORNER_RADIUS)
    body_shape = chamfer_outer_rims(body_shape, EDGE_CHAMFER)

    for center_x in SLOT_CENTERS_X:
        body_shape = body_shape.cut(capsule_slot(
            center_x, SLOT_Y0, SLOT_STRAIGHT_LENGTH, SLOT_WIDTH, SLOT_DEPTH
        ))

    for logo_cutter in transformed_logo_cutters():
        body_shape = body_shape.cut(logo_cutter)

    body_shape = body_shape.removeSplitter()
    body = doc.addObject("PartDesign::Feature", "PickHolder")
    body.Label = "mov Pick Holder — CNC 6061"
    body.Shape = body_shape
    body.addProperty("App::PropertyString", "Material", "Manufacturing")
    body.Material = "Aluminum 6061"
    body.addProperty("App::PropertyString", "Finish", "Manufacturing")
    body.Finish = "Bead blast + black anodize"
    body.addProperty("App::PropertyString", "Notes", "Manufacturing")
    body.Notes = "Deburr all edges. Do not fill engraved logo. Add 4 adhesive feet after delivery."
    body.addProperty("App::PropertyLength", "SlotWidth", "Design")
    body.SlotWidth = SLOT_WIDTH
    body.addProperty("App::PropertyLength", "SlotDepth", "Design")
    body.SlotDepth = SLOT_DEPTH
    body.addProperty("App::PropertyLength", "LogoDepth", "Design")
    body.LogoDepth = LOGO_DEPTH

    doc.recompute()
    assert body.Shape.isValid(), "Generated B-rep is invalid"
    assert len(body.Shape.Solids) == 1, "Expected one watertight solid"

    OUT.mkdir(parents=True, exist_ok=True)
    doc.saveAs(str(OUT / "mov_pick_holder.FCStd"))
    Part.export([body], str(OUT / "mov_pick_holder.step"))
    body.Shape.exportStl(str(OUT / "mov_pick_holder.stl"), 0.05)

    volume_cm3 = body.Shape.Volume / 1000.0
    mass_g = volume_cm3 * 2.70
    print(f"Valid solid: {body.Shape.isValid()}")
    print(f"Bounds: {body.Shape.BoundBox.XLength:.3f} x "
          f"{body.Shape.BoundBox.YLength:.3f} x {body.Shape.BoundBox.ZLength:.3f} mm")
    print(f"Volume: {volume_cm3:.3f} cm^3")
    print(f"Estimated 6061 mass: {mass_g:.1f} g")
    print(f"Faces/edges/solids: {len(body.Shape.Faces)}/{len(body.Shape.Edges)}/{len(body.Shape.Solids)}")
    print(f"Saved deliverables to: {OUT}")


if __name__ == "__main__":
    build()
