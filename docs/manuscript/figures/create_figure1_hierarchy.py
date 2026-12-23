#!/usr/bin/env python3
"""
Create Figure 1: NAMO Hierarchical Schema Architecture
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch

# Set up the figure
fig, ax = plt.subplots(1, 1, figsize=(31, 9))
ax.set_xlim(0, 31.5)
ax.set_ylim(1.5, 10)
ax.axis("off")

# Color scheme
colors = {
    "abstract": "#E8E8E8",
    "animal": "#FFE5CC",
    "cellular": "#E6F3FF",
    "mps": "#FFE6F0",
    "cellfree": "#FFF8DC",
    "insilico": "#F0FFE6",
    "explant": "#EDE6FF",
    "concrete": "#FFFFFF",
}

# Define positions. Every kind of model system is a direct child of ModelSystem;
# its subclasses sit in one row beneath it, and each parent is centred over them.
families = [
    ("CellularSystem", ["TwoDCellCulture", "ThreeDCellCulture", "CoCulture"]),
    ("MicrophysiologicalSystem", ["OrganOnChip", "TissueOnChip"]),
    (
        "CellFreeSystem",
        ["BiochemicalAssay", "PhysicochemicalAssay", "SimulatedFluidSystem"],
    ),
    (
        "InSilicoModel",
        ["QSARModel", "PBPKModel", "MLModel", "DigitalTwin", "MetabolicModel"],
    ),
    ("ExplantSystem", ["PrecisionCutTissueSlice"]),
    ("AnimalModel", []),
]
positions = {}
x = 1.0
for parent, children in families:
    xs = []
    for child in children or [None]:
        if child:
            positions[child] = (x, 5)
        xs.append(x)
        x += 1.95
    positions[parent] = (sum(xs) / len(xs), 7)
    x += 0.4  # gap between families
positions["Organoid"] = (positions["ThreeDCellCulture"][0], 3.3)
positions["ModelSystem"] = ((x - 2.35) / 2 + 0.5, 9)


# Box properties
def create_box(ax, pos, text, color, is_abstract=False):
    """Create a box for a class"""
    width = 1.6
    height = 0.6

    if is_abstract:
        # Italic font and dashed border for abstract classes
        box = FancyBboxPatch(
            (pos[0] - width / 2, pos[1] - height / 2),
            width,
            height,
            boxstyle="round,pad=0.1",
            facecolor=color,
            edgecolor="#666666",
            linestyle="--",
            linewidth=2,
        )
        font_style = "italic"
    else:
        box = FancyBboxPatch(
            (pos[0] - width / 2, pos[1] - height / 2),
            width,
            height,
            boxstyle="round,pad=0.1",
            facecolor=color,
            edgecolor="#333333",
            linewidth=2,
        )
        font_style = "normal"

    ax.add_patch(box)
    ax.text(
        pos[0],
        pos[1],
        text,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold" if not is_abstract else "normal",
        fontstyle=font_style,
    )
    return box


# Draw connections
def draw_connection(ax, start_pos, end_pos, style="solid"):
    """Draw connection between boxes"""
    arrow = ConnectionPatch(
        start_pos,
        end_pos,
        "data",
        "data",
        arrowstyle="->",
        shrinkA=30,
        shrinkB=30,
        mutation_scale=20,
        fc="black",
        linestyle=style,
        linewidth=1.5,
    )
    ax.add_artist(arrow)


# Create boxes
create_box(ax, positions["ModelSystem"], "ModelSystem", colors["abstract"], True)

# Direct children of ModelSystem
create_box(ax, positions["CellularSystem"], "CellularSystem", colors["cellular"])
create_box(
    ax,
    positions["MicrophysiologicalSystem"],
    "Microphysiological\nSystem",
    colors["mps"],
    True,
)
create_box(ax, positions["CellFreeSystem"], "CellFreeSystem", colors["cellfree"])
create_box(ax, positions["InSilicoModel"], "InSilicoModel", colors["insilico"])
create_box(ax, positions["ExplantSystem"], "ExplantSystem", colors["explant"])
create_box(ax, positions["AnimalModel"], "AnimalModel", colors["animal"])

# Cellular subtypes
create_box(ax, positions["TwoDCellCulture"], "2D Cell\nCulture", colors["cellular"])
create_box(ax, positions["ThreeDCellCulture"], "3D Cell\nCulture", colors["cellular"])
create_box(ax, positions["Organoid"], "Organoid", colors["cellular"])
create_box(ax, positions["CoCulture"], "Co-Culture", colors["cellular"])

# MPS subtypes
create_box(ax, positions["OrganOnChip"], "Organ-\non-Chip", colors["mps"])
create_box(ax, positions["TissueOnChip"], "Tissue-\non-Chip", colors["mps"])

# Cell-free subtypes
create_box(ax, positions["BiochemicalAssay"], "Biochemical\nAssay", colors["cellfree"])
create_box(
    ax, positions["PhysicochemicalAssay"], "Physicochemical\nAssay", colors["cellfree"]
)
create_box(
    ax, positions["SimulatedFluidSystem"], "Simulated\nFluid System", colors["cellfree"]
)

# In Silico subtypes
create_box(ax, positions["QSARModel"], "QSAR\nModel", colors["insilico"])
create_box(ax, positions["PBPKModel"], "PBPK\nModel", colors["insilico"])
create_box(ax, positions["MLModel"], "ML\nModel", colors["insilico"])
create_box(ax, positions["DigitalTwin"], "Digital\nTwin", colors["insilico"])
create_box(ax, positions["MetabolicModel"], "Metabolic\nModel", colors["insilico"])

# Explant subtypes
create_box(
    ax,
    positions["PrecisionCutTissueSlice"],
    "Precision-Cut\nTissue Slice",
    colors["explant"],
)

# Draw connections
parents = {"ModelSystem": [parent for parent, _ in families]}
parents.update({parent: children for parent, children in families if children})
parents["ThreeDCellCulture"] = ["Organoid"]
for parent, children in parents.items():
    for child in children:
        draw_connection(ax, positions[parent], positions[child])

# Add legend
legend_elements = [
    mpatches.Patch(
        facecolor=colors["abstract"],
        edgecolor="#666666",
        linestyle="--",
        label="Abstract Class",
    ),
    mpatches.Patch(
        facecolor=colors["animal"], edgecolor="#333333", label="Animal Model"
    ),
    mpatches.Patch(
        facecolor=colors["cellular"], edgecolor="#333333", label="Cellular System"
    ),
    mpatches.Patch(
        facecolor=colors["mps"], edgecolor="#333333", label="Microphysiological System"
    ),
    mpatches.Patch(
        facecolor=colors["cellfree"], edgecolor="#333333", label="Cell-Free System"
    ),
    mpatches.Patch(
        facecolor=colors["insilico"], edgecolor="#333333", label="In Silico Model"
    ),
    mpatches.Patch(
        facecolor=colors["explant"], edgecolor="#333333", label="Explant System"
    ),
]
ax.legend(
    handles=legend_elements,
    loc="lower center",
    ncol=7,
    bbox_to_anchor=(0.5, -0.05),
    frameon=False,
)

# Add title
plt.title(
    "Figure 1: NAMO Hierarchical Schema Architecture",
    fontsize=14,
    fontweight="bold",
    pad=20,
)

# Save figure
plt.tight_layout()
plt.savefig("figure1_namo_hierarchy.pdf", dpi=300, bbox_inches="tight")
plt.savefig("figure1_namo_hierarchy.png", dpi=300, bbox_inches="tight")
# plt.show()  # Commented out for non-interactive execution

print("Figure 1 created successfully!")
