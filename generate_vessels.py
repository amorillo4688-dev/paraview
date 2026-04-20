"""
Vascular Network - Hepatic Blood Vessels
Simulates segmented blood vessel network for drug delivery visualization.
Author: Ariana Morillo
"""
import math

# Grid parameters
nx, ny, nz = 40, 40, 30
spacing = 2.0
origin = (-40, -40, -30)

def vessel_distance(x, y, z):
    """Distance field from vessel centerlines."""
    # Main portal vein (along y-axis)
    d_portal = math.sqrt(x**2 + z**2)
    
    # Hepatic artery (offset, along y)
    d_artery = math.sqrt((x-8)**2 + (z-5)**2)
    
    # Hepatic vein branches
    d_vein1 = math.sqrt((x+10)**2 + (z-8)**2)
    d_vein2 = math.sqrt((x-12)**2 + (z+6)**2)
    
    # Tumor feeding vessel
    tumor_vessel_y = 10
    if -20 < y < 20:
        d_tumor_vessel = math.sqrt((x-15)**2 + (z-5)**2)
    else:
        d_tumor_vessel = 100
    
    return min(d_portal, d_artery, d_vein1, d_vein2, d_tumor_vessel)

vessel_mask = []
vessel_distance_field = []
blood_flow = []

for k in range(nz):
    z = origin[2] + k * spacing
    for j in range(ny):
        y = origin[1] + j * spacing
        for i in range(nx):
            x = origin[0] + i * spacing
            
            d = vessel_distance(x, y, z)
            
            # Vessel mask (radius ~4mm for main vessels, 2mm for branches)
            if d < 4:
                v_mask = 1.0
                # Blood flow velocity (higher in center)
                flow = 1.0 - (d / 4)**2
            elif d < 6:
                v_mask = 0.5  # Smaller branches
                flow = 0.3
            else:
                v_mask = 0.0
                flow = 0.0
            
            vessel_mask.append(v_mask)
            vessel_distance_field.append(d)
            blood_flow.append(flow)

# Write vascular network
with open("vascular_network.vtk", "w") as f:
    f.write("# vtk DataFile Version 2.0\nHepatic Vascular Network\nASCII\n")
    f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
    f.write(f"ORIGIN {origin[0]} {origin[1]} {origin[2]}\n")
    f.write(f"SPACING {spacing} {spacing} {spacing}\n")
    f.write(f"POINT_DATA {nx*ny*nz}\n")
    
    f.write("SCALARS vessel_mask float\nLOOKUP_TABLE default\n")
    for v in vessel_mask:
        f.write(f"{v:.4f}\n")
    
    f.write("SCALARS distance_to_vessel float\nLOOKUP_TABLE default\n")
    for v in vessel_distance_field:
        f.write(f"{v:.4f}\n")
    
    f.write("SCALARS blood_flow float\nLOOKUP_TABLE default\n")
    for v in blood_flow:
        f.write(f"{v:.4f}\n")

print("Generated: vascular_network.vtk")
print("Visualize: Contour on vessel_mask=0.5, color by blood_flow")
