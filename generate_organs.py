"""
Organ Segmentation - Liver and Tumor Models
Simulates 3D Slicer segmentation output for ParaView visualization.
Author: Ariana Morillo
"""
import math

def write_vtk(filename, data, dims, origin, spacing, title, scalars):
    nx, ny, nz = dims
    with open(filename, "w") as f:
        f.write(f"# vtk DataFile Version 2.0\n{title}\nASCII\nDATASET STRUCTURED_POINTS\n")
        f.write(f"DIMENSIONS {nx} {ny} {nz}\n")
        f.write(f"ORIGIN {origin[0]} {origin[1]} {origin[2]}\n")
        f.write(f"SPACING {spacing} {spacing} {spacing}\n")
        f.write(f"POINT_DATA {nx*ny*nz}\n")
        for name, vals in scalars.items():
            f.write(f"SCALARS {name} float\nLOOKUP_TABLE default\n")
            for v in vals:
                f.write(f"{v:.4f}\n")
    print(f"Generated: {filename}")

# Grid parameters (mm units, typical MRI resolution)
nx, ny, nz = 40, 40, 30
spacing = 2.0  # 2mm voxel size
origin = (-40, -40, -30)

# Liver center and tumor location
liver_center = (0, 0, 0)
liver_radii = (35, 25, 20)  # Ellipsoid (mm)
tumor_center = (15, 10, 5)
tumor_radius = 12  # Spherical tumor (mm)

liver_mask = []
tumor_mask = []
tissue_type = []  # 0=background, 1=liver, 2=tumor

for k in range(nz):
    z = origin[2] + k * spacing
    for j in range(ny):
        y = origin[1] + j * spacing
        for i in range(nx):
            x = origin[0] + i * spacing
            
            # Liver (ellipsoid)
            liver_dist = ((x - liver_center[0])/liver_radii[0])**2 + \
                        ((y - liver_center[1])/liver_radii[1])**2 + \
                        ((z - liver_center[2])/liver_radii[2])**2
            in_liver = 1.0 if liver_dist < 1.0 else 0.0
            
            # Tumor (sphere inside liver)
            tumor_dist = math.sqrt((x - tumor_center[0])**2 + 
                                   (y - tumor_center[1])**2 + 
                                   (z - tumor_center[2])**2)
            in_tumor = 1.0 if tumor_dist < tumor_radius else 0.0
            
            liver_mask.append(in_liver)
            tumor_mask.append(in_tumor)
            
            # Tissue classification
            if in_tumor > 0:
                tissue_type.append(2.0)  # Tumor
            elif in_liver > 0:
                tissue_type.append(1.0)  # Healthy liver
            else:
                tissue_type.append(0.0)  # Background

# Write liver segmentation
write_vtk("liver_segmentation.vtk", None, (nx, ny, nz), origin, spacing,
          "Liver Segmentation from MRI",
          {"liver_mask": liver_mask, "tissue_type": tissue_type})

# Write tumor segmentation  
write_vtk("tumor_segmentation.vtk", None, (nx, ny, nz), origin, spacing,
          "Tumor Segmentation from MRI",
          {"tumor_mask": tumor_mask, "tissue_type": tissue_type})

# Combined organ model
write_vtk("organ_model.vtk", None, (nx, ny, nz), origin, spacing,
          "Combined Liver-Tumor Model",
          {"liver_mask": liver_mask, "tumor_mask": tumor_mask, "tissue_type": tissue_type})

print("\nSegmentation complete!")
print("Open in ParaView: Contour on liver_mask=0.5 or tumor_mask=0.5")
