"""Render preview PNGs from the generated FreeCAD model."""

from pathlib import Path

import FreeCAD as App
import FreeCADGui as Gui


HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "outputs"

Gui.showMainWindow()
doc = App.openDocument(str(OUT / "mov_pick_holder.FCStd"))
body = doc.getObject("PickHolder")
body.ViewObject.DisplayMode = "Flat Lines"
body.ViewObject.ShapeColor = (0.20, 0.22, 0.25)
body.ViewObject.LineColor = (0.05, 0.05, 0.05)
body.ViewObject.PointColor = (0.05, 0.05, 0.05)
body.ViewObject.LineWidth = 1.0

view = Gui.activeDocument().activeView()
view.setAnimationEnabled(False)
view.viewAxonometric()
view.fitAll(0.78)
view.saveImage(str(OUT / "mov_pick_holder_preview.png"), 1600, 1000, "White")

view.viewTop()
view.fitAll(0.84)
view.saveImage(str(OUT / "mov_pick_holder_top.png"), 1600, 800, "White")

print("Saved preview PNGs")
