"""
PK Analysis - AUC Calculation
Generates concentration-time data for different tissue regions.
Use with ParaView's Plot Over Time filter for AUC calculation.
Author: Ariana Morillo
"""
import math

# PK parameters
dose = 100  # mg
k_el = 0.1  # /hr

# Time points (0-24 hours)
time_points = [0, 0.25, 0.5, 1, 2, 4, 6, 8, 10, 12, 16, 20, 24]

# Concentration models for each tissue
def plasma_conc(t):
    return dose * math.exp(-k_el * t)

def liver_conc(t):
    k_abs = 0.5
    if t < 0.1:
        return 0
    return plasma_conc(t) * k_abs * (1 - math.exp(-k_abs * t)) * 0.8

def tumor_conc(t):
    k_tumor = 0.3
    if t < 0.1:
        return 0
    # EPR effect: higher uptake, slower clearance
    return plasma_conc(t) * k_tumor * 1.5 * (1 - math.exp(-k_tumor * t)) * math.exp(-0.05 * t)

def calculate_auc(conc_func, times):
    """Trapezoidal rule for AUC."""
    auc = 0
    for i in range(len(times) - 1):
        c1 = conc_func(times[i])
        c2 = conc_func(times[i + 1])
        dt = times[i + 1] - times[i]
        auc += (c1 + c2) / 2 * dt
    return auc

# Calculate AUCs
auc_plasma = calculate_auc(plasma_conc, time_points)
auc_liver = calculate_auc(liver_conc, time_points)
auc_tumor = calculate_auc(tumor_conc, time_points)

# Write CSV for plotting
with open("pk_concentration_data.csv", "w") as f:
    f.write("Time_hr,Plasma_Conc,Liver_Conc,Tumor_Conc\n")
    for t in time_points:
        f.write(f"{t},{plasma_conc(t):.3f},{liver_conc(t):.3f},{tumor_conc(t):.3f}\n")

print("Generated: pk_concentration_data.csv")
print("\n=== PK Analysis Results ===")
print(f"Dose: {dose} mg")
print(f"")
print(f"AUC (0-24h):")
print(f"  Plasma:       {auc_plasma:.1f} mg·hr/L")
print(f"  Healthy Liver: {auc_liver:.1f} mg·hr/L")
print(f"  Tumor:        {auc_tumor:.1f} mg·hr/L")
print(f"")
print(f"Tumor/Liver Ratio: {auc_tumor/auc_liver:.2f}")
print(f"Tumor/Plasma Ratio: {auc_tumor/auc_plasma:.2f}")

# Write summary
with open("pk_summary.txt", "w") as f:
    f.write("PHARMACOKINETIC ANALYSIS SUMMARY\n")
    f.write("================================\n")
    f.write(f"Drug Dose: {dose} mg (IV bolus)\n")
    f.write(f"Elimination Rate: {k_el} /hr\n\n")
    f.write("AUC (0-24h):\n")
    f.write(f"  Plasma:        {auc_plasma:.1f} mg·hr/L\n")
    f.write(f"  Healthy Liver: {auc_liver:.1f} mg·hr/L\n")
    f.write(f"  Tumor:         {auc_tumor:.1f} mg·hr/L\n\n")
    f.write(f"Tumor Targeting Efficiency:\n")
    f.write(f"  Tumor/Liver Ratio: {auc_tumor/auc_liver:.2f}\n")
    f.write(f"  Tumor/Plasma Ratio: {auc_tumor/auc_plasma:.2f}\n")

print("\nGenerated: pk_summary.txt")
