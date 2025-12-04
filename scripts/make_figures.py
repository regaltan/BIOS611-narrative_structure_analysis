import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import os
import glob

# --- SETUP DIRECTORIES ---
BASE_DIR = "derived_data"
TSNE_DIR = os.path.join(BASE_DIR, "t_sne_coords")
PHATE_DIR = os.path.join(BASE_DIR, "phate_coords")
OUTPUT_DIR = "figures"

# Specific subfolders based on your structure
SHERLOCK_TSNE_DIR = os.path.join(TSNE_DIR, "sherlock_series_combined_tsne_coords")
GLOBAL_TSNE_DIR = os.path.join(TSNE_DIR, "all_5_combined_tsne_coords")

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("--- STARTING FINAL VISUALIZATION PIPELINE ---")

def rotate_coords(coords, angle_degrees):
    """Rotates 2D coordinates by a given angle."""
    angle_rad = np.radians(angle_degrees)
    rotation_matrix = np.array([
        [np.cos(angle_rad), -np.sin(angle_rad)],
        [np.sin(angle_rad), np.cos(angle_rad)]
    ])
    return coords @ rotation_matrix.T

def plot_standard(coords, title, output_filename, mode='tsne'):
    """Standard visualization logic to ensure consistency across all plots."""
    try:
        print(f"Generating {output_filename}...")
        fig, ax = plt.subplots(figsize=(18, 12))
        n_points = len(coords)
        
        # Draw connecting line
        ax.plot(coords[:,0], coords[:,1], lw=0.5, alpha=0.3, color='gray', zorder=1)
        
        # Scatter points
        sc = ax.scatter(coords[:,0], coords[:,1], c=range(n_points), cmap='plasma', s=30, alpha=0.8, zorder=2)
        
        # Markers
        ax.scatter(coords[0,0], coords[0,1], c='cyan', s=400, marker='*', edgecolors='black', lw=3, zorder=3, label='START')
        ax.scatter(coords[-1,0], coords[-1,1], c='white', s=400, marker='X', edgecolors='black', lw=3, zorder=3, label='END')
        
        # Labels
        plt.colorbar(sc, ax=ax, label='Position in Book', pad=0.02)
        ax.set_title(title, fontsize=18, fontweight='bold')
        
        if mode == 'tsne':
            ax.set_xlabel('t-SNE Dimension 1', fontsize=14)
            ax.set_ylabel('t-SNE Dimension 2', fontsize=14)
        else:
            ax.set_xlabel('PHATE Dimension 1', fontsize=14)
            ax.set_ylabel('PHATE Dimension 2', fontsize=14)
            
        ax.legend(loc='upper right', fontsize=12)
        plt.tight_layout()
        
        # Save
        plt.savefig(os.path.join(OUTPUT_DIR, output_filename), dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Saved: {output_filename}")
        
    except Exception as e:
        print(f"❌ Error creating {output_filename}: {e}")

# ==============================================================================
# BLOCK 1: MAHABHARATA
# ==============================================================================
print("\n--- Processing Block 1: Mahabharata ---")

# 1.A t-SNE
path = os.path.join(TSNE_DIR, 'mahabharata_tsne_coords.npy')
if os.path.exists(path):
    plot_standard(np.load(path), 'Mahabharata: Narrative Flow (t-SNE)', '01_mahabharata_tsne.png', mode='tsne')
else:
    print(f"⚠️ Missing: {path}")

# 1.B PHATE (NOW ROTATED 180 DEGREES)
path = os.path.join(PHATE_DIR, 'mahabharata_phate_coords.npy')
if os.path.exists(path):
    # Load
    coords = np.load(path)
    # Rotate 180 to match t-SNE orientation (War on right)
    coords = rotate_coords(coords, 180) 
    # Plot
    plot_standard(coords, 'Mahabharata: Narrative Flow (PHATE)', '01_mahabharata_phate.png', mode='phate')
else:
    print(f"⚠️ Missing: {path}")


# ==============================================================================
# BLOCK 2: THE NIGHT LAND
# ==============================================================================
print("\n--- Processing Block 2: The Night Land ---")

# 2.A t-SNE
path = os.path.join(TSNE_DIR, 'night_land_coords_2d.npy')
if os.path.exists(path):
    plot_standard(np.load(path), 'The Night Land: Narrative Flow (t-SNE)', '02_nightland_tsne.png', mode='tsne')
else:
    print(f"⚠️ Missing: {path}")

# 2.B PHATE (Rotated 180)
path = os.path.join(PHATE_DIR, 'The_Night_Land_phate_coords.npy')
if os.path.exists(path):
    coords = np.load(path)
    coords = rotate_coords(coords, 180) # Keep this rotation too
    plot_standard(coords, 'The Night Land: Narrative Flow (PHATE - Rotated)', '02_nightland_phate.png', mode='phate')
else:
    print(f"⚠️ Missing: {path}")


# ==============================================================================
# BLOCK 3: SHERLOCK SERIES (COMBINED ANALYSES)
# ==============================================================================
print("\n--- Processing Block 3: Sherlock Series ---")

# 3.A: t-SNE (Combined/Comparable)
sherlock_tsne_files = glob.glob(os.path.join(SHERLOCK_TSNE_DIR, "*.npy"))
for fpath in sherlock_tsne_files:
    fname = os.path.basename(fpath)
    clean_title = fname.replace('_comparable_coords.npy', '').replace('_', ' ').title()
    clean_title += " (Sherlock Combined t-SNE)"
    
    # Save as 03_bookname_tsne.png
    out_name = f"03_{fname.replace('.npy', '.png').replace('_comparable_coords', '_tsne')}"
    plot_standard(np.load(fpath), clean_title, out_name, mode='tsne')

# 3.B: PHATE (Combined/Comparable)
sherlock_phate_map = [
    ("A_Study_in_Scarlet_phate_coords.npy", "A Study in Scarlet"),
    ("The_Sign_of_Four_phate_coords.npy", "The Sign of Four"),
    ("The_Hound_of_Baskervilles_phate_coords.npy", "The Hound of the Baskervilles")
]

for fname, title in sherlock_phate_map:
    path = os.path.join(PHATE_DIR, fname)
    if os.path.exists(path):
        title_full = f"{title} (Sherlock Combined PHATE)"
        # Save as 03_bookname_phate.png
        out_name = f"03_{fname.replace('.npy', '.png').replace('_coords', '')}"
        plot_standard(np.load(path), title_full, out_name, mode='phate')
    else:
        print(f"⚠️ Missing Sherlock PHATE file: {path}")


# ==============================================================================
# BLOCK 4: GLOBAL 5-BOOK ANALYSIS
# ==============================================================================
print("\n--- Processing Block 4: Global 5-Book Analysis ---")

# Explicit list based on your request
global_files = [
    "A_Study_in_Scarlet_comparable_coords.npy",
    "Hound_of_Baskervilles_comparable_coords.npy",
    "Mahabharata_comparable_coords.npy",
    "Sign_of_Four_comparable_coords.npy",
    "The_Night_Land_comparable_coords.npy"
]

for fname in global_files:
    path = os.path.join(GLOBAL_TSNE_DIR, fname)
    if os.path.exists(path):
        clean_title = fname.replace('_comparable_coords.npy', '').replace('_', ' ').title()
        clean_title += " (Global 5-Book Space)"
        
        # Save as 04_bookname.png
        out_name = f"04_{fname.replace('.npy', '.png').replace('_comparable_coords', '_global')}"
        plot_standard(np.load(path), clean_title, out_name, mode='tsne')
    else:
        print(f"⚠️ Missing Global file: {path}")

print("\n--- ALL FIGURES GENERATED ---")