import cadquery as cq

# Key dimensions (named parameters)
LENGTH_X = 100.0   # Overall length along X axis (mm)
LENGTH_Z = 100.0   # Overall height along Z axis (mm)
WIDTH = 50.0       # Bracket width along Y axis (mm)
THICKNESS = 10.0   # Plate thickness (mm)

# Create the L-bracket profile in the XZ plane and extrude along Y
pts = [
    (0.0, 0.0),
    (LENGTH_X, 0.0),
    (LENGTH_X, THICKNESS),
    (THICKNESS, THICKNESS),
    (THICKNESS, LENGTH_Z),
    (0.0, LENGTH_Z),
]

l_bracket = cq.Workplane("XZ").polyline(pts).close().extrude(WIDTH)

# Export the solid to STEP format
cq.exporters.export(l_bracket, "Lbracket.STEP")
