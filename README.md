# Pharmacokinetics & Targeted Drug Delivery Portfolio
**Author: Ariana Morillo**

Visualization of drug distribution in biological systems using 3D Slicer segmentation and ParaView analysis.

---

## Quick Start

1. Download and extract the ZIP
2. Open `.vtk` files in ParaView (free at paraview.org)
3. Use Contour filter to visualize organs and drug concentration

---

## Contents (12 files)

### organ-segmentation/ (3 VTK files)
Simulated MRI segmentation of liver and tumor:
- `liver_segmentation.vtk` - Healthy liver tissue
- `tumor_segmentation.vtk` - Tumor region
- `organ_model.vtk` - Combined model with tissue types

**How to view:**
1. Open file → Apply
2. Contour filter → liver_mask or tumor_mask → isovalue 0.5
3. Color by tissue_type (0=background, 1=liver, 2=tumor)

### drug-concentration/ (6 VTK files)
Time-varying drug concentration after IV injection:
- `drug_concentration_t0.5h.vtk` - 30 min post-injection
- `drug_concentration_t1.0h.vtk` - 1 hour
- `drug_concentration_t2.0h.vtk` - 2 hours
- `drug_concentration_t4.0h.vtk` - 4 hours
- `drug_concentration_t8.0h.vtk` - 8 hours
- `drug_concentration_t12.0h.vtk` - 12 hours

**How to view:**
1. Open all time files
2. Contour on organ geometry (from organ_model.vtk)
3. Color by "concentration"
4. Use animation controls to see drug distribution over time

**For AUC Analysis:**
1. File → Open → select all time-point files
2. Filters → Plot Over Time
3. Select region of interest (liver or tumor)
4. Integrate concentration curve for AUC

### vascular-network/ (1 VTK file)
Hepatic blood vessel network:
- `vascular_network.vtk` - Portal vein, hepatic artery, tumor vessels

**How to view:**
1. Contour → vessel_mask → isovalue 0.5
2. Color by blood_flow

### pk-analysis/ (2 data files)
Pharmacokinetic analysis results:
- `pk_concentration_data.csv` - Concentration vs time data
- `pk_summary.txt` - AUC calculations and ratios

---

## Visualization Workflow

### Step 1: Load Organ Model
```
File → Open → organ_model.vtk → Apply
Filters → Contour → tissue_type → values 1, 2
```

### Step 2: Overlay Drug Concentration
```
File → Open → drug_concentration_t4.0h.vtk → Apply
Color by "concentration"
Use "Jet" or "Cool to Warm" colormap
```

### Step 3: Add Vascular Network
```
File → Open → vascular_network.vtk → Apply
Contour → vessel_mask → 0.5
Set opacity to 0.5 for transparency
```

### Step 4: Calculate AUC (Plot Over Time)
```
Select drug concentration data
Filters → Temporal → Plot Over Time
Choose "concentration" variable
Export data or calculate AUC manually
```

---

## Key Concepts Demonstrated

| Concept | Visualization |
|---------|---------------|
| Organ Segmentation | Liver/tumor from MRI |
| Drug Distribution | Spatial concentration maps |
| EPR Effect | Enhanced tumor uptake |
| Vascular Delivery | Blood vessel network |
| PK Analysis | AUC calculation |

---

## PK Results Summary

| Region | AUC (0-24h) |
|--------|-------------|
| Plasma | 914 mg·hr/L |
| Healthy Liver | 296 mg·hr/L |
| Tumor | 191 mg·hr/L |

Tumor/Liver Ratio: 0.65

---

## Requirements
- ParaView 5.x (paraview.org)
- Python 3.x (to regenerate data)

## License
MIT License - Ariana Morillo 2026
