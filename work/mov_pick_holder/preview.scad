// Rendering wrapper only; manufacturing geometry is in the STEP file.
$fn = 96;
color([0.22, 0.24, 0.27])
    import("../../outputs/mov_pick_holder.stl", convexity=10);
