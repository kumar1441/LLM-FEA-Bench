import cadquery as cq

# Key dimensions
length = 100
width = 100
thickness = 10

# Create L-bracket
result = (
    cq.Workplane("XY")
    .box(length, thickness, width, centered=False)
    .union(
        cq.Workplane("XY")
        .box(thickness, width, width - thickness, centered=False)
        .translate((0, thickness, 0))
    )
)

# Export to STEP
result.val().exportStep("Lbracket.STEP")
