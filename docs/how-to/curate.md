# NAMO Paper Curation Guides

This directory contains comprehensive guides for curating different types of NAM (New Approach Methodology) research papers into the NAMO data model. Each guide provides step-by-step instructions tailored to the specific characteristics and requirements of different model types.

## Available Guides

### 📧 [How to Curate an Organoid Paper](curate-organoid-paper.md)

Learn to curate organoid research papers with focus on:
- **Biological complexity**: Self-organization, differentiation protocols
- **Culture systems**: Matrix composition, growth factors, cost optimization  
- **Validation strategies**: Morphological, functional, and molecular assessment
- **Example**: Takahashi et al. cost-reduced intestinal organoid drug screening

**Key Features**:
- Step-by-step walkthrough from abstract to final YAML
- Emphasis on biological differentiation and self-organization
- Culture optimization and cost-reduction strategies
- Organoid-specific validation metrics

---

### 🔬 [How to Curate an Organ-on-Chip Paper](curate-organ-on-chip-paper.md)

Learn to curate organ-on-chip and microphysiological system papers with focus on:
- **Technical engineering**: Microfluidic design, flow control, sensor integration
- **System architecture**: Multi-channel, layered, and complex geometries
- **Performance metrics**: Throughput, automation, reproducibility
- **Example**: Zhu et al. dynamic multi-organ drug screening platform

**Key Features**:
- Detailed microfluidic design parameter extraction
- Enum validation for technical specifications
- Multi-organ system integration approaches
- Engineering-focused validation strategies

---

## General Curation Principles

### Universal Best Practices

1. **Start with Paper Structure**
   - **Abstract**: Identifies model type and key innovation
   - **Methods**: Technical protocols and parameters  
   - **Results**: Performance data and validation
   - **Discussion**: Context and limitations

2. **Schema Mapping**
   - Use appropriate ontology IDs (UBERON for anatomy, CL for cell types)
   - Ensure controlled vocabulary compliance
   - Check enum values against schema definitions
   - Validate required fields for each model class

3. **Technical Accuracy**
   - Extract quantitative measurements and performance metrics
   - Capture innovation and unique features
   - Document validation approaches and results
   - Include comprehensive literature references

4. **Quality Assurance**
   - Run `just test` to ensure YAML validates
   - Verify all required fields are complete
   - Check enum values are correct
   - Test against the schema after curation

## Model Type Decision Tree

```
Is it intact tissue or an organ kept alive outside the body,
with its cells never dissociated? (Often called ex vivo.)
├─ Yes: an explant, whether or not it is kept on a microfluidic device
│   ├─ Cut as slices of uniform thickness → PrecisionCutTissueSlice
│   └─ Anything else (excised cornea, isolated organ) → ExplantSystem
└─ No: Is it built from cells in a microfluidic device?
    ├─ Yes: Use OrganOnChip or TissueOnChip guide
    │   ├─ Focus on organ physiology → OrganOnChip
    │   └─ Focus on tissue function → TissueOnChip
    └─ No: Is it self-organizing from stem cells?
        ├─ Yes: Use Organoid guide
        └─ No: Consider the other classes
            ├─ Cells on a permeable support, apical side exposed to air →
            │   AirLiquidInterfaceCulture
            ├─ 3D cell culture without microfluidics → ThreeDCellCulture
            ├─ Cell culture, format not stated → CellularSystem
            ├─ No intact cells (in chemico) → CellFreeSystem or a subclass
            ├─ Computational model → MLModel, QSARModel, etc.;
            │   InSilicoModel if no subclass fits
            ├─ Animal model → AnimalModel
            └─ None of these can be chosen → UnclassifiedModelSystem,
                with unclassified_reason
```

Use `UnclassifiedModelSystem` only as a last resort, and say why in
`unclassified_reason`: `SOURCE_DOES_NOT_STATE` when the source does not say
enough to choose a class, `NO_NAMO_CLASS` when it is clear what the system is
and NAMO has no class for it. When the source gives the family and nothing
more, use the class at the head of the family instead (`CellularSystem`,
`InSilicoModel`, `ExplantSystem`, `CellFreeSystem`).

A source's "ex vivo" label does not decide the class. An organoid grown from
tissue-derived stem cells is an `Organoid`, and cells isolated from tissue and
then cultured are a `CellularSystem`.

## Schema Classes Summary

| Model Class | Abstract? | Key Features | Required Fields |
|-------------|-----------|--------------|----------------|
| `Organoid` | No | Self-organizing, stem cell-derived | `organ_modeled`, `cell_source` |
| `OrganOnChip` | No | Microfluidic, organ physiology | `organ_modeled`, `microfluidic_design` |
| `TissueOnChip` | No | Microfluidic, tissue function | `anatomical_structure_modeled`, `microfluidic_design` |
| `MicrophysiologicalSystem` | **Yes** | Use concrete subclasses above | N/A |
| `ThreeDCellCulture` | No | 3D without microfluidics | `three_d_architecture` |
| `AirLiquidInterfaceCulture` | No | Cells on a permeable support, exposed to air; not 2D or 3D | None beyond `id` and `name` |
| `CellularSystem` | No | Use directly only when the culture format is not stated | None beyond `id` and `name` |
| `InSilicoModel` | No | Use directly only when no subclass fits | None beyond `id` and `name` |
| `ExplantSystem` | No | Intact tissue or organ kept outside the body | None beyond `id` and `name`; give `tissue_of_origin` and `species` |
| `PrecisionCutTissueSlice` | No | Explant cut as uniform slices | As `ExplantSystem`; give `slice_thickness` |
| `UnclassifiedModelSystem` | No | Last resort: no other class can be chosen | `unclassified_reason` |

## Common Enum Values

### Architecture Types  
- **Microfluidic**: `SINGLE_CHANNEL`, `MULTI_CHANNEL`, `LAYERED`
- **3D Culture**: `SPHEROID`, `SCAFFOLD_BASED`, `HYDROGEL_EMBEDDED`

### Flow Control
- `SYRINGE_PUMP`, `PRESSURE_DRIVEN`, `GRAVITY_DRIVEN`, `PERISTALTIC_PUMP`

## Troubleshooting

### Common Validation Errors

1. **Unknown enum code**: Check schema for valid enum values
2. **Missing required field**: Add mandatory fields for model class
3. **Invalid class name**: Use concrete classes, not abstract ones
4. **Incorrect file naming**: Use `ClassName-example-ID.yaml` format

### Getting Help

- Check existing examples in `tests/data/valid/`
- Validate with `just test` after changes
- Review schema definitions in `src/namo/schema/namo.yaml`
- Consult class-specific guides for detailed instructions

---

*These guides ensure comprehensive, accurate curation while maintaining consistency with the NAMO data model across different types of NAM research.*