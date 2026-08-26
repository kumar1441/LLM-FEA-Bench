import cadquery as cq

# Key parameters (mm)
plate_size = 100.0      # Length and width of each plate
plate_thickness = 10.0  # Plate thickness

# Horizontal plate (XY plane)
plate_xy = (
    cq.Workplane("XY")
    .box(plate_size, plate_size, plate_thickness, centered=(False, False, False))
)

# Vertical plate (perpendicular, along XZ, thickness in Y)
plate_xz = (
    cq.Workplane("XY")
    .box(plate_size, plate_thickness, plate_size, centered=(False, False, False))
)

# Union to form a single watertight solid
l_bracket = plate_xy.union(plate_xz).clean()

# Export to STEP
cq.exporters.export(l_bracket, "Lbracket.STEP")
