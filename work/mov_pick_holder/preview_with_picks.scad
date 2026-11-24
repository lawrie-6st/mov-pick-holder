// Context render only. The colored picks are not included in the manufacturing STEP.
$fn = 96;

color([0.12, 0.13, 0.15])
    import("../../outputs/mov_pick_holder.stl", convexity=10);

module pick(thickness=0.85) {
    // 30 mm-class guitar-pick silhouette; tip is at the local origin.
    rotate([0, 90, 0])
        linear_extrude(height=thickness, center=true)
            hull() {
                translate([0, 0]) circle(r=1.8);
                translate([-23, -10]) circle(r=5.2);
                translate([-23, 10]) circle(r=5.2);
            }
}

pick_colors = [
    [0.91, 0.25, 0.22],
    [0.95, 0.66, 0.15],
    [0.20, 0.65, 0.48],
    [0.20, 0.48, 0.82],
    [0.48, 0.33, 0.73],
    [0.88, 0.37, 0.60],
    [0.78, 0.82, 0.88]
];

for (i = [0:6]) {
    color(pick_colors[i])
        translate([15 + i * 10, 21, 9.6])
            pick(0.85 + (i % 3) * 0.15);
}
