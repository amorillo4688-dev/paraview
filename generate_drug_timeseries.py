"""
Drug Concentration Time Series
Simulates drug distribution over time for PK analysis.
Models: IV bolus injection with compartmental distribution.
Author: Ariana Morillo
"""
import math

# Grid parameters (same as organ segmentation)
nx, ny, nz = 40, 40, 30
spacing = 2.0
origin = (-40, -40, -30)

# Organ geometry (must match segmentation)
liver_center = (0, 0, 0)
liver_radii = (35, 25, 20)
tumor_center = (15, 10, 5)
tumor_radius = 12

# PK parameters (typical values)
dose = 100  # mg
k_absorption = 0.5  # /hr (rate into tissue)
k_elimination = 0.1  # /hr (clearance rate)
k_tumor_uptake = 0.3  # /hr (enhanced tumor uptake - EPR effect)

# Time points (hours post-injection)
time_points = [0.5, 1.0, 2.0, 4.0, 8.0, 12.0]

def plasma_concentration(t, dose, k_el):
    """Two-compartment model plasma concentration."""
    return dose * math.exp(-k_el * t)

def tissue_concentration(t, C_plasma, k_abs, k_el):
    """Tissue concentration with uptake and elimination."""
    if t < 0.1:
        return 0
    return C_plasma * k_abs * (1 - math.exp(-k_abs * t)) * math.exp(-k_el * t / 2)

def is_in_liver(x, y, z):
    dist = ((x - liver_center[0])/liver_radii[0])**2 + \
           ((y - liver_center[1])/liver_radii[1])**2 + \
           ((z - liver_center[2])/liver_radii[2])**2
    return dist < 1.0

def is_in_tumor(x, y, z):
    dist = math.sqrt((x - tumor_center[0])**2 + 
                     (y - tumor_center[1])**2 + 
                     (z - tumor_center[2])**2)
    return dist < tumor_radius

def distance_from_vessel(x, y, z):
    """Simulate distance from nearest blood vessel (simplified)."""
    # Main hepatic vessel along y-axis
    vessel_dist = math.sqrt(x**2 + z**2)
    return vessel_dist

for t_idx, t in enumerate(time_points):
    C_plasma = plasma_concentration(t, dose, k_elimination)
    
    drug_conc = []
    normalized_conc = []
    
    for k in range(nz):
        z = origin[2] + k * spacing
        for j in range(ny):
            y = origin[1] + j * spacing
            for i in range(nx):
                x = origin[0] + i * spacing
                
                if is_in_tumor(x, y, z):
                    # Tumor: enhanced uptake (EPR effect) but poor clearance
                    C = tissue_concentration(t, C_plasma, k_tumor_uptake * 1.5, k_elimination * 0.5)
                    # Add heterogeneity (necrotic core has less drug)
                    dist_from_center = math.sqrt((x-tumor_center[0])**2 + 
                                                  (y-tumor_center[1])**2 + 
                                                  (z-tumor_center[2])**2)
                    if dist_from_center < tumor_radius * 0.3:  # Necrotic core
                        C *= 0.3
                    
                elif is_in_liver(x, y, z):
                    # Healthy liver: normal uptake with distance-dependent gradient
                    vessel_d = distance_from_vessel(x, y, z)
                    gradient = math.exp(-vessel_d / 20)  # Perfusion gradient
                    C = tissue_concentration(t, C_plasma, k_absorption, k_elimination) * gradient
                    
                else:
                    # Background (blood/other tissue)
                    C = C_plasma * 0.1 * math.exp(-0.5 * t)
                
                drug_conc.append(C)
                normalized_conc.append(C / dose * 100)  # Percent of dose
    
    # Write time point file
    filename = f"drug_concentration_t{t:.1f}h.vtk"
    with open(filename, "w") as f:
        f.write(f"# vtk DataFile Version 2.0\nDrug Concentration at t={t}h\nASCII\n")
        f.write(f"DATASET STRUCTURED_POINTS\nDIMENSIONS {nx} {ny} {nz}\n")
        f.write(f"ORIGIN {origin[0]} {origin[1]} {origin[2]}\n")
        f.write(f"SPACING {spacing} {spacing} {spacing}\n")
        f.write(f"POINT_DATA {nx*ny*nz}\n")
        
        f.write("SCALARS concentration float\nLOOKUP_TABLE default\n")
        for v in drug_conc:
            f.write(f"{v:.4f}\n")
        
        f.write("SCALARS normalized_conc float\nLOOKUP_TABLE default\n")
        for v in normalized_conc:
            f.write(f"{v:.4f}\n")
    
    print(f"Generated: {filename} (t={t}h, C_plasma={C_plasma:.2f})")

print("\nTime series complete!")
print("Load all files in ParaView, use 'Plot Over Time' for AUC analysis")
