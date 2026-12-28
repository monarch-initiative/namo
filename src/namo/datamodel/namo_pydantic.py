from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.11.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'namo',
     'default_range': 'string',
     'description': 'NAMO (New Approach Methodology Ontology and Schema) is a '
                    'schema for describing the model\n'
                    'systems and methods used in toxicology, drug discovery and '
                    'biomedical research, built to\n'
                    'advance the 3Rs: the Replacement, Reduction and Refinement of '
                    'animal use, first set out by\n'
                    'Russell and Burch in *The Principles of Humane Experimental '
                    'Technique* (London: Methuen, 1959).\n'
                    '\n'
                    "NAMO's scope is all three Rs, not replacement alone. Each is "
                    'given below as Russell and\n'
                    'Burch defined it, quoted by Hubrecht and Carter\n'
                    '([Animals 2019](https://doi.org/10.3390/ani9100754)), and as '
                    'the\n'
                    '[NC3Rs](https://nc3rs.org.uk/who-we-are/3rs) defines it '
                    'today:\n'
                    '\n'
                    '- **Replacement**\n'
                    '  - Russell and Burch: "The substitution for conscious living '
                    'higher animals of insentient\n'
                    '    material"\n'
                    '  - NC3Rs: "Avoiding or replacing the use of animals in areas '
                    'where they otherwise would\n'
                    '    have been used."\n'
                    '- **Reduction**\n'
                    '  - Russell and Burch: "Reduction in the number of animals '
                    'used to obtain information of\n'
                    '    given amount and precision"\n'
                    '  - NC3Rs: "Minimising the number of animals used consistent '
                    'with scientific aims."\n'
                    '- **Refinement**\n'
                    '  - Russell and Burch: "Any decrease in the severity of '
                    'inhumane procedures applied to those\n'
                    '    animals, which still have to be used."\n'
                    '  - NC3Rs: "Minimising the pain, suffering, distress or '
                    'lasting harm that research animals\n'
                    '    might experience."\n'
                    '\n'
                    'Refinement, in both versions, concerns animals that are still '
                    "used, and Russell and Burch's\n"
                    'Replacement admits lower animals in place of "conscious '
                    'living higher animals". The history\n'
                    'of the 3Rs, and how organisations define NAMs, are set out '
                    'in\n'
                    '[How organisations define '
                    'NAMs](https://monarch-initiative.github.io/namo/background/nam-definitions/).\n'
                    '\n'
                    'A method can serve any of the three, so NAMO describes animal '
                    'models as well as organoids,\n'
                    'organ-on-chip systems, 3D cell cultures, computational models '
                    'and other New Approach\n'
                    'Methodologies (NAMs).\n'
                    '\n'
                    '## Schema Organization\n'
                    '\n'
                    'The schema follows a hierarchical structure that mirrors how '
                    'NAM research is organized and conducted:\n'
                    '\n'
                    'The top-level entity is a [Dataset](Dataset.md), which serves '
                    'as a container for related research\n'
                    'activities. A dataset might represent all NAM models from a '
                    'specific laboratory, regulatory study,\n'
                    'or collaborative research program.\n'
                    '\n'
                    'Each dataset contains one or more [Studies](Study.md), which '
                    'are focused investigations using\n'
                    'specific NAM approaches. For example, a study might '
                    'investigate "Hepatotoxicity screening using\n'
                    'liver organoids" or "Multi-organ drug ADMET assessment using '
                    'microphysiological systems."\n'
                    '\n'
                    "Within each study, you'll find:\n"
                    '\n'
                    '### Model Systems\n'
                    'The core of NAMO is the representation of different [kinds of '
                    'model system](ModelSystem.md):\n'
                    '\n'
                    '- **[Organoids](Organoid.md)**: Self-organizing 3D tissue '
                    'models derived from stem cells that\n'
                    '  recapitulate organ-specific architecture and function. '
                    'Examples include brain organoids for\n'
                    '  neurotoxicity testing, intestinal organoids for drug '
                    'absorption studies, and liver organoids\n'
                    '  for metabolism research.\n'
                    '\n'
                    '- **[Organ-on-Chip Systems](OrganOnChip.md)**: Microfluidic '
                    'devices that simulate organ-level\n'
                    '  physiology with precise control over cellular '
                    'microenvironment. These include lung-on-chip\n'
                    '  for inhalation toxicology, heart-on-chip for cardiotoxicity '
                    'assessment, and multi-organ\n'
                    '  chips for systemic drug effects.\n'
                    '\n'
                    '- **[Tissue-on-Chip Systems](TissueOnChip.md)**: Microfluidic '
                    'models focused on specific tissue\n'
                    '  functions such as blood-brain barrier chips, skin models '
                    'for dermatological testing, and\n'
                    '  kidney proximal tubule chips for nephrotoxicity screening.\n'
                    '\n'
                    '- **[3D Cell Cultures](ThreeDCellCulture.md)**: '
                    'Three-dimensional cell culture systems including\n'
                    '  spheroids, scaffold-based cultures, and bioengineered '
                    'tissues that provide more physiologically\n'
                    '  relevant environments than traditional 2D cultures.\n'
                    '\n'
                    '- **[2D Cell Cultures](TwoDCellCulture.md)**: Monolayer cell '
                    'culture systems with specialized\n'
                    '  configurations, substrates, and culture conditions '
                    'optimized for specific applications.\n'
                    '\n'
                    '- **[Air-Liquid Interface '
                    'Cultures](AirLiquidInterfaceCulture.md)**: Cells grown on a '
                    'permeable\n'
                    '  support with their apical surface exposed to air, such as '
                    'airway epithelium used to test\n'
                    '  inhaled aerosols, gases and particles.\n'
                    '\n'
                    '- **[Co-Culture Systems](CoCulture.md)**: Multi-cell-type '
                    'culture systems that model cellular\n'
                    '  interactions, tissue interfaces, and organ-level '
                    'communication pathways.\n'
                    '\n'
                    '- **[Explant Systems](ExplantSystem.md)**: Tissue or organs '
                    'kept alive outside the body with\n'
                    '  their native architecture intact, the methods usually '
                    'called ex vivo, such as\n'
                    '  [precision-cut tissue slices](PrecisionCutTissueSlice.md), '
                    'excised corneas and isolated\n'
                    '  organs.\n'
                    '\n'
                    '### Computational Models\n'
                    'NAMO supports various in silico approaches:\n'
                    '\n'
                    '- **[Machine Learning Models](MLModel.md)**: AI/ML systems '
                    'for toxicity prediction, including\n'
                    '  deep learning models for chemical structure-activity '
                    'relationships, neural networks for\n'
                    '  dose-response modeling, and ensemble methods for '
                    'multi-endpoint prediction.\n'
                    '\n'
                    '- **[QSAR Models](QSARModel.md)**: Quantitative '
                    'Structure-Activity Relationship models that\n'
                    '  predict biological activity from molecular structure, '
                    'including traditional statistical\n'
                    '  approaches and modern machine learning implementations.\n'
                    '\n'
                    '- **[Molecular Models](MolecularModel.md)**: Structure-based '
                    'models of a specific biomolecule\n'
                    '  built from its three-dimensional structure, including '
                    'homology modelling, molecular docking,\n'
                    '  and molecular dynamics simulations.\n'
                    '\n'
                    '- **[PBPK Models](PBPKModel.md)**: Physiologically based '
                    'pharmacokinetic models whose\n'
                    '  compartments are organs or tissues and whose parameters '
                    'come from physiology, used to\n'
                    '  simulate the absorption, distribution, metabolism and '
                    'excretion of a drug or any other\n'
                    '  chemical.\n'
                    '\n'
                    '- **[Compartmental PK Models](CompartmentalPKModel.md)**: '
                    'Pharmacokinetic or toxicokinetic\n'
                    '  models of one or a few compartments that are not organs, '
                    'with rate constants fitted to\n'
                    '  measured concentration time courses.\n'
                    '\n'
                    '- **[Digital Twins](DigitalTwin.md)**: Models of one '
                    'individual, such as one patient or one\n'
                    "  patient's organ, built or updated from that individual's "
                    'own data. Continuous or real-time\n'
                    '  updating is common but not required.\n'
                    '\n'
                    '- **[Metabolic Models](MetabolicModel.md)**: Constraint-based '
                    'models of metabolism, usually\n'
                    '  at genome scale, that predict steady-state fluxes, for '
                    'example by flux balance analysis.\n'
                    '\n'
                    '- **[Kinetic Models](KineticModel.md)**: Mechanistic models '
                    'whose state variables change\n'
                    '  over time by rate equations, usually ordinary differential '
                    'equations, such as models of\n'
                    '  hormone feedback, cardiac action potentials or viral '
                    'dynamics.\n'
                    '\n'
                    '- **[Rule-Based Models](RuleBasedModel.md)**: Kinetic models '
                    'of biochemical reaction networks\n'
                    '  written as rules over molecular sites rather than as a list '
                    'of reactions, usually in\n'
                    '  BioNetGen language or Kappa.\n'
                    '\n'
                    '- **[Logical Models](LogicalModel.md)**: Boolean and other '
                    'discrete network models in which\n'
                    '  each component is updated by logical rules over its '
                    'regulators, often derived from\n'
                    '  molecular interaction maps.\n'
                    '\n'
                    '- **[Agent-Based Models](AgentBasedModel.md)**: Simulations '
                    'of individual cells or other\n'
                    '  agents, each following its own rules, from whose '
                    'interactions tissue-level behaviour\n'
                    '  emerges.\n'
                    '\n'
                    '- **[Biomechanical Models](BiomechanicalModel.md)**: Models '
                    'of how a tissue, organ, body\n'
                    '  region or whole body deforms, carries load or moves, '
                    'including finite element continuum\n'
                    '  models and multibody musculoskeletal models.\n'
                    '\n'
                    '- **[Computational Fluid Dynamics '
                    'Models](ComputationalFluidDynamicsModel.md)**: Models of\n'
                    '  fluid flow in the body, such as blood flow or airflow, '
                    'solved on a mesh of the anatomy.\n'
                    '\n'
                    '- **[Bayesian Network Models](BayesianNetworkModel.md)**: '
                    'Probabilistic models over a directed\n'
                    '  acyclic graph of conditional dependencies, used in '
                    'toxicology to combine evidence from\n'
                    '  several assays or key events into the probability of an '
                    'outcome.\n'
                    '\n'
                    '- **[Quantitative Key Event Relationship '
                    'Models](QuantitativeKERModel.md)**: The quantified\n'
                    '  link between two key events of an adverse outcome pathway, '
                    'as a response-response function\n'
                    '  or a conditional probability matrix, naming the model '
                    'systems it was quantified from.\n'
                    '\n'
                    '- **[Quantitative AOP Models](QuantitativeAOPModel.md)**: An '
                    'assembly of those links, and of\n'
                    '  the models that implement them, covering an adverse outcome '
                    'pathway from its molecular\n'
                    '  initiating event to its adverse outcome.\n'
                    '\n'
                    '### Technical Specifications\n'
                    '\n'
                    '#### Microfluidic Design\n'
                    'For chip-based systems, detailed [microfluidic '
                    'design](MicrofluidicDesign.md) specifications\n'
                    'capture device architecture, including channel '
                    'configurations, flow control methods, sensor\n'
                    'integration, and material properties essential for '
                    'reproducibility and standardization.\n'
                    '\n'
                    '#### Validation and Concordance\n'
                    'NAMO emphasizes validation through [structured concordance '
                    'analysis](StructuredConcordanceResult.md):\n'
                    '\n'
                    '- **[Molecular Similarity](MolecularSimilarity.md)**: Gene '
                    'expression profiles, protein markers,\n'
                    '  and metabolomic signatures compared to reference biological '
                    'systems\n'
                    '- **[Functional Parity](FunctionalParity.md)**: Physiological '
                    'responses, barrier functions,\n'
                    '  and cellular behaviors that match in vivo counterparts\n'
                    '- **[Reproducibility](ReproducibilityAssessment.md)**: '
                    'Inter-laboratory consistency, batch-to-batch\n'
                    '  variation, and quality control metrics\n'
                    '\n'
                    '#### Performance Metrics\n'
                    'Quantitative assessment through standardized [functional '
                    'assays](FunctionalAssay.md) that\n'
                    'measure model performance, sensitivity, specificity, and '
                    'predictive accuracy against known\n'
                    'outcomes and regulatory endpoints.\n'
                    '\n'
                    '## Use Cases\n'
                    '\n'
                    'NAMO supports diverse applications across multiple domains:\n'
                    '\n'
                    '### Regulatory Toxicology\n'
                    '- **Chemical Safety Assessment**: Systematic evaluation of '
                    'chemical toxicity using integrated\n'
                    '  NAM approaches\n'
                    '- **Cosmetics Testing**: Non-animal approaches for skin '
                    'sensitization, eye irritation, and\n'
                    '  systemic toxicity assessment as required by regulations '
                    'worldwide\n'
                    '- **Pesticide Evaluation**: Environmental and human health '
                    'risk assessment using NAMs for\n'
                    '  neurotoxicity, endocrine disruption, and developmental '
                    'toxicity endpoints\n'
                    '\n'
                    '### Pharmaceutical Development\n'
                    '- **Drug Discovery**: Early-stage compound screening using '
                    'organ-specific models to identify\n'
                    '  promising candidates and eliminate toxic compounds\n'
                    '- **ADMET Profiling**: Absorption, Distribution, Metabolism, '
                    'Excretion, and Toxicity assessment\n'
                    '  using integrated organ-on-chip platforms and computational '
                    'models\n'
                    '- **Precision Medicine**: Patient-derived organoids and '
                    'digital twins for personalized drug\n'
                    '  selection and dosing strategies\n'
                    '\n'
                    '### Academic Research\n'
                    '- **Disease Modeling**: Patient-specific organoids for '
                    'studying rare diseases, cancer biology,\n'
                    '  and genetic disorders in controlled laboratory '
                    'environments\n'
                    '- **Mechanistic Studies**: Investigation of toxicity '
                    'pathways, cellular responses, and\n'
                    '  molecular mechanisms using well-characterized NAM systems\n'
                    '- **Method Development**: Innovation in NAM technologies, '
                    'validation approaches, and\n'
                    '  standardization protocols\n'
                    '\n'
                    '## Key Features\n'
                    '\n'
                    '- **Multi-Modal Integration**: Support for combining multiple '
                    'NAM approaches in integrated\n'
                    '  testing strategies (ITS) and adverse outcome pathways '
                    '(AOPs)\n'
                    '- **Standardization Focus**: Emphasis on reproducibility, '
                    'quality control, and inter-laboratory\n'
                    '  harmonization essential for regulatory acceptance\n'
                    '- **Literature Integration**: Comprehensive '
                    '[reference](Reference.md) system linking models\n'
                    '  to peer-reviewed publications, regulatory guidance, and '
                    'validation studies\n'
                    '- **Ontology Alignment**: Integration with established '
                    'ontologies including UBERON (anatomy),\n'
                    '  CL (cell types), CHEBI (chemicals), and OBI (biomedical '
                    'investigations)\n'
                    '\n'
                    'For detailed curation guidelines, see:\n'
                    '- [How to Curate Organoid '
                    'Papers](https://monarch-initiative.github.io/namo/how-to/curate-organoid-paper/)\n'
                    '- [How to Curate Organ-on-Chip '
                    'Papers](https://monarch-initiative.github.io/namo/how-to/curate-organ-on-chip-paper/)\n',
     'id': 'https://w3id.org/monarch-initiative/namo',
     'imports': ['linkml:types'],
     'license': 'BSD-3-Clause',
     'name': 'namo',
     'prefixes': {'BAO': {'prefix_prefix': 'BAO',
                          'prefix_reference': 'http://www.bioassayontology.org/bao#BAO_'},
                  'BFO': {'prefix_prefix': 'BFO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/BFO_'},
                  'CHEBI': {'prefix_prefix': 'CHEBI',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/CHEBI_'},
                  'CL': {'prefix_prefix': 'CL',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/CL_'},
                  'COB': {'prefix_prefix': 'COB',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/COB_'},
                  'ECTO': {'prefix_prefix': 'ECTO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/ECTO_'},
                  'EDAM': {'prefix_prefix': 'EDAM',
                           'prefix_reference': 'http://edamontology.org/'},
                  'EFO': {'prefix_prefix': 'EFO',
                          'prefix_reference': 'http://www.ebi.ac.uk/efo/EFO_'},
                  'ENVO': {'prefix_prefix': 'ENVO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/ENVO_'},
                  'GO': {'prefix_prefix': 'GO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/GO_'},
                  'HP': {'prefix_prefix': 'HP',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/HP_'},
                  'HsapDv': {'prefix_prefix': 'HsapDv',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/HsapDv_'},
                  'IAO': {'prefix_prefix': 'IAO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/IAO_'},
                  'MAMO': {'prefix_prefix': 'MAMO',
                           'prefix_reference': 'http://identifiers.org/mamo/MAMO_'},
                  'MESH': {'prefix_prefix': 'MESH',
                           'prefix_reference': 'http://id.nlm.nih.gov/mesh/'},
                  'MONDO': {'prefix_prefix': 'MONDO',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/MONDO_'},
                  'MP': {'prefix_prefix': 'MP',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/MP_'},
                  'MmusDv': {'prefix_prefix': 'MmusDv',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/MmusDv_'},
                  'NCBITaxon': {'prefix_prefix': 'NCBITaxon',
                                'prefix_reference': 'http://purl.obolibrary.org/obo/NCBITaxon_'},
                  'NCIT': {'prefix_prefix': 'NCIT',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/NCIT_'},
                  'OBI': {'prefix_prefix': 'OBI',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/OBI_'},
                  'PATO': {'prefix_prefix': 'PATO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/PATO_'},
                  'PR': {'prefix_prefix': 'PR',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/PR_'},
                  'STATO': {'prefix_prefix': 'STATO',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/STATO_'},
                  'UBERON': {'prefix_prefix': 'UBERON',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/UBERON_'},
                  'UO': {'prefix_prefix': 'UO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/UO_'},
                  'UPHENO': {'prefix_prefix': 'UPHENO',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/UPHENO_'},
                  'aop': {'prefix_prefix': 'aop',
                          'prefix_reference': 'https://aopwiki.org/aops/'},
                  'aop.events': {'prefix_prefix': 'aop.events',
                                 'prefix_reference': 'https://aopwiki.org/events/'},
                  'aop.relationships': {'prefix_prefix': 'aop.relationships',
                                        'prefix_reference': 'https://aopwiki.org/relationships/'},
                  'biolink': {'prefix_prefix': 'biolink',
                              'prefix_reference': 'https://w3id.org/biolink/'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'example': {'prefix_prefix': 'example',
                              'prefix_reference': 'https://example.org/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'namo': {'prefix_prefix': 'namo',
                           'prefix_reference': 'https://w3id.org/monarch-initiative/namo/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'}},
     'see_also': ['https://monarch-initiative.github.io/namo'],
     'source_file': 'src/namo/schema/namo.yaml',
     'title': 'namo'} )

class SpeciesEnum(str):
    pass


class OrganEnum(str):
    pass


class AnatomicalStructureEnum(str):
    """
    Multicellular anatomical structures — organs, tissues, tracts and barriers alike. Rooted at the term Biolink's `gross anatomical structure` maps to.
    """
    pass


class CellTypeEnum(str):
    pass


class LifeStageEnum(str):
    """
    Developmental and life-cycle stages. Composed rather than rooted at UBERON:0000105 alone: the species-specific developmental ontologies are not asserted as subclasses of it (MmusDv:0000110 has MmusDv:0000000 as its only ontology ancestor), so a UBERON-only root would reject the species-specific terms Biolink's `life stage` lists in its id_prefixes.
    """
    pass


class PhenotypeEnum(str):
    """
    Phenotypic abnormalities across the human and mammalian phenotype ontologies, matching the span of Biolink's `phenotypic feature`.
    """
    pass


class DiseaseEnum(str):
    """
    Diseases in MONDO, rooted at the term Biolink's `disease` maps to.
    """
    pass


class RelativeTimeEnum(str, Enum):
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    AT_SAME_TIME_AS = "AT_SAME_TIME_AS"


class CaseOrControlEnum(str, Enum):
    case_role_in_case_control_study = "CASE"
    control_role_in_case_control_study = "CONTROL"


class StudyDesignEnum(str):
    pass


class InvestigativeProtocolEnum(str):
    pass


class SampleProcessingEnum(str):
    pass


class PresenceEnum(str, Enum):
    PRESENT = "PRESENT"
    """
    The entity is present
    """
    ABSENT = "ABSENT"
    """
    The entity is absent
    """
    BELOW_DETECTION_LIMIT = "BELOW_DETECTION_LIMIT"
    """
    The entity is below the detection limit
    """
    ABOVE_DETECTION_LIMIT = "ABOVE_DETECTION_LIMIT"
    """
    The entity is above the detection limit
    """


class PredictionOutcomeEnum(str, Enum):
    TP = "TP"
    """
    True Positive
    """
    FP = "FP"
    """
    False Positive
    """
    TN = "TN"
    """
    True Negative
    """
    FN = "FN"
    """
    False Negative
    """


class MicrofluidicArchitectureEnum(str, Enum):
    """
    Architecture types for microfluidic devices
    """
    SINGLE_CHANNEL = "SINGLE_CHANNEL"
    """
    Single channel design
    """
    TWO_CHANNEL = "TWO_CHANNEL"
    """
    Two-channel design with separated compartments
    """
    MULTI_CHANNEL = "MULTI_CHANNEL"
    """
    Multiple channels (>2) design
    """
    LAYERED = "LAYERED"
    """
    Layered/stacked channel architecture
    """
    RADIAL = "RADIAL"
    """
    Radial channel architecture
    """
    NETWORK = "NETWORK"
    """
    Network of interconnected channels
    """


class ChannelConfigurationEnum(str, Enum):
    """
    Channel configurations for microfluidic devices
    """
    PARALLEL = "PARALLEL"
    """
    Parallel channel configuration
    """
    SERIAL = "SERIAL"
    """
    Serial/sequential channel configuration
    """
    BRANCHING = "BRANCHING"
    """
    Branching channel configuration
    """
    CIRCULAR = "CIRCULAR"
    """
    Circular/loop channel configuration
    """
    SERPENTINE = "SERPENTINE"
    """
    Serpentine channel pattern
    """
    Y_SHAPED = "Y_SHAPED"
    """
    Y-shaped channel junction
    """
    T_SHAPED = "T_SHAPED"
    """
    T-shaped channel junction
    """


class MembraneTypeEnum(str, Enum):
    POROUS_POLYMER = "POROUS_POLYMER"
    """
    Porous polymer membrane (e.g., PET, PC)
    """
    PDMS = "PDMS"
    """
    Polydimethylsiloxane membrane
    """
    COLLAGEN = "COLLAGEN"
    """
    Collagen-based membrane
    """
    ECM_COATED = "ECM_COATED"
    """
    Extracellular matrix-coated membrane
    """
    TRACK_ETCHED = "TRACK_ETCHED"
    """
    Track-etched membrane
    """
    ELECTROSPUN = "ELECTROSPUN"
    """
    Electrospun fiber membrane
    """
    HYDROGEL = "HYDROGEL"
    """
    Hydrogel membrane
    """


class InterfaceTypeEnum(str, Enum):
    AIR_LIQUID = "AIR_LIQUID"
    """
    Air-liquid interface
    """
    LIQUID_LIQUID = "LIQUID_LIQUID"
    """
    Liquid-liquid interface
    """
    CELL_CELL = "CELL_CELL"
    """
    Direct cell-cell interface
    """
    TISSUE_TISSUE = "TISSUE_TISSUE"
    """
    Tissue-tissue interface
    """
    VASCULAR_EPITHELIAL = "VASCULAR_EPITHELIAL"
    """
    Vascular-epithelial interface
    """


class DeviceMaterialEnum(str, Enum):
    PDMS = "PDMS"
    """
    Polydimethylsiloxane
    """
    GLASS = "GLASS"
    """
    Glass
    """
    PLASTIC = "PLASTIC"
    """
    Plastic (general)
    """
    POLYSTYRENE = "POLYSTYRENE"
    """
    Polystyrene
    """
    POLYCARBONATE = "POLYCARBONATE"
    """
    Polycarbonate
    """
    PMMA = "PMMA"
    """
    Poly(methyl methacrylate)
    """
    COC = "COC"
    """
    Cyclic olefin copolymer
    """
    SILICON = "SILICON"
    """
    Silicon
    """
    HYDROGEL = "HYDROGEL"
    """
    Hydrogel materials
    """


class SurfaceCoatingEnum(str, Enum):
    FIBRONECTIN = "FIBRONECTIN"
    """
    Fibronectin coating
    """
    COLLAGEN = "COLLAGEN"
    """
    Collagen coating
    """
    LAMININ = "LAMININ"
    """
    Laminin coating
    """
    MATRIGEL = "MATRIGEL"
    """
    Matrigel coating
    """
    POLY_L_LYSINE = "POLY_L_LYSINE"
    """
    Poly-L-lysine coating
    """
    GELATIN = "GELATIN"
    """
    Gelatin coating
    """
    RGD_PEPTIDE = "RGD_PEPTIDE"
    """
    RGD peptide coating
    """
    ANTI_FOULING = "ANTI_FOULING"
    """
    Anti-fouling coating
    """
    OXYGEN_PLASMA = "OXYGEN_PLASMA"
    """
    Oxygen plasma treatment
    """


class FlowControlMethodEnum(str, Enum):
    """
    Flow control methods for microfluidic devices
    """
    SYRINGE_PUMP = "SYRINGE_PUMP"
    """
    Syringe pump-driven flow
    """
    PERISTALTIC_PUMP = "PERISTALTIC_PUMP"
    """
    Peristaltic pump-driven flow
    """
    GRAVITY_DRIVEN = "GRAVITY_DRIVEN"
    """
    Gravity-driven flow
    """
    PRESSURE_DRIVEN = "PRESSURE_DRIVEN"
    """
    Pressure-driven flow
    """
    ELECTROOSMOTIC = "ELECTROOSMOTIC"
    """
    Electroosmotic flow
    """
    CAPILLARY_ACTION = "CAPILLARY_ACTION"
    """
    Capillary action-driven flow
    """
    PNEUMATIC_VALVES = "PNEUMATIC_VALVES"
    """
    Pneumatic valve control
    """
    MICROVALVES = "MICROVALVES"
    """
    Integrated microvalves
    """


class IntegratedSensorEnum(str, Enum):
    TEER = "TEER"
    """
    Trans-epithelial electrical resistance sensor
    """
    OXYGEN = "OXYGEN"
    """
    Oxygen sensor
    """
    PH = "PH"
    """
    pH sensor
    """
    TEMPERATURE = "TEMPERATURE"
    """
    Temperature sensor
    """
    PRESSURE = "PRESSURE"
    """
    Pressure sensor
    """
    FLOW_RATE = "FLOW_RATE"
    """
    Flow rate sensor
    """
    ELECTROCHEMICAL = "ELECTROCHEMICAL"
    """
    Electrochemical sensors
    """
    OPTICAL = "OPTICAL"
    """
    Optical sensors
    """
    IMPEDANCE = "IMPEDANCE"
    """
    Impedance sensors
    """


class MechanicalStimulationTypeEnum(str, Enum):
    CYCLIC_STRETCH = "CYCLIC_STRETCH"
    """
    Cyclic stretching
    """
    SHEAR_STRESS = "SHEAR_STRESS"
    """
    Fluid shear stress
    """
    COMPRESSION = "COMPRESSION"
    """
    Compression forces
    """
    TENSION = "TENSION"
    """
    Tensile forces
    """
    HYDROSTATIC_PRESSURE = "HYDROSTATIC_PRESSURE"
    """
    Hydrostatic pressure
    """
    PULSATILE_FLOW = "PULSATILE_FLOW"
    """
    Pulsatile flow
    """
    BREATHING_MOTION = "BREATHING_MOTION"
    """
    Breathing-like cyclic motion
    """
    PERISTALTIC_MOTION = "PERISTALTIC_MOTION"
    """
    Peristaltic-like motion
    """


class CellSourceEnum(str, Enum):
    """
    How the cells of a cellular model were obtained. This is separate from the culture format, which is the model's class: cells from any of these sources can be grown as a 2D culture, a 3D culture, an organoid or on a chip. It is also separate from whether the tissue the cells came from was healthy or diseased, which donor_tissue_state and donor_disease record. (namo#24)
    """
    SOMATIC_TISSUE_DERIVED = "SOMATIC_TISSUE_DERIVED"
    """
    Taken from somatic tissue or blood, without reprogramming or immortalization. PRIMARY and ADULT_STEM_CELL_DERIVED are its children; use this value itself only when the source does not say whether a resident stem or progenitor population was expanded before the cells were used. Example: airway epithelium described only as grown from adult tissue. (namo#123)
    """
    PRIMARY = "PRIMARY"
    """
    Differentiated cells isolated from tissue or blood and cultured without first expanding a stem cell population, with a finite lifespan in culture. Example: primary human hepatocytes.
    """
    ADULT_STEM_CELL_DERIVED = "ADULT_STEM_CELL_DERIVED"
    """
    Grown from the resident stem or progenitor cells of a tissue. Example: intestinal organoids grown from crypt stem cells.
    """
    PSC_DERIVED = "PSC_DERIVED"
    """
    Differentiated from pluripotent stem cells. IPSC_DERIVED and ESC_DERIVED are its children; use this value itself only when the source does not say whether the cells were induced or embryonic.
    """
    IPSC_DERIVED = "IPSC_DERIVED"
    """
    Differentiated from induced pluripotent stem cells.
    """
    ESC_DERIVED = "ESC_DERIVED"
    """
    Differentiated from embryonic stem cells.
    """
    DIRECTLY_REPROGRAMMED = "DIRECTLY_REPROGRAMMED"
    """
    Converted from one somatic cell type into another without passing through a pluripotent stem cell, as when fibroblasts are converted into neurons, neural progenitors or chondrocytes. The starting cells are usually primary cells from a donor or patient, and are described in cell_source_description. Not SOMATIC_TISSUE_DERIVED, which excludes reprogramming, and not PSC_DERIVED, since no pluripotent line is made. Example: induced neural progenitor cells converted from patient fibroblasts. (namo#24)
    """
    IMMORTALIZED_CELL_LINE = "IMMORTALIZED_CELL_LINE"
    """
    A continuous cell line that can be passaged indefinitely, whether it arose from a tumour or was immortalized deliberately. Examples: HepG2, A549, hTERT-immortalized lines. A line from a tumour also takes DISEASED in donor_tissue_state, with the tumour's disease in donor_disease.
    """


class DonorTissueStateEnum(str, Enum):
    """
    Whether the tissue a model's cells came from was healthy or diseased. There is no value for "not stated": leave donor_tissue_state unset. (namo#124)
    """
    HEALTHY = "HEALTHY"
    """
    From tissue the source describes as healthy or normal, including normal tissue taken next to a tumour.
    """
    DISEASED = "DISEASED"
    """
    From diseased tissue, including tumour tissue. Name the disease in donor_disease where the source gives it.
    """


class BiologicalOrganizationLevelEnum(str, Enum):
    """
    Levels of biological organization, from molecules to populations. The levels from MOLECULAR to POPULATION align with the scheme AOP-Wiki uses for key events (Molecular, Cellular, Tissue, Organ, Individual, Population), with two levels added that models distinguish and key events do not: CELLULAR_NEIGHBORHOOD and ORGAN_SYSTEM.
    """
    MOLECULAR = "MOLECULAR"
    """
    Molecules and their interactions, described without regard to the cell they occur in: a chemical binding or reacting with a protein, peptide or nucleic acid, the activity of an enzyme or receptor, or the expression of a gene.
    """
    CELLULAR = "CELLULAR"
    """
    A cell, or cells of one type: the state or behaviour of cells, such as proliferation, differentiation or death, or a process inside the cell, such as mitochondrial function, ion flux or a signalling pathway's activity.
    """
    CELLULAR_NEIGHBORHOOD = "CELLULAR_NEIGHBORHOOD"
    """
    Cell-cell interactions and local microenvironments
    """
    TISSUE = "TISSUE"
    """
    Tissue-level organization and multicellular structures
    """
    ORGAN = "ORGAN"
    """
    Organ-level physiology and function
    """
    ORGAN_SYSTEM = "ORGAN_SYSTEM"
    """
    Several organs working together, as an anatomical organ system or as organs linked by circulation: the hypothalamic-pituitary-gonadal axis, the cardiovascular system, or the gut and liver in first-pass metabolism. Not the whole organism; see ORGANISM.
    """
    ORGANISM = "ORGANISM"
    """
    The whole individual: survival, growth, body weight, behaviour, reproduction, whole-body exposure, or a clinical sign, symptom or disease of the individual.
    """
    POPULATION = "POPULATION"
    """
    A group of organisms considered as a group rather than as individuals: population size, growth rate, abundance, recruitment or sex ratio, or the distribution of an outcome across a human population.
    """


class UnclassifiedReasonEnum(str, Enum):
    """
    Why a model system has been given no more specific class than UnclassifiedModelSystem.
    """
    SOURCE_DOES_NOT_STATE = "SOURCE_DOES_NOT_STATE"
    """
    The source does not say enough to choose a class. A catalogue entry that gives a name, an endpoint and an organ, and does not say whether the method uses cells, tissue, a cell-free reaction or a computation, is an example. A fuller source could settle the class without any change to NAMO.
    """
    NO_NAMO_CLASS = "NO_NAMO_CLASS"
    """
    What the model system is can be told from the source, and NAMO has no class for it. A decellularized tissue scaffold is an example: it holds no cells, so it is not an explant or a cell culture, and it is not a cell-free reaction either. Giving the record a class needs a change to NAMO.
    """


class ComputationalSpatialStructureEnum(str, Enum):
    """
    How the computation of an in silico model is structured in space. It is a property of the model's mathematics, not of the biological system the model stands in for, and it does not say where anything is in the body: a whole-body model can have no spatial structure, and a model of one protein can have explicit geometry. The values run from least to most explicit. This is the part of the removed slot spatial_context that no other slot held. (namo#140)
    """
    NONE = "NONE"
    """
    Space is not represented. The model's variables have no location: a QSAR or machine-learning model over chemical descriptors, a logical or rule-based network of one cell's signalling, a Bayesian network over assay results.
    """
    COMPARTMENTAL = "COMPARTMENTAL"
    """
    The model tracks quantities in named compartments that stand for places, such as organs, tissues, the whole body or the chambers of a device, with transfer between them. Each compartment is well mixed: position within it is not represented. PBPK and compartmental pharmacokinetic models are examples.
    """
    GEOMETRIC = "GEOMETRIC"
    """
    The model has explicit geometry: its variables are located by position, in continuous space, on a mesh or on a lattice, at any scale from the atomic coordinates of a protein to the anatomy of an organ. Computational fluid dynamics, finite element and molecular docking models are examples, and so is an agent-based model whose agents have positions.
    """


class ThreeDArchitectureEnum(str, Enum):
    SPHEROID = "SPHEROID"
    """
    Spherical 3D cell aggregates
    """
    ORGANOID = "ORGANOID"
    """
    Self-organizing 3D structures with organ-like features
    """
    SCAFFOLD_BASED = "SCAFFOLD_BASED"
    """
    Cells grown on 3D scaffolds or matrices
    """
    HYDROGEL_EMBEDDED = "HYDROGEL_EMBEDDED"
    """
    Cells embedded in hydrogel matrices
    """
    BIOPRINTED = "BIOPRINTED"
    """
    3D bioprinted structures
    """
    HANGING_DROP = "HANGING_DROP"
    """
    Spheroids formed using hanging drop method
    """


class CocultureConfigurationEnum(str, Enum):
    DIRECT_CONTACT = "DIRECT_CONTACT"
    """
    Cells in direct physical contact
    """
    TRANSWELL = "TRANSWELL"
    """
    Cells separated by permeable membrane
    """
    CONDITIONED_MEDIA = "CONDITIONED_MEDIA"
    """
    Cells exposed to media conditioned by other cells
    """
    MICROPATTERN = "MICROPATTERN"
    """
    Cells patterned in defined spatial arrangements
    """
    GRADIENT = "GRADIENT"
    """
    Cells exposed to chemical or physical gradients
    """


class RatioTypeEnum(str, Enum):
    PERCENTAGE = "PERCENTAGE"
    """
    Percentage of total cells
    """
    ABSOLUTE = "ABSOLUTE"
    """
    Absolute cell numbers
    """
    FOLD = "FOLD"
    """
    Fold ratio relative to reference
    """


class PBPKCompartmentEnum(str, Enum):
    LIVER = "LIVER"
    """
    Hepatic compartment
    """
    KIDNEY = "KIDNEY"
    """
    Renal compartment
    """
    LUNG = "LUNG"
    """
    Pulmonary compartment
    """
    BRAIN = "BRAIN"
    """
    Central nervous system compartment
    """
    HEART = "HEART"
    """
    Cardiac compartment
    """
    MUSCLE = "MUSCLE"
    """
    Skeletal muscle compartment
    """
    FAT = "FAT"
    """
    Adipose tissue compartment
    """
    SKIN = "SKIN"
    """
    Dermal compartment
    """
    BONE = "BONE"
    """
    Bone tissue compartment
    """
    GI_TRACT = "GI_TRACT"
    """
    Gastrointestinal tract compartment
    """
    UTERUS = "UTERUS"
    """
    Uterine compartment. In a pregnancy model this is the compartment holding the conceptus before the placenta forms, and the target compartment for a developmental exposure estimate.
    """
    PLACENTA = "PLACENTA"
    """
    Placental compartment, for models of maternal-fetal transfer after placentation.
    """
    PLASMA = "PLASMA"
    """
    Plasma compartment
    """
    BLOOD = "BLOOD"
    """
    Blood compartment
    """
    REST_OF_BODY = "REST_OF_BODY"
    """
    The lumped remainder of the body, carrying whatever tissue the model does not represent explicitly. This is a feature of the model's structure rather than an anatomical entity, so it has no ontology meaning.
    """


class DigitalTwinScopeEnum(str, Enum):
    ORGAN = "ORGAN"
    """
    Digital twin of one organ of one individual
    """
    PATIENT = "PATIENT"
    """
    Digital twin of one individual patient as a whole
    """
    PATHWAY = "PATHWAY"
    """
    Digital twin of a biological pathway in one individual
    """
    DISEASE = "DISEASE"
    """
    Digital twin of disease progression in one individual
    """


class MLAlgorithmEnum(str, Enum):
    RANDOM_FOREST = "RANDOM_FOREST"
    """
    Random Forest algorithm
    """
    SUPPORT_VECTOR_MACHINE = "SUPPORT_VECTOR_MACHINE"
    """
    Support Vector Machine
    """
    NEURAL_NETWORK = "NEURAL_NETWORK"
    """
    Artificial Neural Networks
    """
    DEEP_LEARNING = "DEEP_LEARNING"
    """
    Deep learning models
    """
    GRADIENT_BOOSTING = "GRADIENT_BOOSTING"
    """
    Gradient boosting methods
    """
    LINEAR_REGRESSION = "LINEAR_REGRESSION"
    """
    Linear regression models
    """
    LOGISTIC_REGRESSION = "LOGISTIC_REGRESSION"
    """
    Logistic regression models
    """
    NAIVE_BAYES = "NAIVE_BAYES"
    """
    Naive Bayes classifier
    """
    K_MEANS = "K_MEANS"
    """
    K-means clustering
    """
    REINFORCEMENT_LEARNING = "REINFORCEMENT_LEARNING"
    """
    Reinforcement learning approaches
    """


class FeatureTypeEnum(str, Enum):
    MOLECULAR = "MOLECULAR"
    """
    Molecular descriptors and chemical features
    """
    PHENOTYPIC = "PHENOTYPIC"
    """
    Phenotypic and physiological features
    """
    GENOMIC = "GENOMIC"
    """
    Genomic and genetic features
    """
    TRANSCRIPTOMIC = "TRANSCRIPTOMIC"
    """
    Gene expression features
    """
    PROTEOMIC = "PROTEOMIC"
    """
    Protein abundance and modification features
    """
    METABOLOMIC = "METABOLOMIC"
    """
    Metabolite concentration features
    """
    IMAGING = "IMAGING"
    """
    Image-derived features
    """
    CLINICAL = "CLINICAL"
    """
    Clinical and demographic features
    """
    TEMPORAL = "TEMPORAL"
    """
    Time-series and temporal features
    """


class InterpretabilityLevelEnum(str, Enum):
    BLACK_BOX = "BLACK_BOX"
    """
    No interpretability - predictions only
    """
    INTERPRETABLE = "INTERPRETABLE"
    """
    Some level of feature importance available
    """
    EXPLAINABLE = "EXPLAINABLE"
    """
    Full mechanistic interpretation possible
    """
    CAUSAL = "CAUSAL"
    """
    Causal relationships can be inferred
    """


class CrossValidationMethodEnum(str, Enum):
    K_FOLD = "K_FOLD"
    """
    K-fold cross-validation
    """
    STRATIFIED_K_FOLD = "STRATIFIED_K_FOLD"
    """
    Stratified k-fold cross-validation
    """
    LEAVE_ONE_OUT = "LEAVE_ONE_OUT"
    """
    Leave-one-out cross-validation
    """
    TIME_SERIES_SPLIT = "TIME_SERIES_SPLIT"
    """
    Time series cross-validation
    """
    MONTE_CARLO = "MONTE_CARLO"
    """
    Monte Carlo cross-validation
    """


class DataSourceRoleEnum(str, Enum):
    """
    What an in silico model used the data from a source for.
    """
    MODEL_BUILDING = "MODEL_BUILDING"
    """
    The model was trained, fitted or parameterised on these data.
    """
    EVALUATION = "EVALUATION"
    """
    The finished model was tested against these data, which it was not built on.
    """
    PREDICTION_INPUT = "PREDICTION_INPUT"
    """
    The model takes data of this kind as input each time it makes a prediction.
    """


class ResponseRelationshipTypeEnum(str, Enum):
    """
    The form of a quantified relationship between two key events: the shape of the function that gives the downstream key event from the upstream one. LINEAR, EXPONENTIAL, SIGMOIDAL, THRESHOLD and OTHER are the values of the enum of the same name in the AOP Evidence Model schema (EHS-Data-Standards/linkml-aop). CONDITIONAL_PROBABILITY_MATRIX and QUADRATIC and POWER are added because published quantitative key event relationships take those forms and that enum has a value for none of them: Foran et al. 2019 name the probability matrix as the alternative to a response-response function and fitted a quadratic for one of their four modules, and two of the seven equations Yao et al. 2025 fitted are power functions.
    """
    LINEAR = "LINEAR"
    """
    The downstream key event changes in direct proportion to the upstream key event across the range studied.
    """
    EXPONENTIAL = "EXPONENTIAL"
    """
    The downstream key event changes by a constant factor for each unit of change in the upstream key event.
    """
    SIGMOIDAL = "SIGMOIDAL"
    """
    The downstream key event changes little at low levels of change in the upstream key event, steeply across a middle range, and levels off at a maximum, as in a Hill or logistic function.
    """
    QUADRATIC = "QUADRATIC"
    """
    The downstream key event follows a second-order polynomial in the upstream key event.
    """
    POWER = "POWER"
    """
    The downstream key event follows the upstream key event raised to a fitted exponent.
    """
    THRESHOLD = "THRESHOLD"
    """
    The downstream key event does not change until the change in the upstream key event exceeds a threshold.
    """
    CONDITIONAL_PROBABILITY_MATRIX = "CONDITIONAL_PROBABILITY_MATRIX"
    """
    The relationship is a table of the probability of each state of the downstream key event given each state of the upstream one, rather than a continuous function.
    """
    OTHER = "OTHER"
    """
    A form not listed here, such as a non-monotonic relationship, described in response_relationship.
    """


class QAOPTypeEnum(str, Enum):
    """
    Which of the three kinds of quantitative AOP a model is, as Spinu et al. 2020 found them in the literature (doi:10.1007/s00204-020-02774-7). The first is not a mathematical model; the second and third are, and differ in the modelling approach.
    """
    SEMI_QUANTITATIVE_WEIGHT_OF_EVIDENCE = "SEMI_QUANTITATIVE_WEIGHT_OF_EVIDENCE"
    """
    A qualitative AOP extended with empirical data: quantitative weighting and numerical assessment of the lines of evidence, to rank confidence in each key event relationship for further quantification. It computes no prediction.
    """
    PROBABILISTIC = "PROBABILISTIC"
    """
    A model that gives the probability of each state of a key event given the states of those upstream, typically a Bayesian network.
    """
    MECHANISTIC = "MECHANISTIC"
    """
    A model of the biology of the pathway, typically a system of rate equations or a set of fitted response-response functions.
    """


class QAOPCoverageEnum(str, Enum):
    """
    How much of an adverse outcome pathway a quantitative AOP model covers, as Perkins et al. 2019 divide it (doi:10.1002/etc.4505).
    """
    FULL = "FULL"
    """
    Every key event relationship the AOP describes is quantified.
    """
    PARTIAL = "PARTIAL"
    """
    More than one key event relationship is quantified, but not all of them. A model that reaches the adverse outcome by quantifying relationships between non-adjacent key events, skipping the relationships in between, is partial.
    """



class Dataset(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    model_systems: Optional[list[Union[ModelSystem,AnimalModel,CellularSystem,MicrophysiologicalSystem,CellFreeSystem,ExplantSystem,InSilicoModel,UnclassifiedModelSystem,QSARModel,MolecularModel,PBPKModel,DigitalTwin,MLModel,KineticModel,LogicalModel,AgentBasedModel,BiomechanicalModel,BayesianNetworkModel,ComputationalFluidDynamicsModel,CompartmentalPKModel,MetabolicModel,QuantitativeKERModel,QuantitativeAOPModel,RuleBasedModel,PrecisionCutTissueSlice,BiochemicalAssay,SimulatedFluidSystem,PhysicochemicalAssay,PeptideReactivityAssay,OrganOnChip,TissueOnChip,TwoDCellCulture,ThreeDCellCulture,AirLiquidInterfaceCulture,CoCulture,Organoid]]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset']} })
    studies: Optional[list[Study]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    protocols: Optional[list[Union[Protocol,DerivationProtocol,TestMethodProtocol]]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })


class NamedThing(ConfiguredBaseModel):
    """
    A generic grouping for any identifiable entity
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'schema:Thing',
         'exact_mappings': ['biolink:NamedThing'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["NamedThing"] = Field(default="NamedThing", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Study(NamedThing):
    """
    An experiment or set of experiments, planned and reported together, in which one or more model systems are used to obtain data that answer the study's questions. A study holds what was particular to it: its objectives, the treatments it applied, what it measured and the publications that report it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl': {'description': 'a '
                                                                                                       'planned '
                                                                                                       'process '
                                                                                                       'that '
                                                                                                       'consists '
                                                                                                       'of '
                                                                                                       'parts: '
                                                                                                       'planning, '
                                                                                                       'study '
                                                                                                       'design '
                                                                                                       'execution, '
                                                                                                       'documentation '
                                                                                                       'and '
                                                                                                       'which '
                                                                                                       'produce '
                                                                                                       'conclusion(s).',
                                                                                        'source': 'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl'},
                              'https://doi.org/10.1787/9789264078536-en': {'description': '1. '
                                                                                          'Non-clinical '
                                                                                          'health '
                                                                                          'and '
                                                                                          'environmental '
                                                                                          'safety '
                                                                                          'study, '
                                                                                          'henceforth '
                                                                                          'referred '
                                                                                          'to '
                                                                                          'simply '
                                                                                          'as '
                                                                                          '"study", '
                                                                                          'means '
                                                                                          'an '
                                                                                          'experiment '
                                                                                          'or '
                                                                                          'set '
                                                                                          'of '
                                                                                          'experiments '
                                                                                          'in '
                                                                                          'which '
                                                                                          'a '
                                                                                          'test '
                                                                                          'item '
                                                                                          'is '
                                                                                          'examined '
                                                                                          'under '
                                                                                          'laboratory '
                                                                                          'conditions '
                                                                                          'or '
                                                                                          'in '
                                                                                          'the '
                                                                                          'environment '
                                                                                          'to '
                                                                                          'obtain '
                                                                                          'data '
                                                                                          'on '
                                                                                          'its '
                                                                                          'properties '
                                                                                          'and/or '
                                                                                          'its '
                                                                                          'safety, '
                                                                                          'intended '
                                                                                          'for '
                                                                                          'submission '
                                                                                          'to '
                                                                                          'appropriate '
                                                                                          'regulatory '
                                                                                          'authorities. '
                                                                                          '... '
                                                                                          '3. '
                                                                                          'Study '
                                                                                          'plan '
                                                                                          'means '
                                                                                          'a '
                                                                                          'document '
                                                                                          'which '
                                                                                          'defines '
                                                                                          'the '
                                                                                          'objectives '
                                                                                          'and '
                                                                                          'experimental '
                                                                                          'design '
                                                                                          'for '
                                                                                          'the '
                                                                                          'conduct '
                                                                                          'of '
                                                                                          'the '
                                                                                          'study, '
                                                                                          'and '
                                                                                          'includes '
                                                                                          'any '
                                                                                          'amendments.',
                                                                           'source': 'https://doi.org/10.1787/9789264078536-en'}},
         'broad_mappings': ['OBI:0000066'],
         'comments': ["A study is where one study's use of a model system lives: the "
                      'model system names the study in `studies`, and the study holds '
                      'what was specific to that use. The relation runs both ways in '
                      'practice. One model system can be used by several studies, each '
                      'with its own treatments and measurements, and one study can use '
                      'several model systems, each naming it.',
                      "The sources are OBI's investigation (OBI:0000066) and the OECD "
                      "GLP Principles, both quoted below. GLP's study is narrower: a "
                      'study of a test item intended for submission to regulatory '
                      "authorities. NAMO's includes the academic and drug discovery "
                      "studies most model systems are reported in. OBI's investigation "
                      "is broader than NAMO's study: an investigation need not use a "
                      'model system, and a NAMO study is one that does.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.oecd.org/en/topics/sub-issues/testing-of-chemicals/test-guidelines.html',
                      'https://doi.org/10.1371/journal.pbio.3000410']})

    references: Optional[list[Reference]] = Field(default=None, description="""The publications that report this study. A model system's own references describe the system; a study's report what was done with it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    context_of_use: Optional[str] = Field(default=None, description="""What decision will this inform? Care? Policy? Drug approval?""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study']} })
    biological_context: Optional[str] = Field(default=None, description="""tissue/region (anatomy), cell types, sex/age equivalents, mechanics (e.g., cyclic stretch), microenvironment""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study']} })
    perturbations: Optional[str] = Field(default=None, description="""exposure/dose/time; diet/drugs/toxicants""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study']} })
    endpoints: Optional[str] = Field(default=None, description="""The endpoints this study assessed or predicted, as the study names them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study']} })
    plan_comparators: Optional[str] = Field(default=None, description="""What the study compares its results against. A comparator may be one of the study's own arms, such as untreated, control-treated, unedited or gene-corrected cells, or a healthy donor's line; or a reference from outside the study, such as human data, another model system, or, where one exists, a gold-standard assay or a high-quality reference system. A study often needs several comparators, especially in a field where no reference is yet accepted as standard.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Study"] = Field(default="Study", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ModelSystem(NamedThing):
    """
    A biological, chemical, physical or computational system used in place of a native biological system of interest, to obtain information about that system. What it stands in for, and how well, is recorded in `models`; a system used for its own sake, and not as a stand-in for another, is not a model system.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'alt_descriptions': {'https://doi.org/10.1787/5ba6777b-en': {'description': 'Test '
                                                                                     'system: '
                                                                                     'Any '
                                                                                     'biological, '
                                                                                     'chemical '
                                                                                     'or '
                                                                                     'physical '
                                                                                     'system '
                                                                                     'or '
                                                                                     'a '
                                                                                     'combination '
                                                                                     'thereof '
                                                                                     'used '
                                                                                     'in '
                                                                                     'a '
                                                                                     'study. '
                                                                                     'In '
                                                                                     'vitro '
                                                                                     'test '
                                                                                     'systems '
                                                                                     'are '
                                                                                     'mainly '
                                                                                     'biological '
                                                                                     'systems '
                                                                                     '(e.g., '
                                                                                     'cells '
                                                                                     'or '
                                                                                     'tissues), '
                                                                                     'although '
                                                                                     'some '
                                                                                     'of '
                                                                                     'the '
                                                                                     'more '
                                                                                     'recent '
                                                                                     'developments '
                                                                                     'in '
                                                                                     'alternatives '
                                                                                     'to '
                                                                                     'conventional '
                                                                                     'in '
                                                                                     'vivo '
                                                                                     'testing '
                                                                                     '(e.g., '
                                                                                     'gene '
                                                                                     'arrays '
                                                                                     'for '
                                                                                     'toxicogenomics) '
                                                                                     'may '
                                                                                     'also '
                                                                                     'exhibit '
                                                                                     'some '
                                                                                     'attributes '
                                                                                     'of '
                                                                                     'physical-chemical '
                                                                                     'test '
                                                                                     'systems. '
                                                                                     'Test '
                                                                                     'kits, '
                                                                                     'including '
                                                                                     'proprietary '
                                                                                     'test '
                                                                                     'kits, '
                                                                                     'should '
                                                                                     'also '
                                                                                     'be '
                                                                                     'considered '
                                                                                     'as '
                                                                                     'test '
                                                                                     'systems.',
                                                                      'source': 'https://doi.org/10.1787/5ba6777b-en'},
                              'https://doi.org/10.1787/9789264078536-en': {'description': 'Test '
                                                                                          'system '
                                                                                          'means '
                                                                                          'any '
                                                                                          'biological, '
                                                                                          'chemical '
                                                                                          'or '
                                                                                          'physical '
                                                                                          'system '
                                                                                          'or '
                                                                                          'a '
                                                                                          'combination '
                                                                                          'thereof '
                                                                                          'used '
                                                                                          'in '
                                                                                          'a '
                                                                                          'study.',
                                                                           'source': 'https://doi.org/10.1787/9789264078536-en'}},
         'comments': ["This definition is broader than the OECD's test system, quoted "
                      'below, in two ways. It covers computational systems, because an '
                      'in silico model has no biological, chemical or physical system '
                      'and is a model system nonetheless; and it requires standing in '
                      'for another system, because that is what makes a test system a '
                      'model.',
                      '"Native" marks the other side of the relation: the system the '
                      'model stands in for, as it occurs rather than as it is built to '
                      'be represented. It is the only adjective in the definition, and '
                      'it sits on the target rather than on the model, because no '
                      'adjective holds across every kind of model system NAMO '
                      'describes. "Constructed" or "engineered" would exclude an '
                      'animal model that is a wild-type strain, and "surrogate" or '
                      '"proxy" would only repeat "used in place of". The term is '
                      'defined in BiologicalSystem.',
                      'A commercial assay kit, including a proprietary one, is a model '
                      "system, following GIVIMP's second edition, which counts a test "
                      'kit as a test system.',
                      'Where the two quoted definitions sit in their sources. The '
                      'first is the OECD Principles of Good Laboratory Practice (as '
                      'revised in 1997), ENV/MC/CHEM(98)17, OECD Series on Principles '
                      'of Good Laboratory Practice and Compliance Monitoring No. 1, '
                      'section 2.3 "Terms Concerning the Non-Clinical Health and '
                      'Environmental Safety Study", item 6. The second is the Guidance '
                      'Document on Good In Vitro Method Practices (GIVIMP), Second '
                      'Edition, OECD Series on Testing and Assessment No. 421 (2025), '
                      'Glossary; No. 286 is the first edition, of 2018. GIVIMP carries '
                      'the GLP sentence forward unchanged and adds that an in vitro '
                      'test system is mainly biological and may have "some attributes '
                      'of physical-chemical test systems".',
                      'A model system is not the method that uses it. A test method is '
                      'the model system together with the readout taken from it and, '
                      'where there is one, the prediction model that turns that '
                      'readout into a result; the protocol for a test method is a '
                      'TestMethodProtocol. Where the readout sits differs by kind of '
                      'model: separate from the system for cellular and animal models, '
                      'part of it for cell-free systems, and absent for in silico '
                      'models, which predict an endpoint rather than measure one.',
                      "One study's use of a model system is the model system together "
                      'with the Study it is used in, reached through `studies`. A '
                      'record describes a model system, and what one study did with it '
                      'belongs to that study. Two records that follow the same method '
                      'say so by naming the same Protocol, which is what a shared '
                      'method is.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'source': 'https://doi.org/10.1787/9789264078536-en'})

    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ModelSystem"] = Field(default="ModelSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class AnimalModel(ModelSystem):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1371/journal.pbio.3000410']})

    species: OrganismTaxon = Field(default=..., description="""The species of the animal used in the model system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesEnum'}],
         'domain_of': ['AnimalModel', 'ExplantSystem', 'ModelDataSource']} })
    strain: Optional[OrganismTaxon] = Field(default=None, description="""The specific strain of the animal used in the model system. Deliberately unconstrained beyond the class: LinkML dynamic enums cannot filter by taxonomic rank, so any NCBITaxon-rooted enum would be indistinguishable from SpeciesEnum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AnimalModel']} })
    life_stage: Optional[LifeStage] = Field(default=None, description="""The developmental or life-cycle stage of the animal used in the model system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'LifeStageEnum'}],
         'domain_of': ['AnimalModel']} })
    age_value: Optional[QuantityValue] = Field(default=None, description="""Chronological age of the animal at the time of study, as a numeric value with a unit.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AnimalModel']} })
    environment: Optional[EnvironmentalExposure] = Field(default=None, description="""The environmental conditions under which the animal model is maintained.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AnimalModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["AnimalModel"] = Field(default="AnimalModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CellularSystem(ModelSystem):
    """
    Cell-based model systems that use living cells to model biological processes. Includes 2D cultures, 3D systems, air-liquid interface cultures, and co-cultures. Use this class directly when the source says the model is a cell culture and does not say in what format the cells are grown.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['MIACA (Minimum Information About a Cellular Assay) is a '
                      'reporting guideline for cellular assays. This class has not '
                      'been checked against it.',
                      'Concrete, as CellFreeSystem is, so that a cell-based model '
                      'whose culture format is not stated can be typed as what it is '
                      'known to be. Prefer a subclass whenever the format can be read '
                      'from the source. (namo#55)',
                      'The cells of a cellular system were isolated from their tissue, '
                      'or derived or expanded in culture. Tissue kept intact outside '
                      'the body is an ExplantSystem.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://miaca.sourceforge.net/']})

    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["CellularSystem"] = Field(default="CellularSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class TwoDCellCulture(CellularSystem):
    """
    Conventional monolayer cell cultures grown on flat surfaces. Simple but limited in physiological relevance.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    substrate_type: Optional[str] = Field(default=None, description="""Type of culture substrate (e.g., plastic, glass, coated surfaces)""", json_schema_extra = { "linkml_meta": {'domain_of': ['TwoDCellCulture']} })
    confluence_level: Optional[float] = Field(default=None, description="""Typical confluence level maintained (0.0-1.0)""", json_schema_extra = { "linkml_meta": {'domain_of': ['TwoDCellCulture']} })
    passage_protocol: Optional[str] = Field(default=None, description="""Standard passaging protocol and frequency""", json_schema_extra = { "linkml_meta": {'domain_of': ['TwoDCellCulture']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["TwoDCellCulture"] = Field(default="TwoDCellCulture", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ThreeDCellCulture(CellularSystem):
    """
    Three-dimensional cell culture systems including spheroids and organoids. More physiologically relevant with 3D architecture.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    three_d_architecture: Optional[ThreeDArchitectureEnum] = Field(default=None, description="""Type of 3D architecture (spheroid, organoid, scaffold-based, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    matrix_composition: Optional[str] = Field(default=None, description="""Composition of extracellular matrix or scaffold material""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    size_range: Optional[str] = Field(default=None, description="""Typical size range of 3D structures""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ThreeDCellCulture"] = Field(default="ThreeDCellCulture", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class AirLiquidInterfaceCulture(CellularSystem):
    """
    A cell culture grown on a permeable support, such as a membrane insert, with the apical surface of the cells exposed to air and their basal side in contact with culture medium. The cells may form a single layer, a pseudostratified epithelium or a multilayered tissue. The exposure to air lets airway cells differentiate, and lets aerosols, gases and particles reach the cells directly.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['ALI culture', 'air-lifted culture'],
         'comments': ['A class of its own, beside TwoDCellCulture and '
                      'ThreeDCellCulture, because the literature calls these cultures '
                      '2D, 2.5D and 3D, and what defines them is the exposure to air '
                      'rather than the number of dimensions. Use this class whichever '
                      'of those a source says. (namo#159)',
                      'Cells taken from an organoid and grown as a layer at an '
                      'air-liquid interface are this class. Organoids or pieces of '
                      'tissue embedded in a matrix, such as collagen, on an insert are '
                      'not, although that method is also called an air-liquid '
                      'interface culture: use Organoid, ThreeDCellCulture or '
                      'ExplantSystem, whichever fits.',
                      'A microfluidic device with an air-liquid interface is a '
                      'MicrophysiologicalSystem. Record the interface as AIR_LIQUID in '
                      'the interface_type of its microfluidic_design.',
                      'Not settled in namo#159: whether this class should also take '
                      'air-liquid interface cultures of two or more cell types '
                      'cultured together, which are CoCulture for now, and '
                      'reconstructed human epidermis and cornea-like epithelium, which '
                      'are ThreeDCellCulture for now. One cell source that '
                      'differentiates into several cell types, as airway basal cells '
                      'do, is not a co-culture.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1089/aivt.2017.0034',
                      'https://doi.org/10.1016/j.crtox.2020.08.002']})

    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["AirLiquidInterfaceCulture"] = Field(default="AirLiquidInterfaceCulture", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CoCulture(CellularSystem):
    """
    Co-culture systems combining multiple cell types to mimic microenvironments and cell-cell interactions.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    coculture_configuration: Optional[CocultureConfigurationEnum] = Field(default=None, description="""Configuration of co-culture (direct contact, transwell, conditioned media)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoCulture']} })
    cell_ratios: Optional[list[CellRatio]] = Field(default=None, description="""Ratios of different cell types in the co-culture""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoCulture']} })
    interaction_mechanisms: Optional[list[str]] = Field(default=None, description="""Mechanisms of cell-cell interaction (paracrine, direct contact, mechanical)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoCulture']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["CoCulture"] = Field(default="CoCulture", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Organoid(ThreeDCellCulture):
    """
    A 3D cell culture system that self-organizes to recapitulate key structural and functional aspects of an organ or tissue
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1038/s41592-021-01291-4']})

    organ_modeled: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The organ or tissue being modeled""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['Organoid', 'OrganOnChip']} })
    culture_system: Optional[str] = Field(default=None, description="""Culture system used (e.g., Matrigel dome, suspension culture, air-liquid interface)""", json_schema_extra = { "linkml_meta": {'domain_of': ['Organoid']} })
    three_d_architecture: Optional[ThreeDArchitectureEnum] = Field(default=None, description="""Type of 3D architecture (spheroid, organoid, scaffold-based, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    matrix_composition: Optional[str] = Field(default=None, description="""Composition of extracellular matrix or scaffold material""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    size_range: Optional[str] = Field(default=None, description="""Typical size range of 3D structures""", json_schema_extra = { "linkml_meta": {'domain_of': ['ThreeDCellCulture']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    differentiation_method: Optional[str] = Field(default=None, description="""Method used to differentiate the cells into the cell type or structure being modeled (e.g., directed differentiation protocol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_conditions: Optional[str] = Field(default=None, description="""Standard culture conditions and media used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Organoid"] = Field(default="Organoid", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class MicrophysiologicalSystem(ModelSystem):
    """
    Organ-/tissue-on-chip systems that integrate microfluidics, biomaterials, and living cells to replicate tissue-level physiology and dynamics.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'comments': ['ISO 22916:2022 sets interoperability requirements for the '
                      'dimensions, connections and initial classification of '
                      'microfluidic devices. This class has not been checked against '
                      'it.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.iso.org/standard/74157.html']})

    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    microfluidic_design: Optional[MicrofluidicDesign] = Field(default=None, description="""Detailed design specifications of the microfluidic device the system is built in or kept on. Shared by MicrophysiologicalSystem, which is built from cells in such a device, and ExplantSystem, for an explant held or perfused on one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem', 'ExplantSystem']} })
    mechanical_forces: Optional[MechanicalStimulation] = Field(default=None, description="""Mechanical forces applied to the model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    perfusion_system: Optional[str] = Field(default=None, description="""Description of perfusion and flow systems""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    sensor_integration: Optional[list[IntegratedSensorEnum]] = Field(default=None, description="""Sensors integrated for real-time monitoring""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MicrophysiologicalSystem"] = Field(default="MicrophysiologicalSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class OrganOnChip(MicrophysiologicalSystem):
    """
    A model system that simulates the physiological functions of an organ using a microfluidic device. Examples: Airway-on-chip, ...
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['ISO 10991:2023 is the ISO vocabulary for microfluidics. This '
                      'class has not been checked against it.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.iso.org/standard/82146.html']})

    organ_modeled: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The organ or anatomical structure being modeled (e.g., lung, airway, alveolus)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['Organoid', 'OrganOnChip']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    microfluidic_design: Optional[MicrofluidicDesign] = Field(default=None, description="""Detailed design specifications of the microfluidic device the system is built in or kept on. Shared by MicrophysiologicalSystem, which is built from cells in such a device, and ExplantSystem, for an explant held or perfused on one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem', 'ExplantSystem']} })
    mechanical_forces: Optional[MechanicalStimulation] = Field(default=None, description="""Mechanical forces applied to the model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    perfusion_system: Optional[str] = Field(default=None, description="""Description of perfusion and flow systems""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    sensor_integration: Optional[list[IntegratedSensorEnum]] = Field(default=None, description="""Sensors integrated for real-time monitoring""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["OrganOnChip"] = Field(default="OrganOnChip", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class TissueOnChip(MicrophysiologicalSystem):
    """
    Tissue-level microphysiological systems that model specific tissue functions and multi-cellular interactions.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['ISO 10991:2023 is the ISO vocabulary for microfluidics. This '
                      'class has not been checked against it.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.iso.org/standard/82146.html']})

    anatomical_structure_modeled: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The anatomical structure being modeled — a tissue, organ, or other multicellular structure.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['TissueOnChip']} })
    tissue_architecture: Optional[str] = Field(default=None, description="""Description of tissue-level architecture and organization""", json_schema_extra = { "linkml_meta": {'domain_of': ['TissueOnChip']} })
    barrier_functions: Optional[list[str]] = Field(default=None, description="""Tissue barrier functions modeled (epithelial, endothelial, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['TissueOnChip']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types present in the model system, as Cell Ontology terms. Always list every cell type here, whatever else the record holds: cell_types says what cells the model has, and is what a query by cell type reads. cell_populations is added only when those cells came from more than one source or tissue, and says which came from where; it repeats each cell type with its origin rather than replacing this list.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    cell_populations: Optional[list[CellPopulation]] = Field(default=None, description="""The model's cells grouped by cell type and origin: one population for each cell type from each source or tissue, so that healthy and diseased fibroblasts from the same patient are two populations. Give it when the model's cells came from more than one source or tissue and the record has to say which came from where: tumour cells from tumour tissue and T cells from blood, say. When it is given, every cell type in cell_types has a population. A model whose cells all came from one source does not need it. (namo#24)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    passage_range: Optional[str] = Field(default=None, description="""Recommended passage number range for experimental use. A fact about the cells, whatever format they are grown in: it applies to a cell line in a monolayer, a spheroid, a co-culture or on a chip. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    authentication_method: Optional[str] = Field(default=None, description="""Method used to authenticate the cells (e.g., STR profiling, mycoplasma testing). Like passage_range, it applies in any culture format. (namo#32)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem']} })
    microfluidic_design: Optional[MicrofluidicDesign] = Field(default=None, description="""Detailed design specifications of the microfluidic device the system is built in or kept on. Shared by MicrophysiologicalSystem, which is built from cells in such a device, and ExplantSystem, for an explant held or perfused on one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem', 'ExplantSystem']} })
    mechanical_forces: Optional[MechanicalStimulation] = Field(default=None, description="""Mechanical forces applied to the model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    perfusion_system: Optional[str] = Field(default=None, description="""Description of perfusion and flow systems""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    sensor_integration: Optional[list[IntegratedSensorEnum]] = Field(default=None, description="""Sensors integrated for real-time monitoring""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["TissueOnChip"] = Field(default="TissueOnChip", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CellFreeSystem(ModelSystem):
    """
    A test system with no intact cells present during the measurement: a reaction between the test substance and defined chemical or biological components, such as synthetic peptides, a purified or recombinant protein, a subcellular fraction, simulated physiological fluids or an artificial membrane. Includes the methods OECD calls in chemico, and biochemical reconstitution assays that have nothing to do with a test guideline. Use this class directly for a cell-free system that none of its subclasses fits, or when the source says only that a method is in chemico. Because there are no cells, there is no metabolism, transport or cellular context unless they are added to the system, so a negative result can mean the system cannot host the mechanism rather than that the mechanism is absent; record this in the record's limitations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['in chemico system', 'in chemico method', 'acellular system'],
         'comments': ['Named for what the system is made of, as CellularSystem is, '
                      'rather than for the regulatory category.',
                      'A single cell-free test system, not a battery of assays nor a '
                      'defined approach that integrates several methods under a fixed '
                      'interpretation rule. How those are recorded is open in namo#77; '
                      'do not type them here.',
                      'In a cell-free system the measurement is part of the model '
                      'rather than a separate readout on it (unlike CellularSystem and '
                      'AnimalModel), so readout_method and reaction_conditions sit on '
                      'the model. This is the position namo#77 records for cell-free '
                      'and in silico models.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    test_system_components: Optional[list[str]] = Field(default=None, description="""The defined components the test system is built from, e.g. a cysteine-containing synthetic peptide, recombinant human thyroperoxidase, simulated gastric fluid with pepsin, or a hexadecane artificial membrane.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    reaction_conditions: Optional[str] = Field(default=None, description="""Conditions under which the test substance meets the system, such as buffer, pH, temperature, test substance concentration, solvent and incubation time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    readout_method: Optional[str] = Field(default=None, description="""How the result is measured, e.g. HPLC-UV quantification of the remaining peptide, fluorescence of an enzyme product, or LC-MS of the acceptor compartment. Free text for now; a structured representation of what a model measures is being worked out in namo#59.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    metabolic_activation_system: Optional[str] = Field(default=None, description="""Exogenous metabolic activation added to the system, such as liver S9 fraction or a peroxidase. Leave empty if there is none. Without one, a cell-free system cannot detect substances that act only after bioactivation, such as pro-haptens.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["CellFreeSystem"] = Field(default="CellFreeSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class BiochemicalAssay(CellFreeSystem):
    """
    A cell-free assay that measures how a test substance interacts with a defined biological molecule: the activity or ligand binding of a purified or recombinant enzyme, receptor, transporter or binding protein, or of a subcellular fraction such as a tissue membrane preparation or microsomes that carries one, or the substance's reaction with a synthetic peptide (see PeptideReactivityAssay). Most of ToxCast's cell-free assays are of this kind, as are purified-protein and reconstitution experiments in mechanistic studies of disease.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'narrow_mappings': ['BAO:0000217', 'BAO:0000366']})

    test_system_components: Optional[list[str]] = Field(default=None, description="""The defined components the test system is built from, e.g. a cysteine-containing synthetic peptide, recombinant human thyroperoxidase, simulated gastric fluid with pepsin, or a hexadecane artificial membrane.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    reaction_conditions: Optional[str] = Field(default=None, description="""Conditions under which the test substance meets the system, such as buffer, pH, temperature, test substance concentration, solvent and incubation time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    readout_method: Optional[str] = Field(default=None, description="""How the result is measured, e.g. HPLC-UV quantification of the remaining peptide, fluorescence of an enzyme product, or LC-MS of the acceptor compartment. Free text for now; a structured representation of what a model measures is being worked out in namo#59.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    metabolic_activation_system: Optional[str] = Field(default=None, description="""Exogenous metabolic activation added to the system, such as liver S9 fraction or a peroxidase. Leave empty if there is none. Without one, a cell-free system cannot detect substances that act only after bioactivation, such as pro-haptens.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["BiochemicalAssay"] = Field(default="BiochemicalAssay", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PeptideReactivityAssay(BiochemicalAssay):
    """
    A biochemical assay whose target is a synthetic peptide or amino acid derivative standing in for the nucleophilic residues of proteins, typically cysteine and lysine. It measures how much a test substance reacts with the peptide, read as depletion of the peptide: covalent binding to protein, the molecular initiating event of skin sensitization (AOP 40). The DPRA, kinetic DPRA and ADRA of OECD Test Guideline 442C are examples.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1787/9789264229709-en']})

    test_system_components: Optional[list[str]] = Field(default=None, description="""The defined components the test system is built from, e.g. a cysteine-containing synthetic peptide, recombinant human thyroperoxidase, simulated gastric fluid with pepsin, or a hexadecane artificial membrane.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    reaction_conditions: Optional[str] = Field(default=None, description="""Conditions under which the test substance meets the system, such as buffer, pH, temperature, test substance concentration, solvent and incubation time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    readout_method: Optional[str] = Field(default=None, description="""How the result is measured, e.g. HPLC-UV quantification of the remaining peptide, fluorescence of an enzyme product, or LC-MS of the acceptor compartment. Free text for now; a structured representation of what a model measures is being worked out in namo#59.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    metabolic_activation_system: Optional[str] = Field(default=None, description="""Exogenous metabolic activation added to the system, such as liver S9 fraction or a peroxidase. Leave empty if there is none. Without one, a cell-free system cannot detect substances that act only after bioactivation, such as pro-haptens.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PeptideReactivityAssay"] = Field(default="PeptideReactivityAssay", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class SimulatedFluidSystem(CellFreeSystem):
    """
    A system that exposes a test substance to simulated physiological fluids, such as saliva, gastric, intestinal, lung lining or lysosomal fluid, statically or in a dynamic, multi-compartment apparatus, to measure what happens to the substance: its digestion, dissolution, biotransformation or stability. Used for food, nanomaterials and oral or inhaled exposures. Some dynamic gastrointestinal simulators add a colon compartment inoculated with faecal microbiota; they are recorded here as well, since the host is represented only by fluids and conditions, and the microbial community belongs in the record's description and test_system_components.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'related_mappings': ['BAO:0010104']})

    test_system_components: Optional[list[str]] = Field(default=None, description="""The defined components the test system is built from, e.g. a cysteine-containing synthetic peptide, recombinant human thyroperoxidase, simulated gastric fluid with pepsin, or a hexadecane artificial membrane.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    reaction_conditions: Optional[str] = Field(default=None, description="""Conditions under which the test substance meets the system, such as buffer, pH, temperature, test substance concentration, solvent and incubation time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    readout_method: Optional[str] = Field(default=None, description="""How the result is measured, e.g. HPLC-UV quantification of the remaining peptide, fluorescence of an enzyme product, or LC-MS of the acceptor compartment. Free text for now; a structured representation of what a model measures is being worked out in namo#59.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    metabolic_activation_system: Optional[str] = Field(default=None, description="""Exogenous metabolic activation added to the system, such as liver S9 fraction or a peroxidase. Leave empty if there is none. Without one, a cell-free system cannot detect substances that act only after bioactivation, such as pro-haptens.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["SimulatedFluidSystem"] = Field(default="SimulatedFluidSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PhysicochemicalAssay(CellFreeSystem):
    """
    A cell-free assay that measures a physical or chemical property of the test substance itself, such as water solubility, octanol-water partition, passive permeability across an artificial membrane, or photoreactivity. The result describes the substance, not a biological response, and feeds exposure, kinetic or read-across models.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['BAO:0000100'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    test_system_components: Optional[list[str]] = Field(default=None, description="""The defined components the test system is built from, e.g. a cysteine-containing synthetic peptide, recombinant human thyroperoxidase, simulated gastric fluid with pepsin, or a hexadecane artificial membrane.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    reaction_conditions: Optional[str] = Field(default=None, description="""Conditions under which the test substance meets the system, such as buffer, pH, temperature, test substance concentration, solvent and incubation time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    readout_method: Optional[str] = Field(default=None, description="""How the result is measured, e.g. HPLC-UV quantification of the remaining peptide, fluorescence of an enzyme product, or LC-MS of the acceptor compartment. Free text for now; a structured representation of what a model measures is being worked out in namo#59.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    metabolic_activation_system: Optional[str] = Field(default=None, description="""Exogenous metabolic activation added to the system, such as liver S9 fraction or a peroxidase. Leave empty if there is none. Without one, a cell-free system cannot detect substances that act only after bioactivation, such as pro-haptens.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellFreeSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PhysicochemicalAssay"] = Field(default="PhysicochemicalAssay", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ExplantSystem(ModelSystem):
    """
    Tissue or an organ, or a piece of one, removed from an organism and kept alive outside it with its native architecture intact: its cells stay in the arrangement they had in the body, and were never dissociated and re-assembled. Includes precision-cut tissue slices, excised tissue such as cornea or skin, whole isolated organs, and organs kept by machine perfusion. Includes the methods usually called ex vivo. Use this class directly for an explant that its subclass does not fit, or when the source says only that a method is ex vivo and the system is intact tissue.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['ex vivo system',
                     'ex vivo model',
                     'tissue explant',
                     'organ culture'],
         'comments': ['Named for what the system is made of, as CellularSystem and '
                      'CellFreeSystem are, rather than for the method kind. What '
                      'separates an explant from a cellular system is that the '
                      "tissue's own architecture is kept. Cells isolated from tissue "
                      'and then cultured are a CellularSystem, however fresh the '
                      'tissue, and so are cells that grow out of an explant onto a '
                      'culture surface.',
                      'A source\'s filing a method under "ex vivo" does not decide its '
                      'class. An organoid grown from tissue-derived stem cells is an '
                      'Organoid, and whole blood or blood cells cultured as they were '
                      'drawn are a CellularSystem, although both are often called ex '
                      'vivo. A decellularized tissue scaffold has no living tissue and '
                      'is not an explant: it is the matrix of whatever culture is '
                      'seeded onto it.',
                      'An explant held or perfused on a microfluidic device is still '
                      'an ExplantSystem: the device is how the tissue is kept, and the '
                      'system is still the tissue. Describe the device in '
                      'microfluidic_design. A MicrophysiologicalSystem is built from '
                      'cells, so its classes have cell_source and no tissue_of_origin '
                      'or species.',
                      'An explant has cell_types and no cell_source. Its cells can be '
                      'named, but none of them were isolated, expanded, reprogrammed '
                      'or immortalized, which is all CellSourceEnum describes; the '
                      'tissue itself was taken. Where it was taken from is in '
                      'tissue_of_origin and species, and whether it was healthy in '
                      'donor_tissue_state and donor_disease.',
                      'Whether an explant involves the use of an animal depends on '
                      'where the tissue came from: an animal killed for the purpose, '
                      'an animal slaughtered for food, as in the isolated chicken eye '
                      'and bovine cornea tests of OECD Test Guidelines 438 and 437, or '
                      'human tissue from surgery or donation. species and preparation '
                      'record that; the class does not.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'related_mappings': ['BAO:0000221', 'NCIT:C16941', 'NCIT:C70676'],
         'slot_usage': {'cell_types': {'description': 'The cell types the source '
                                                      'reports in the explant, as Cell '
                                                      'Ontology terms: those it '
                                                      'identifies, measures or studies '
                                                      'there. An explant keeps every '
                                                      'cell type of its tissue, and a '
                                                      'record is not expected to list '
                                                      'them all; tissue_of_origin says '
                                                      'which tissue it is. This is '
                                                      'what a query by cell type '
                                                      'reads, so list the cell types '
                                                      'the explant is used to study.',
                                       'name': 'cell_types'}}})

    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types the source reports in the explant, as Cell Ontology terms: those it identifies, measures or studies there. An explant keeps every cell type of its tissue, and a record is not expected to list them all; tissue_of_origin says which tissue it is. This is what a query by cell type reads, so list the cell types the explant is used to study.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    microfluidic_design: Optional[MicrofluidicDesign] = Field(default=None, description="""Detailed design specifications of the microfluidic device the system is built in or kept on. Shared by MicrophysiologicalSystem, which is built from cells in such a device, and ExplantSystem, for an explant held or perfused on one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem', 'ExplantSystem']} })
    tissue_of_origin: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The tissue or organ the explant is, as an UBERON term: lung for a precision-cut lung slice, cornea for an excised cornea. It is the tissue itself, not something the explant is built to resemble, which is why this is not organ_modeled.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['ExplantSystem']} })
    species: Optional[OrganismTaxon] = Field(default=None, description="""The species the tissue was taken from.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesEnum'}],
         'domain_of': ['AnimalModel', 'ExplantSystem', 'ModelDataSource']} })
    preparation: Optional[str] = Field(default=None, description="""How the tissue was obtained and prepared: where it came from, such as surgical resection, organ donation, an abattoir or an animal killed for the purpose, and what was done to it, such as dissection, slicing or cannulation for perfusion.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    maintenance_conditions: Optional[str] = Field(default=None, description="""How the explant is kept alive: medium or perfusate, temperature, oxygenation, and whether it is submerged, at an air-liquid interface or perfused.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    viability_duration: Optional[QuantityValue] = Field(default=None, description="""How long the explant stays viable and usable under these conditions, as a numeric value with a unit. An explant cannot be expanded or passaged, so this bounds what can be done with it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ExplantSystem"] = Field(default="ExplantSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PrecisionCutTissueSlice(ExplantSystem):
    """
    An explant cut from fresh tissue as slices of uniform, reproducible thickness, usually with a vibrating-blade or rotary tissue slicer, so that every slice keeps the tissue's cell types and architecture and many slices can be taken from one organ. Precision-cut lung slices (PCLS) and precision-cut liver, kidney and intestinal slices are examples.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['precision-cut slice', 'PCTS'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    slice_thickness: Optional[QuantityValue] = Field(default=None, description="""The thickness the slices are cut to, as a numeric value with a unit.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PrecisionCutTissueSlice']} })
    cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell types the source reports in the explant, as Cell Ontology terms: those it identifies, measures or studies there. An explant keeps every cell type of its tissue, and a record is not expected to list them all; tissue_of_origin says which tissue it is. This is what a query by cell type reads, so list the cell types the explant is used to study.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'ExplantSystem']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    microfluidic_design: Optional[MicrofluidicDesign] = Field(default=None, description="""Detailed design specifications of the microfluidic device the system is built in or kept on. Shared by MicrophysiologicalSystem, which is built from cells in such a device, and ExplantSystem, for an explant held or perfused on one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrophysiologicalSystem', 'ExplantSystem']} })
    tissue_of_origin: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The tissue or organ the explant is, as an UBERON term: lung for a precision-cut lung slice, cornea for an excised cornea. It is the tissue itself, not something the explant is built to resemble, which is why this is not organ_modeled.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['ExplantSystem']} })
    species: Optional[OrganismTaxon] = Field(default=None, description="""The species the tissue was taken from.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesEnum'}],
         'domain_of': ['AnimalModel', 'ExplantSystem', 'ModelDataSource']} })
    preparation: Optional[str] = Field(default=None, description="""How the tissue was obtained and prepared: where it came from, such as surgical resection, organ donation, an abattoir or an animal killed for the purpose, and what was done to it, such as dissection, slicing or cannulation for perfusion.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    maintenance_conditions: Optional[str] = Field(default=None, description="""How the explant is kept alive: medium or perfusate, temperature, oxygenation, and whether it is submerged, at an air-liquid interface or perfused.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    viability_duration: Optional[QuantityValue] = Field(default=None, description="""How long the explant stays viable and usable under these conditions, as a numeric value with a unit. An explant cannot be expanded or passaged, so this bounds what can be done with it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExplantSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PrecisionCutTissueSlice"] = Field(default="PrecisionCutTissueSlice", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class InSilicoModel(ModelSystem):
    """
    Computational models that simulate biological processes without physical biological components. Use this class directly for a computational model that none of its subclasses fits, or when the source says only that a method is in silico.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Concrete, as CellFreeSystem is, so that a computational model '
                      'whose kind is not stated, or has no class yet, can be typed as '
                      'what it is known to be. Prefer a subclass whenever one fits. '
                      '(namo#55)'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["InSilicoModel"] = Field(default="InSilicoModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class QSARModel(InSilicoModel):
    """
    Quantitative Structure-Activity Relationship models that predict chemical/biological activity from molecular structure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1039/d0cs00098a': {'description': 'QSAR '
                                                                                    'models '
                                                                                    'are '
                                                                                    'developed '
                                                                                    'by '
                                                                                    'establishing '
                                                                                    'empirical, '
                                                                                    'linear '
                                                                                    'or '
                                                                                    'non-linear '
                                                                                    'relationships '
                                                                                    'between '
                                                                                    'values '
                                                                                    'of '
                                                                                    'chemical '
                                                                                    'descriptors '
                                                                                    'computed '
                                                                                    'from '
                                                                                    'molecular '
                                                                                    'structure '
                                                                                    'and '
                                                                                    'experimentally '
                                                                                    'measured '
                                                                                    'properties '
                                                                                    'or '
                                                                                    'bioactivities '
                                                                                    'of '
                                                                                    'those '
                                                                                    'molecules, '
                                                                                    'followed '
                                                                                    'by '
                                                                                    'application '
                                                                                    'of '
                                                                                    'these '
                                                                                    'models '
                                                                                    'to '
                                                                                    'predict '
                                                                                    'or '
                                                                                    'design '
                                                                                    'novel '
                                                                                    'chemicals '
                                                                                    'with '
                                                                                    'desired '
                                                                                    'properties.',
                                                                     'source': 'https://doi.org/10.1039/d0cs00098a'},
                              'https://doi.org/10.14573/altex.1710141': {'description': 'The '
                                                                                        'term '
                                                                                        '“quantitative '
                                                                                        'structure '
                                                                                        'activity '
                                                                                        'relationship” '
                                                                                        '(QSAR) '
                                                                                        'is '
                                                                                        'used '
                                                                                        'to '
                                                                                        'describe '
                                                                                        'quantitative '
                                                                                        'relationships '
                                                                                        'between '
                                                                                        'chemical '
                                                                                        'structures '
                                                                                        'and '
                                                                                        'properties.',
                                                                         'source': 'https://doi.org/10.14573/altex.1710141'}},
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    molecular_descriptors: Optional[list[str]] = Field(default=None, description="""Types of molecular descriptors used (topological, electronic, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['QSARModel']} })
    activity_endpoint: Optional[str] = Field(default=None, description="""Biological activity or property being predicted""", json_schema_extra = { "linkml_meta": {'domain_of': ['QSARModel']} })
    training_dataset_size: Optional[int] = Field(default=None, description="""Number of compounds in training dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['QSARModel']} })
    model_performance: Optional[ModelPerformance] = Field(default=None, description="""Statistical performance metrics of the model""", json_schema_extra = { "linkml_meta": {'domain_of': ['QSARModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["QSARModel"] = Field(default="QSARModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class MolecularModel(InSilicoModel):
    """
    Structure-based in silico model of a specific biomolecule and its interactions, built from a three-dimensional molecular structure rather than from a statistical structure-activity relationship over a compound set. Covers comparative/homology modelling, molecular docking, and molecular dynamics. Distinct from QSARModel, which predicts activity from molecular descriptors with no explicit 3D structure, and from MLModel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    molecular_target: Optional[str] = Field(default=None, description="""The biomolecule whose three-dimensional structure is modelled, e.g. an enzyme or receptor. Name the gene or protein where one applies.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularModel']} })
    modeling_approach: Optional[list[str]] = Field(default=None, description="""The structure-based technique(s) used, e.g. homology modelling, molecular docking, molecular dynamics.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularModel']} })
    structural_sources: Optional[list[str]] = Field(default=None, description="""The experimental or predicted three-dimensional structures the model is built on, e.g. a PDB entry or an AlphaFold model.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularModel']} })
    sequence_variants: Optional[list[str]] = Field(default=None, description="""Sequence variants of the target whose structures the model screens, e.g. reported single nucleotide variants of the target gene.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MolecularModel"] = Field(default="MolecularModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PBPKModel(InSilicoModel):
    """
    A physiologically based pharmacokinetic model: a model, usually a system of ordinary differential equations, whose compartments correspond to organs or tissues of the body and whose parameters come from known physiology, used to simulate the absorption, distribution, metabolism and excretion of a substance. The substance may be a drug or any other chemical, such as an industrial chemical, pesticide or cosmetic ingredient.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1038/psp.2013.41': {'description': 'PBPK '
                                                                                     'models '
                                                                                     'are '
                                                                                     'constructed '
                                                                                     'using '
                                                                                     'a '
                                                                                     'series '
                                                                                     'of '
                                                                                     'differential '
                                                                                     'equations '
                                                                                     'that '
                                                                                     'are '
                                                                                     'parameterized '
                                                                                     'with '
                                                                                     'known '
                                                                                     'physiological '
                                                                                     'variables '
                                                                                     'and '
                                                                                     'represent '
                                                                                     'a '
                                                                                     'quantitative '
                                                                                     'mechanistic '
                                                                                     'framework '
                                                                                     'by '
                                                                                     'which '
                                                                                     'the '
                                                                                     'absorption, '
                                                                                     'distribution, '
                                                                                     'metabolism, '
                                                                                     'and '
                                                                                     'excretion '
                                                                                     '(ADME) '
                                                                                     'of '
                                                                                     'new '
                                                                                     'drugs '
                                                                                     'can '
                                                                                     'be '
                                                                                     'described.',
                                                                      'source': 'https://doi.org/10.1038/psp.2013.41'},
                              'https://doi.org/10.1787/d0de241f-en': {'description': 'PBK '
                                                                                     'models '
                                                                                     'are '
                                                                                     'a '
                                                                                     'mathematical '
                                                                                     'representation '
                                                                                     '(based '
                                                                                     'on '
                                                                                     'ordinary '
                                                                                     'differential '
                                                                                     'equations) '
                                                                                     'of '
                                                                                     'biological '
                                                                                     'processes '
                                                                                     'in '
                                                                                     'the '
                                                                                     'body.',
                                                                      'source': 'https://doi.org/10.1787/d0de241f-en'}},
         'comments': ['A model whose compartments are not anatomical, chosen to fit a '
                      'concentration time course, is a CompartmentalPKModel. Whether '
                      'both are kinds of KineticModel is monarch-initiative/namo#69.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'structured_aliases': [{'literal_form': 'physiologically based kinetic model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'PBK model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'physiologically based toxicokinetic '
                                                 'model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'PBTK model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'physiologically based biokinetic '
                                                 'model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'PBBK model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.1787/d0de241f-en'},
                                {'literal_form': 'digital twin',
                                 'predicate': 'RELATED_SYNONYM',
                                 'source': 'https://doi.org/10.3389/fphar.2025.1528748'}]})

    compartments: Optional[list[PBPKCompartment]] = Field(default=None, description="""Physiological compartments included in the model""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKModel']} })
    species_modeled: Optional[OrganismTaxon] = Field(default=None, description="""Species for which the model is designed""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKModel']} })
    drug_properties: Optional[DrugProperties] = Field(default=None, description="""Physicochemical and pharmacological properties modeled""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKModel']} })
    elimination_pathways: Optional[list[str]] = Field(default=None, description="""Drug elimination and metabolism pathways included""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PBPKModel"] = Field(default="PBPKModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class DigitalTwin(InSilicoModel):
    """
    A computational model of one individual, such as one patient or one patient's organ, that is built or updated from that individual's own data, so that it represents that individual rather than a typical member of a population. It may combine mechanistic and statistical models. Continuous or real-time updating is common but not required.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1093/eurheartj/ehaa159': {'description': 'In '
                                                                                           'health '
                                                                                           'care, '
                                                                                           'the '
                                                                                           '‘digital '
                                                                                           'twin’ '
                                                                                           'denotes '
                                                                                           'the '
                                                                                           'vision '
                                                                                           'of '
                                                                                           'a '
                                                                                           'comprehensive, '
                                                                                           'virtual '
                                                                                           'tool '
                                                                                           'that '
                                                                                           'integrates '
                                                                                           'coherently '
                                                                                           'and '
                                                                                           'dynamically '
                                                                                           'the '
                                                                                           'clinical '
                                                                                           'data '
                                                                                           'acquired '
                                                                                           'over '
                                                                                           'time '
                                                                                           'for '
                                                                                           'an '
                                                                                           'individual '
                                                                                           'using '
                                                                                           'mechanistic '
                                                                                           'and '
                                                                                           'statistical '
                                                                                           'models.',
                                                                            'source': 'https://doi.org/10.1093/eurheartj/ehaa159'}},
         'comments': ['Every twin_scope value is one individual, or a part or aspect '
                      'of one. There is no value for a population, which this '
                      'definition excludes.',
                      'Some papers call a model of one in vitro system a digital twin, '
                      'such as the model of a gut-liver-placenta microphysiological '
                      "system fitted to that system's own measurements in "
                      'https://doi.org/10.3389/fphar.2025.1528748. This definition '
                      'follows the usual meaning, one individual, and excludes it; the '
                      'invalid example DigitalTwin-in-vitro-system.yaml records the '
                      'case. Revisit the definition if that use becomes common.',
                      'Papers also call a model of a typical patient or population a '
                      'digital twin, such as the whole-body PBPK model of pregnancy in '
                      'https://doi.org/10.3389/fphar.2025.1528748. Record such a model '
                      'as the kind of model it is; PBPKModel lists "digital twin" as a '
                      'related synonym.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    twin_scope: Optional[DigitalTwinScopeEnum] = Field(default=None, description="""What part or aspect of one individual the digital twin represents (one organ, the whole patient, a pathway, or disease progression)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DigitalTwin']} })
    real_time_data_sources: Optional[list[str]] = Field(default=None, description="""Sources of real-time data for model updating""", json_schema_extra = { "linkml_meta": {'domain_of': ['DigitalTwin']} })
    personalization_parameters: Optional[list[str]] = Field(default=None, description="""Parameters used for personalization (genetic, phenotypic, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DigitalTwin']} })
    update_frequency: Optional[str] = Field(default=None, description="""Frequency of model updates based on new data""", json_schema_extra = { "linkml_meta": {'domain_of': ['DigitalTwin']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["DigitalTwin"] = Field(default="DigitalTwin", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class MLModel(InSilicoModel):
    """
    Machine Learning and AI-based models for prediction, mechanism inference, and hypothesis generation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    ml_algorithm: Optional[MLAlgorithmEnum] = Field(default=None, description="""Type of machine learning algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['MLModel']} })
    feature_types: Optional[list[FeatureTypeEnum]] = Field(default=None, description="""Types of features used (molecular, phenotypic, imaging, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['MLModel']} })
    training_data_size: Optional[int] = Field(default=None, description="""Size of training dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MLModel']} })
    model_interpretability: Optional[InterpretabilityLevelEnum] = Field(default=None, description="""Level of model interpretability (black box, interpretable, explainable)""", json_schema_extra = { "linkml_meta": {'domain_of': ['MLModel']} })
    cross_validation: Optional[CrossValidation] = Field(default=None, description="""Cross-validation strategy and results""", json_schema_extra = { "linkml_meta": {'domain_of': ['MLModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MLModel"] = Field(default="MLModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class KineticModel(InSilicoModel):
    """
    A mechanistic model whose state variables, such as concentrations, cell counts or membrane potentials, change over time according to rate equations. Usually a system of ordinary differential equations, but stochastic kinetic formulations are included. Examples: a model of calcium homeostasis and bone remodelling, a human ventricular action potential model, a within-host viral dynamics model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ["Corresponds to KINETIC in DisMech's ComputationalModelTypeEnum.",
                      'A kinetic model that simulates the absorption, distribution, '
                      'metabolism and excretion of a substance across body '
                      'compartments is a PBPKModel. A kinetic model of a metabolic '
                      'pathway is a KineticModel; a constraint-based model of a '
                      'metabolic network, which has no rate equations, is a '
                      'MetabolicModel.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'narrow_mappings': ['MAMO:0000046', 'MAMO:0000047'],
         'see_also': ['https://doi.org/10.15252/msb.20199110',
                      'https://doi.org/10.1038/nbt1156']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["KineticModel"] = Field(default="KineticModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class LogicalModel(InSilicoModel):
    """
    A network model in which each component takes one of a small number of discrete activity levels, and is updated by logical rules over the levels of its regulators. Boolean models, where each component is on or off, are the commonest kind; multi-valued and probabilistic Boolean models are included. Often derived from a molecular interaction map and exchanged as SBML-qual.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.3389/fgene.2016.00094': {'description': 'Briefly, '
                                                                                          'in '
                                                                                          'a '
                                                                                          'logical '
                                                                                          'model, '
                                                                                          'each '
                                                                                          'component '
                                                                                          'is '
                                                                                          'associated '
                                                                                          'with '
                                                                                          'a '
                                                                                          'discrete '
                                                                                          'variable, '
                                                                                          'which '
                                                                                          'is '
                                                                                          'a '
                                                                                          'logical '
                                                                                          '(often '
                                                                                          'Boolean '
                                                                                          'i.e., '
                                                                                          'binary) '
                                                                                          'abstraction '
                                                                                          'of '
                                                                                          'its '
                                                                                          'level '
                                                                                          'of '
                                                                                          'activity '
                                                                                          '(or '
                                                                                          'concentration).',
                                                                           'source': 'https://doi.org/10.3389/fgene.2016.00094'}},
         'close_mappings': ['MAMO:0000030'],
         'comments': ["Corresponds to BOOLEAN_NETWORK in DisMech's "
                      'ComputationalModelTypeEnum.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'narrow_mappings': ['MAMO:0000053'],
         'see_also': ['https://doi.org/10.1186/1752-0509-7-135',
                      'https://doi.org/10.1093/bioinformatics/btv013']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["LogicalModel"] = Field(default="LogicalModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class AgentBasedModel(InSilicoModel):
    """
    A model that simulates individual agents, usually cells, each following its own rules for behaviours such as division, migration, death and signalling, so that tissue-level behaviour emerges from their interactions. Often spatial and stochastic. Examples: a model of skeletal muscle regeneration after injury, a model of tumour cells and immune cells in a tumour microenvironment.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.12703/P6-39': {'description': 'Individual-based '
                                                                                'models '
                                                                                'simulate '
                                                                                'populations '
                                                                                'and '
                                                                                'communities '
                                                                                'by '
                                                                                'following '
                                                                                'individuals '
                                                                                'and '
                                                                                'their '
                                                                                'properties.',
                                                                 'source': 'https://doi.org/10.12703/P6-39'},
                              'https://doi.org/10.1371/journal.pcbi.1014801': {'description': 'Agent-based '
                                                                                              'models '
                                                                                              '(ABMs) '
                                                                                              'are '
                                                                                              'a '
                                                                                              'bottom-up '
                                                                                              'computational '
                                                                                              'framework '
                                                                                              'for '
                                                                                              'investigating '
                                                                                              'the '
                                                                                              'emergent '
                                                                                              'behavior '
                                                                                              'of '
                                                                                              'cell '
                                                                                              'populations '
                                                                                              'that '
                                                                                              'can '
                                                                                              'arise '
                                                                                              'from '
                                                                                              'rules '
                                                                                              'defining '
                                                                                              'the '
                                                                                              'interactions '
                                                                                              'between '
                                                                                              'individual '
                                                                                              'neighboring '
                                                                                              'cells',
                                                                               'source': 'https://doi.org/10.1371/journal.pcbi.1014801'}},
         'comments': ["Corresponds to AGENT_BASED in DisMech's "
                      'ComputationalModelTypeEnum.'],
         'exact_mappings': ['MAMO:0000024'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.18564/jasss.4259'],
         'structured_aliases': [{'literal_form': 'individual-based model',
                                 'predicate': 'EXACT_SYNONYM',
                                 'source': 'https://doi.org/10.18564/jasss.4259'}]})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["AgentBasedModel"] = Field(default="AgentBasedModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class BiomechanicalModel(InSilicoModel):
    """
    A model of the mechanical behaviour of a tissue, organ, body region or whole body: how it deforms, carries load or moves when forces act on it. Includes continuum models, usually solved by the finite element method on a mesh of the anatomy, and multibody musculoskeletal models of rigid segments driven by muscles. Its outputs are mechanical quantities such as stress, strain, joint forces or motion. Examples: a three-dimensional computational model of the human head that predicts where brain tissue strain is highest during an impact; a musculoskeletal model that simulates walking.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.3390/bioengineering7020048': {'description': 'The '
                                                                                               'biomechanical '
                                                                                               'model '
                                                                                               'of '
                                                                                               'a '
                                                                                               'biological '
                                                                                               'structure '
                                                                                               'aims '
                                                                                               'at '
                                                                                               'describing '
                                                                                               'its '
                                                                                               'mechanical '
                                                                                               'behavior, '
                                                                                               'as '
                                                                                               'the '
                                                                                               'deformation '
                                                                                               'of '
                                                                                               'the '
                                                                                               'structure '
                                                                                               'when '
                                                                                               'mechanical '
                                                                                               'loads '
                                                                                               'act '
                                                                                               'on '
                                                                                               'the '
                                                                                               'structure '
                                                                                               'itself',
                                                                                'source': 'https://doi.org/10.3390/bioengineering7020048'}},
         'comments': ["Corresponds to BIOMECHANICAL in DisMech's "
                      'ComputationalModelTypeEnum.',
                      'Its outputs are mechanical, so a claim that the model predicts '
                      'a cellular or tissue injury rests on a threshold or correlation '
                      'linking that mechanical quantity to the injury.',
                      'A model of fluid flow in the body, such as blood flow or '
                      'airflow, is a ComputationalFluidDynamicsModel.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'related_mappings': ['MAMO:0000034'],
         'see_also': ['https://doi.org/10.1016/j.jbiomech.2011.11.038',
                      'https://doi.org/10.1371/journal.pcbi.1006223']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["BiomechanicalModel"] = Field(default="BiomechanicalModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class RuleBasedModel(KineticModel):
    """
    A kinetic model of a biochemical reaction network written as rules rather than as a list of reactions. Each rule describes a class of interactions or modifications involving sites on molecules, so the species and reactions the rules imply need not be enumerated by hand. It can be simulated deterministically or stochastically, with or without first generating the full reaction network. Usually written in BioNetGen language or Kappa. Example: a model of early T-cell receptor signalling that follows the phosphorylation of individual sites.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1002/wsbm.1245': {'description': 'A '
                                                                                   'rule-based '
                                                                                   'model '
                                                                                   'comprises '
                                                                                   'a '
                                                                                   'set '
                                                                                   'of '
                                                                                   'rules, '
                                                                                   'which '
                                                                                   'can '
                                                                                   'be '
                                                                                   'processed '
                                                                                   'by '
                                                                                   'general-purpose '
                                                                                   'simulation '
                                                                                   'and '
                                                                                   'analysis '
                                                                                   'tools '
                                                                                   'to '
                                                                                   'achieve '
                                                                                   'different '
                                                                                   'objectives '
                                                                                   '(e.g., '
                                                                                   'to '
                                                                                   'perform '
                                                                                   'either '
                                                                                   'a '
                                                                                   'deterministic '
                                                                                   'or '
                                                                                   'stochastic '
                                                                                   'simulation).',
                                                                    'source': 'https://doi.org/10.1002/wsbm.1245'},
                              'https://doi.org/10.1186/2191-0855-1-45': {'description': 'In '
                                                                                        'rule-based '
                                                                                        'formalisms '
                                                                                        'the '
                                                                                        'species '
                                                                                        'are '
                                                                                        'defined '
                                                                                        'in '
                                                                                        'a '
                                                                                        'structured '
                                                                                        'manner '
                                                                                        'and '
                                                                                        'support '
                                                                                        'multiple '
                                                                                        'states. '
                                                                                        'The '
                                                                                        'reaction '
                                                                                        'rules '
                                                                                        'are '
                                                                                        'defined '
                                                                                        'as '
                                                                                        'transformations '
                                                                                        'of '
                                                                                        'classes '
                                                                                        'of '
                                                                                        'species, '
                                                                                        'avoiding '
                                                                                        'the '
                                                                                        'need '
                                                                                        'for '
                                                                                        'specifying '
                                                                                        'one '
                                                                                        'reaction '
                                                                                        'per '
                                                                                        'each '
                                                                                        'possible '
                                                                                        'state '
                                                                                        'of '
                                                                                        'a '
                                                                                        'species.',
                                                                         'source': 'https://doi.org/10.1186/2191-0855-1-45'}},
         'comments': ["Corresponds to KINETIC in DisMech's ComputationalModelTypeEnum, "
                      'as its parent KineticModel does.',
                      'Not a rule-based expert system, which applies decision rules to '
                      'chemical structures; those are monarch-initiative/namo#70.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1093/bioinformatics/btw469']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["RuleBasedModel"] = Field(default="RuleBasedModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class BayesianNetworkModel(InSilicoModel):
    """
    A probabilistic model whose nodes are random variables and whose directed edges are conditional dependencies between them, forming a directed acyclic graph; each node holds a probability distribution conditional on the nodes that point to it. In toxicology it is used to combine evidence from several assays, or several key events, into a probability for an outcome. Example: a Bayesian network that predicts skin sensitisation potency from in chemico and in vitro assays.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1007/s00204-020-02774-7': {'description': 'Bayesian '
                                                                                            'networks '
                                                                                            'use '
                                                                                            'a '
                                                                                            'directed '
                                                                                            'acyclic '
                                                                                            'graph '
                                                                                            '(DAG) '
                                                                                            'to '
                                                                                            'represent '
                                                                                            'conditional '
                                                                                            'probability '
                                                                                            'relationships.',
                                                                             'source': 'https://doi.org/10.1007/s00204-020-02774-7'}},
         'comments': ['A Bayesian network can be the model inside an integrated '
                      'testing strategy or a defined approach, which are '
                      'monarch-initiative/namo#70, or one form of a quantitative '
                      'adverse outcome pathway, which is monarch-initiative/namo#82.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["BayesianNetworkModel"] = Field(default="BayesianNetworkModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ComputationalFluidDynamicsModel(InSilicoModel):
    """
    A model of fluid flow in or through part of the body, such as blood flow in the heart and vessels or airflow in the respiratory tract, solved numerically from the equations of fluid mechanics on a mesh of the anatomy. It may be coupled to models of transport, uptake or tissue mechanics, for example to predict where an inhaled chemical is absorbed. Its outputs include velocity, pressure, wall shear stress and the dose delivered to each site. Example: models of the airways of the rat, monkey and human that predict regional uptake of an inhaled vapour.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A model of how tissue deforms or carries load is a '
                      'BiomechanicalModel.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1136/heartjnl-2015-308044']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ComputationalFluidDynamicsModel"] = Field(default="ComputationalFluidDynamicsModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CompartmentalPKModel(InSilicoModel):
    """
    A pharmacokinetic or toxicokinetic model that represents an organism as one or a few compartments, whose amounts or concentrations change at rates set by uptake and elimination rate constants fitted to measured concentration time courses. Its compartments are not organs or tissues and its parameters are not taken from physiology. Used for drugs and other chemicals in humans and laboratory animals, and for chemicals in wildlife in ecotoxicology. Example: a one-compartment model of metal uptake and elimination in ground beetles exposed through food.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A model whose compartments are organs or tissues, parameterised '
                      'from physiology, is a PBPKModel. Whether both are kinds of '
                      'KineticModel is monarch-initiative/namo#69.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["CompartmentalPKModel"] = Field(default="CompartmentalPKModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class MetabolicModel(InSilicoModel):
    """
    A constraint-based model of the metabolism of a cell, tissue, organism or microbial community. It predicts steady-state flux distributions from the stoichiometry of a metabolic network and constraints such as mass balances and flux bounds, for example by flux balance analysis, without rate equations. Genome-scale models are the commonest kind. Example: a genome-scale model of cancer cell metabolism used to find drug targets.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to GENOME_SCALE_METABOLIC and FLUX_BALANCE_ANALYSIS '
                      "in DisMech's ComputationalModelTypeEnum.",
                      'A kinetic model of a metabolic pathway, which follows '
                      'metabolite concentrations over time by rate equations, is a '
                      'KineticModel, not a MetabolicModel.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://doi.org/10.1186/s13059-019-1730-3']})

    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MetabolicModel"] = Field(default="MetabolicModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class QuantitativeKERModel(InSilicoModel):
    """
    The quantified relationship between one pair of key events of an adverse outcome pathway: a function that gives the state of the downstream key event from the state of the upstream one, as a response-response function or a conditional probability matrix. Its upstream variable is normally the state of the upstream key event itself; where that event cannot be measured directly, the stressor's dose or concentration is sometimes used as a proxy for it, which the dose/response-response definition of Perkins et al. 2019 admits and the comment on ResponseRelationshipTypeEnum describes. Its data_sources name the model systems the measurements came from. A simple fitted function is held by this record itself; where the link is carried by a larger model, such as a system of rate equations or a Bayesian network, implemented_by points at that model's record and the mathematics stays there. Example: a linear regression relating plasma vitellogenin to cumulative fecundity in fathead minnow.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1002/etc.4505': {'description': 'a '
                                                                                  'quantitative '
                                                                                  'KER '
                                                                                  'as '
                                                                                  'a '
                                                                                  'construct '
                                                                                  'that '
                                                                                  'models '
                                                                                  'a '
                                                                                  'single '
                                                                                  'dose/response-response '
                                                                                  'relationship',
                                                                   'source': 'https://doi.org/10.1002/etc.4505'},
                              'https://doi.org/10.14573/altex.1810181': {'description': 'For '
                                                                                        'each '
                                                                                        'pair '
                                                                                        'of '
                                                                                        'KEs, '
                                                                                        'a '
                                                                                        'quantitative '
                                                                                        'KE '
                                                                                        'relationship '
                                                                                        '(KER) '
                                                                                        'can '
                                                                                        'be '
                                                                                        'derived '
                                                                                        'as '
                                                                                        'a '
                                                                                        'response-response '
                                                                                        'function '
                                                                                        'or '
                                                                                        'a '
                                                                                        'conditional '
                                                                                        'probability '
                                                                                        'matrix '
                                                                                        'describing '
                                                                                        'the '
                                                                                        'anticipated '
                                                                                        'change '
                                                                                        'in '
                                                                                        'a '
                                                                                        'KE '
                                                                                        'based '
                                                                                        'on '
                                                                                        'the '
                                                                                        'response '
                                                                                        'of '
                                                                                        'the '
                                                                                        'prior '
                                                                                        'KE.',
                                                                         'source': 'https://doi.org/10.14573/altex.1810181'}},
         'comments': ['A record of its own, rather than a structure inside the '
                      'quantitative AOP, because the sources treat it as a module: it '
                      'is separately evidenced, and one link can be sound while the '
                      'next is not. Two quantitative AOP models can share one, and a '
                      'cross-species extension replaces some links and keeps others.',
                      "The quantified link, not the pathway's claim that the link "
                      "exists. AOP-Wiki's own account of a key event relationship is a "
                      'hypothesis, and citing its identifier here does not endorse it.',
                      'The two key events need not be adjacent in the pathway. Foran '
                      'et al. 2019 quantified three of their four modules between '
                      'non-adjacent key events, because data measured in one species, '
                      'tissue and exposure could not be found for each adjacent pair. '
                      'Where the pair spans several key events, key_event_relationship '
                      'is left empty unless AOP-Wiki carries a non-adjacent '
                      'relationship for it.',
                      'A quantitative key event relationship is chemical-agnostic in '
                      'principle: it relates two biological events, so it can be used '
                      'for chemicals other than those its data came from. The '
                      'chemicals behind it are recorded on its data_sources, not as a '
                      'restriction on the relationship. Species is the harder limit; a '
                      'relationship quantified in one species has to be extrapolated '
                      'to another.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://github.com/EHS-Data-Standards/linkml-aop'],
         'structured_aliases': [{'literal_form': 'qKER',
                                 'source': 'https://doi.org/10.1007/s00204-020-02774-7'},
                                {'literal_form': 'quantitative key event relationship',
                                 'source': 'https://doi.org/10.14573/altex.1810181'}]})

    upstream_key_event: Optional[KeyEventReference] = Field(default=None, description="""The key event whose state is the input of the function.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    downstream_key_event: Optional[KeyEventReference] = Field(default=None, description="""The key event whose state the function predicts.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    key_event_relationship: Optional[str] = Field(default=None, description="""The AOP-Wiki key event relationship this model quantifies, e.g. aop.relationships:45. Leave it empty where the two key events are not joined by one relationship in AOP-Wiki, or where the source does not say which relationship it means.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    response_relationship_type: Optional[ResponseRelationshipTypeEnum] = Field(default=None, description="""The form of the relationship.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    response_relationship: Optional[str] = Field(default=None, description="""The relationship itself, as the source gives it: the equation, fitted parameters or probability matrix, and how precisely it predicts the downstream key event.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    implemented_by: Optional[str] = Field(default=None, description="""The id of the model that carries the mathematics of this link, where it is a model in its own right, such as a KineticModel or a BayesianNetworkModel. Leave it empty where the relationship is a fitted function this record states in full. Keeping the form on the component is what stops this class becoming a second way of saying what kind of mathematics a model uses.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeKERModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["QuantitativeKERModel"] = Field(default="QuantitativeKERModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class QuantitativeAOPModel(InSilicoModel):
    """
    A quantitative adverse outcome pathway (qAOP): an assembly of quantitative key event relationships, and of the models that implement them, covering an adverse outcome pathway so that a later key event or the adverse outcome can be predicted from an earlier one and points of departure estimated along the way. What distinguishes it is not its mathematics, which may be regression, a Bayesian network or a system of rate equations, but that its parts align with the key events an AOP defines, and that each part traces to the model systems whose measurements quantified it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1002/etc.4505': {'description': 'we '
                                                                                  'define '
                                                                                  'a '
                                                                                  'full '
                                                                                  'qAOP '
                                                                                  'model '
                                                                                  'as '
                                                                                  'any '
                                                                                  'mathematical '
                                                                                  'construct '
                                                                                  'that '
                                                                                  'models '
                                                                                  'the '
                                                                                  'dose-response '
                                                                                  'or '
                                                                                  'response-response '
                                                                                  'relationships '
                                                                                  'of '
                                                                                  'all '
                                                                                  'KERs '
                                                                                  'described '
                                                                                  'in '
                                                                                  'an '
                                                                                  'AOP, '
                                                                                  'a '
                                                                                  'partial '
                                                                                  'qAOP '
                                                                                  'as '
                                                                                  'a '
                                                                                  'construct '
                                                                                  'that '
                                                                                  'models '
                                                                                  'the '
                                                                                  'dose/response-response '
                                                                                  'relationships '
                                                                                  'of '
                                                                                  'more '
                                                                                  'than '
                                                                                  'one '
                                                                                  'KER',
                                                                   'source': 'https://doi.org/10.1002/etc.4505'},
                              'https://doi.org/10.1007/s00204-020-02774-7': {'description': 'Therefore, '
                                                                                            'whilst '
                                                                                            'the '
                                                                                            'first '
                                                                                            'type '
                                                                                            'of '
                                                                                            'qAOP '
                                                                                            'can '
                                                                                            'be '
                                                                                            'regarded '
                                                                                            'as '
                                                                                            'an '
                                                                                            'extension '
                                                                                            'of '
                                                                                            'a '
                                                                                            'qualitative '
                                                                                            'AOP '
                                                                                            'with '
                                                                                            'empirical '
                                                                                            'data, '
                                                                                            'the '
                                                                                            'second '
                                                                                            'and '
                                                                                            'third '
                                                                                            'types '
                                                                                            'of '
                                                                                            'qAOP '
                                                                                            'are '
                                                                                            'mathematical '
                                                                                            'models, '
                                                                                            'distinguished '
                                                                                            'according '
                                                                                            'to '
                                                                                            'the '
                                                                                            'type '
                                                                                            'of '
                                                                                            'modelling '
                                                                                            'approach.',
                                                                             'source': 'https://doi.org/10.1007/s00204-020-02774-7'},
                              'https://doi.org/10.1021/acs.est.6b06230': {'description': 'A '
                                                                                         'quantitative '
                                                                                         'adverse '
                                                                                         'outcome '
                                                                                         'pathway '
                                                                                         '(qAOP) '
                                                                                         'consists '
                                                                                         'of '
                                                                                         'one '
                                                                                         'or '
                                                                                         'more '
                                                                                         'biologically '
                                                                                         'based, '
                                                                                         'computational '
                                                                                         'models '
                                                                                         'describing '
                                                                                         'key '
                                                                                         'event '
                                                                                         'relationships '
                                                                                         'linking '
                                                                                         'a '
                                                                                         'molecular '
                                                                                         'initiating '
                                                                                         'event '
                                                                                         '(MIE) '
                                                                                         'to '
                                                                                         'an '
                                                                                         'adverse '
                                                                                         'outcome. '
                                                                                         'However, '
                                                                                         'one '
                                                                                         'attribute '
                                                                                         'of '
                                                                                         'qAOPs '
                                                                                         'that '
                                                                                         'differentiates '
                                                                                         'them '
                                                                                         'from '
                                                                                         'other '
                                                                                         'types '
                                                                                         'of '
                                                                                         'biologically '
                                                                                         'based '
                                                                                         'models '
                                                                                         'is '
                                                                                         'that '
                                                                                         'they '
                                                                                         'align, '
                                                                                         'specifically, '
                                                                                         'with '
                                                                                         'KEs '
                                                                                         'defined '
                                                                                         'in '
                                                                                         'an '
                                                                                         'AOP. '
                                                                                         'That '
                                                                                         'is '
                                                                                         'to '
                                                                                         'say, '
                                                                                         'the '
                                                                                         'model '
                                                                                         '(or '
                                                                                         'assembly '
                                                                                         'of '
                                                                                         'models) '
                                                                                         'that '
                                                                                         'makes '
                                                                                         'up '
                                                                                         'a '
                                                                                         'qAOP '
                                                                                         'is '
                                                                                         'able '
                                                                                         'to '
                                                                                         'provide '
                                                                                         'a '
                                                                                         'read-out '
                                                                                         'of '
                                                                                         'condition '
                                                                                         'or '
                                                                                         'state '
                                                                                         'at '
                                                                                         'each '
                                                                                         'KE '
                                                                                         'in '
                                                                                         'the '
                                                                                         'pathway.',
                                                                          'source': 'https://doi.org/10.1021/acs.est.6b06230'}},
         'any_of': [{'slot_conditions': {'quantitative_kers': {'name': 'quantitative_kers',
                                                               'required': True}}},
                    {'slot_conditions': {'component_models': {'name': 'component_models',
                                                              'required': True}}}],
         'comments': ['The parts keep their own classes. A quantitative AOP assembled '
                      'from ordinary differential equation models is an assembly of '
                      'KineticModel records, and one assembled from a Bayesian network '
                      'points at a BayesianNetworkModel; this class holds the assembly '
                      'and the alignment to the pathway, not the form of the '
                      'mathematics. That is why it does not add an axis to '
                      'monarch-initiative/namo#92.',
                      'Not every qAOP in the literature is a mathematical model. '
                      'qaop_type records which of the three published kinds this is, '
                      'and the first of them is a weight-of-evidence exercise rather '
                      'than a model that computes.',
                      'A defined approach combines information sources under a fixed '
                      'data interpretation procedure, which is a different thing from '
                      "alignment to an AOP's key events, and is "
                      'monarch-initiative/namo#70. A model can be both.',
                      'A quantitative AOP must quantify something, so the any_of below '
                      'requires at least one of quantitative_kers or component_models. '
                      'Conolly et al. 2017 define a qAOP as consisting "of one or more '
                      'biologically based, computational models describing key event '
                      'relationships", so a record with neither asserts a '
                      'quantification that nothing in it carries, and coverage would '
                      'then claim a share of the pathway on no evidence. Neither slot '
                      'can be required on its own: which one a record uses depends on '
                      'whether the quantification was done per link (Foran et al. '
                      '2019, Yao et al. 2025) or by coupling whole models that each '
                      'span several key events (Conolly et al. 2017).',
                      'The constraint is a class-level any_of and not a rule. A rules '
                      'entry with postconditions and no preconditions generates a JSON '
                      'Schema "then" with no "if", which is a no-op, so the constraint '
                      'was written that way first and enforced nothing; the '
                      'counter-example '
                      'tests/data/invalid/QuantitativeAOPModel-nothing-quantified.yaml '
                      'validated until this became an any_of. Checked with '
                      'gen-json-schema against linkml-run-examples, not assumed.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'structured_aliases': [{'literal_form': 'qAOP',
                                 'source': 'https://doi.org/10.1021/acs.est.6b06230'}]})

    aop: Optional[str] = Field(default=None, description="""The adverse outcome pathway the model quantifies, as an AOP-Wiki id, e.g. aop:25. The id says which pathway the model's authors worked from; it does not assert that AOP-Wiki's account of the pathway is correct.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeAOPModel']} })
    qaop_type: Optional[QAOPTypeEnum] = Field(default=None, description="""Which of the three published kinds of quantitative AOP this is.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeAOPModel']} })
    coverage: Optional[QAOPCoverageEnum] = Field(default=None, description="""How much of the pathway the model quantifies. A construct that models a single relationship is not a quantitative AOP at all, but a QuantitativeKERModel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeAOPModel']} })
    quantitative_kers: Optional[list[str]] = Field(default=None, description="""The ids of the quantitative key event relationships the model is assembled from. Each is a record of its own, so two quantitative AOP models can share one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeAOPModel']} })
    component_models: Optional[list[str]] = Field(default=None, description="""The ids of models the quantitative AOP assembles that are not tied to a single key event relationship, such as one system of rate equations spanning several key events, or a Bayesian network over the whole pathway. A model reached through a quantitative key event relationship's implemented_by is not repeated here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantitativeAOPModel']} })
    prediction_species: Optional[list[OrganismTaxon]] = Field(default=None, description="""The species the model makes predictions for. This can differ from the species its data were measured in, which is recorded on each entry of data_sources, as when a model quantified in one species is extended to another.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesEnum'}],
         'domain_of': ['QuantitativeAOPModel']} })
    computational_method: Optional[str] = Field(default=None, description="""Primary computational method or algorithm used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    software_platform: Optional[str] = Field(default=None, description="""Software platform or programming language used""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    computational_spatial_structure: Optional[ComputationalSpatialStructureEnum] = Field(default=None, description="""How the computation is structured in space: not at all, as well-mixed compartments, or as explicit geometry. It describes the model's mathematics, not where in the body the modelled biology sits; that is in `models`. Leave it unset when the source does not say. Single-valued: for a model with parts of more than one kind, such as an airway flow simulation coupled to a compartmental kinetic model, give the most explicit one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    validation_datasets: Optional[list[str]] = Field(default=None, description="""Datasets used for model training and validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    data_sources: Optional[list[ModelDataSource]] = Field(default=None, description="""The model systems whose data this model is built on, evaluated against or takes as input, one entry per source and role. Where validation_datasets names a dataset in free text, this names the model system that produced the data, by the id of its own record, with what was measured in it. It is on InSilicoModel because the question is general: a PBPK model's parameters, a QSAR model's training set and a quantitative AOP's measurements all come from named systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    prediction_scope: Optional[str] = Field(default=None, description="""Scope and limitations of model predictions""", json_schema_extra = { "linkml_meta": {'domain_of': ['InSilicoModel']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["QuantitativeAOPModel"] = Field(default="QuantitativeAOPModel", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class UnclassifiedModelSystem(ModelSystem):
    """
    A model system that has not been placed in any other class of model system, either because its source does not say enough to choose one or because NAMO has no class for what it is. The record says which in `unclassified_reason`. Use this class only when no other class can be chosen: a record whose source gives the family and nothing more takes the class at the head of that family, such as CellularSystem for a cell culture of unstated format, InSilicoModel for a computational model of unstated kind, or ExplantSystem for intact tissue described only as ex vivo.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['This class says nothing about what the model system is, so it '
                      'has no slots of its own beyond the reason. It exists so that a '
                      'record with no determined class can still be written, validated '
                      'and found: a query for this class returns the records that need '
                      'a class, split by whether a better source or a change to NAMO '
                      'would give them one. Before it, such a record had to leave its '
                      'class out, and an absent class could not be told from a '
                      'forgotten one.',
                      'A record of this class is expected to change class. When the '
                      'reason is SOURCE_DOES_NOT_STATE, reading a fuller source '
                      'settles it; when it is NO_NAMO_CLASS, the record waits for a '
                      'class to be added to NAMO, and its `description` should say '
                      'what kind of system it is so that the missing class can be '
                      'recognised.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'slot_usage': {'unclassified_reason': {'name': 'unclassified_reason',
                                                'required': True}}})

    unclassified_reason: UnclassifiedReasonEnum = Field(default=..., description="""Why the model system has no more specific class: its source does not say enough to choose one, or NAMO has no class for what it is. The two call for different follow-up, so a record gives exactly one.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UnclassifiedModelSystem']} })
    models: Optional[list[ModelsRelationship]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    protocols: Optional[list[str]] = Field(default=None, description="""The ids of the protocols this model system is made or run by. Each protocol record stands on its own; see Protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    studies: Optional[list[str]] = Field(default=None, description="""The ids of the studies that used this model system. Each study holds what was specific to its use of it: its context of use, perturbations and endpoints.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'ModelSystem']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Literature references that describe, validate, or support this model system""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    database_entries: Optional[list[DatabaseEntry]] = Field(default=None, description="""The entries for this model system in databases that hold it, one item per entry. A database that lists the model system more than once, for example once per endpoint, gets one item for each entry. Two records that name the same entry describe the same model system. A publication goes in `references`, not here.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelSystem']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["UnclassifiedModelSystem"] = Field(default="UnclassifiedModelSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Protocol(NamedThing):
    """
    A step-by-step description of how to carry out a method, in enough detail that another laboratory could reproduce it. It lists the preparations, reagents, supplies and equipment, the conditions and timing of each step, and the criteria for judging the outcome. A protocol is information: it is neither the system it produces nor the process of following it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl': {'description': 'A '
                                                                                                       'plan '
                                                                                                       'specification '
                                                                                                       'which '
                                                                                                       'has '
                                                                                                       'sufficient '
                                                                                                       'level '
                                                                                                       'of '
                                                                                                       'detail '
                                                                                                       'and '
                                                                                                       'quantitative '
                                                                                                       'information '
                                                                                                       'to '
                                                                                                       'communicate '
                                                                                                       'it '
                                                                                                       'between '
                                                                                                       'investigation '
                                                                                                       'agents, '
                                                                                                       'so '
                                                                                                       'that '
                                                                                                       'different '
                                                                                                       'investigation '
                                                                                                       'agents '
                                                                                                       'will '
                                                                                                       'reliably '
                                                                                                       'be '
                                                                                                       'able '
                                                                                                       'to '
                                                                                                       'independently '
                                                                                                       'reproduce '
                                                                                                       'the '
                                                                                                       'process.',
                                                                                        'source': 'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl'},
                              'https://doi.org/10.1787/e1f1244b-en': {'description': 'Protocol: '
                                                                                     'The '
                                                                                     'detailed, '
                                                                                     'unambiguous '
                                                                                     'step-by-step '
                                                                                     'description '
                                                                                     'of '
                                                                                     'a '
                                                                                     'test '
                                                                                     'method '
                                                                                     'that '
                                                                                     'directs '
                                                                                     'the '
                                                                                     'laboratory '
                                                                                     'as '
                                                                                     'to '
                                                                                     'how '
                                                                                     'to '
                                                                                     'perform '
                                                                                     'the '
                                                                                     'test '
                                                                                     'method. '
                                                                                     'The '
                                                                                     'test '
                                                                                     'method '
                                                                                     'protocol '
                                                                                     'includes '
                                                                                     'the '
                                                                                     'listing '
                                                                                     'and '
                                                                                     'description '
                                                                                     'of '
                                                                                     'all '
                                                                                     'preparations, '
                                                                                     'reagents, '
                                                                                     'supplies, '
                                                                                     'and '
                                                                                     'equipment '
                                                                                     'needed, '
                                                                                     'and '
                                                                                     'all '
                                                                                     'criteria '
                                                                                     'and '
                                                                                     'procedures '
                                                                                     'for '
                                                                                     'generating '
                                                                                     'and '
                                                                                     'evaluating '
                                                                                     'test '
                                                                                     'data.',
                                                                      'source': 'https://doi.org/10.1787/e1f1244b-en'}},
         'comments': ['Three things a protocol is not. A model system is the system '
                      'itself, and carries the protocols that make or run it in '
                      "`protocols`. A study plan is one study's objectives and design, "
                      'which in NAMO is a Study, reached from a model system through '
                      '`studies`. A standard operating procedure covers routine '
                      'laboratory operations a protocol relies on, such as thawing, '
                      'passaging or instrument calibration, and is not modelled here; '
                      'GIVIMP\'s second edition defines an SOP as "A documented '
                      'procedure which describes how to perform testing methods or '
                      'assays or activities normally not specified in detail in study '
                      'plans or test guidelines".',
                      'The source is OECD GD 34, whose glossary is quoted below. '
                      "GIVIMP's second edition, the OECD document closest to NAMO's "
                      'subject, has no glossary entry for "protocol".',
                      "This definition is broader than GD 34's, which admits only the "
                      'description of a test method. A protocol for deriving a model '
                      'system is not a test method, and such protocols are much of '
                      'what NAMO has to record.',
                      "Related, but not an exact match, is EFO's growth protocol "
                      '(EFO:0003789), which covers instructions for growing a '
                      'biological sample. A protocol in this sense may also produce no '
                      'sample at all.',
                      'A protocol is a record of its own, reached from a model system '
                      'by id through `ModelSystem.protocols` and held in '
                      '`Dataset.protocols`, the way a Study is. It is not written '
                      'inside the model system because one protocol often serves '
                      'several: a staining and imaging method applied to six different '
                      'cell systems is one protocol and six model systems. A model '
                      'system whose protocol is known only as prose keeps it in '
                      '`differentiation_method` and `culture_conditions` instead.'],
         'exact_mappings': ['OBI:0000272'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.ebi.ac.uk/efo/EFO_0003789'],
         'source': 'https://doi.org/10.1787/e1f1244b-en'})

    objective: Optional[str] = Field(default=None, description="""What following this protocol is meant to achieve, such as producing macrophages in a given polarization state, or classifying a substance for a hazard endpoint.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['IAO:0000005'],
         'comments': ["What a protocol's steps are taken in order to bring about is "
                      'what IAO calls an objective specification. The mapping is '
                      "close, not exact: IAO's class is the information entity, while "
                      'this slot holds a statement of it.'],
         'domain_of': ['Protocol']} })
    steps: Optional[list[ProtocolStep]] = Field(default=None, description="""The protocol's steps, in order. Each step carries its own duration, conditions and reagents.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    total_duration: Optional[QuantityValue] = Field(default=None, description="""How long the whole protocol takes, as a value with a unit, such as 21 days. Give the units in `has_unit`; do not assume days.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    acceptance_criteria: Optional[list[str]] = Field(default=None, description="""How to judge whether the protocol worked, such as a marker that must be expressed, a morphology that must be seen, or a control that must fall in range. GD 34 counts \"all criteria and procedures for generating and evaluating test data\" as part of a protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    based_on: Optional[str] = Field(default=None, description="""The id of the protocol this one is a modification of, when it was derived from a published protocol rather than written from scratch. This is how a protocol variant is recorded: the variant is its own record, pointing at the protocol it changes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Publications that describe this protocol, such as the paper or guideline it was published in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Protocol"] = Field(default="Protocol", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ProtocolStep(NamedThing):
    """
    One step of a protocol: something done at a point in the sequence, with its own reagents, conditions and duration.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['IAO:0000007'],
         'comments': ['A step is what IAO calls an action specification: one of the '
                      'actions a plan specification tells its reader to take. The '
                      'mapping is close, not exact: this class adds the reagents, '
                      "conditions and duration of the action, which IAO's class does "
                      'not carry.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    step_number: int = Field(default=..., description="""Where this step falls in the sequence, counting from 1. Two steps carried out at the same time share a number.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolStep']} })
    duration: Optional[QuantityValue] = Field(default=None, description="""How long this step takes, as a value with a unit, such as 24 hours.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolStep']} })
    reagents: Optional[list[ProtocolReagent]] = Field(default=None, description="""The reagents this step adds, each with its concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolStep']} })
    conditions: Optional[str] = Field(default=None, description="""The physical conditions of this step, such as temperature, CO2, oxygen tension, shaking or the substrate the cells are on.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolStep']} })
    resulting_state: Optional[Cell] = Field(default=None, description="""The cell type or state the cells have reached by the end of this step, where the protocol names one. This is how a derivation protocol's intermediate stages are placed in the sequence.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['ProtocolStep']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ProtocolStep"] = Field(default="ProtocolStep", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ProtocolReagent(NamedThing):
    """
    A reagent used in a protocol step, with the concentration it is used at.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A reagent role in the OBI sense (OBI:0000086): a chemical or '
                      'biological entity applied in a technique so that it, or its '
                      'molecular components, take part in a reaction.',
                      '`substance` is deliberately unconstrained beyond its range: a '
                      'reagent may be a small molecule (CHEBI), a protein such as a '
                      'growth factor or cytokine (PR), or a mixture with no term at '
                      'all, such as a conditioned medium or a basement membrane '
                      'extract. Name such a mixture in `name` and leave `substance` '
                      'empty.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    substance: Optional[str] = Field(default=None, description="""The reagent as an ontology term, such as a CHEBI id for a small molecule or a PR id for a protein. Leave it empty for a mixture that no term identifies, and give the supplier's name in `name`.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolReagent']} })
    concentration: Optional[QuantityValue] = Field(default=None, description="""The concentration the reagent is used at, as a value with a unit, such as 100 ng/mL.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolReagent']} })
    reagent_role: Optional[str] = Field(default=None, description="""What the reagent does in this step, such as driving differentiation, inhibiting a pathway, or supporting the culture. Free text for now; OBI's reagent role hierarchy covers labels and dyes but not differentiation factors, so there is no enum to bind to yet.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolReagent']} })
    supplier: Optional[str] = Field(default=None, description="""The supplier and catalogue number, where the protocol depends on a particular product, as protocols using a proprietary matrix or conditioned medium often do.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProtocolReagent']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ProtocolReagent"] = Field(default="ProtocolReagent", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class DerivationProtocol(Protocol):
    """
    A protocol whose objective is to produce a model system's cells or structure in a target state: differentiating cells from stem cells, growing an organoid from adult stem cells, or polarizing or maturing cells that are already differentiated.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Derivation is a change of cell state brought about by the '
                      'protocol. Isolating primary cells from tissue and immortalizing '
                      'a cell line are not derivation, because they obtain cells '
                      'rather than change what they are; `cell_source` records how a '
                      "model's cells were obtained.",
                      'Polarization and maturation count as derivation: a protocol '
                      'taking monocytes to M0 macrophages and then to M(LPS + IFN-γ) '
                      'produces a cell state.',
                      "The cells this protocol produces are the model system's "
                      "`cell_types`, and the protocol is reached from that record's "
                      '`protocols`. A derivation protocol has no model system of its '
                      'own.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://purl.obolibrary.org/obo/GO_0030154']})

    starting_cell_type: Optional[Cell] = Field(default=None, description="""The cell type the protocol starts from, such as a pluripotent stem cell or a monocyte.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['DerivationProtocol']} })
    target_cell_types: Optional[list[Cell]] = Field(default=None, description="""The cell type or types the protocol is meant to produce. More than one, where a protocol yields several at once, as organoid protocols do.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['DerivationProtocol']} })
    target_structure: Optional[GrossAnatomicalStructure] = Field(default=None, description="""The structure the protocol is meant to produce, for a protocol whose product is an organoid or other tissue-level structure rather than a cell population.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalStructureEnum'}],
         'domain_of': ['DerivationProtocol']} })
    identity_markers: Optional[list[str]] = Field(default=None, description="""The markers read to confirm that the cells reached the target state, such as a transcript, a surface protein or a reporter. What counts as success is in `acceptance_criteria`; this is what gets measured.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DerivationProtocol']} })
    derivation_efficiency: Optional[float] = Field(default=None, description="""The percentage of cells that reach the target state when the protocol is followed, where the source reports it.""", ge=0, le=100, json_schema_extra = { "linkml_meta": {'domain_of': ['DerivationProtocol']} })
    objective: Optional[str] = Field(default=None, description="""What following this protocol is meant to achieve, such as producing macrophages in a given polarization state, or classifying a substance for a hazard endpoint.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['IAO:0000005'],
         'comments': ["What a protocol's steps are taken in order to bring about is "
                      'what IAO calls an objective specification. The mapping is '
                      "close, not exact: IAO's class is the information entity, while "
                      'this slot holds a statement of it.'],
         'domain_of': ['Protocol']} })
    steps: Optional[list[ProtocolStep]] = Field(default=None, description="""The protocol's steps, in order. Each step carries its own duration, conditions and reagents.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    total_duration: Optional[QuantityValue] = Field(default=None, description="""How long the whole protocol takes, as a value with a unit, such as 21 days. Give the units in `has_unit`; do not assume days.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    acceptance_criteria: Optional[list[str]] = Field(default=None, description="""How to judge whether the protocol worked, such as a marker that must be expressed, a morphology that must be seen, or a control that must fall in range. GD 34 counts \"all criteria and procedures for generating and evaluating test data\" as part of a protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    based_on: Optional[str] = Field(default=None, description="""The id of the protocol this one is a modification of, when it was derived from a published protocol rather than written from scratch. This is how a protocol variant is recorded: the variant is its own record, pointing at the protocol it changes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Publications that describe this protocol, such as the paper or guideline it was published in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["DerivationProtocol"] = Field(default="DerivationProtocol", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class TestMethodProtocol(Protocol):
    """
    A protocol for carrying out a test method: how the test substance is applied to the model system, how the result is read, and how the readout is turned into a result for the endpoint being assessed.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1787/e1f1244b-en': {'description': 'Test '
                                                                                     'method: '
                                                                                     'A '
                                                                                     'process '
                                                                                     'or '
                                                                                     'procedure '
                                                                                     'used '
                                                                                     'to '
                                                                                     'obtain '
                                                                                     'information '
                                                                                     'on '
                                                                                     'the '
                                                                                     'characteristics '
                                                                                     'of '
                                                                                     'a '
                                                                                     'substance '
                                                                                     'or '
                                                                                     'agent. '
                                                                                     'Toxicological '
                                                                                     'test '
                                                                                     'methods '
                                                                                     'generate '
                                                                                     'information '
                                                                                     'regarding '
                                                                                     'the '
                                                                                     'ability '
                                                                                     'of '
                                                                                     'a '
                                                                                     'substance '
                                                                                     'or '
                                                                                     'agent '
                                                                                     'to '
                                                                                     'produce '
                                                                                     'a '
                                                                                     'specified '
                                                                                     'biological '
                                                                                     'effect '
                                                                                     'under '
                                                                                     'specified '
                                                                                     'conditions. '
                                                                                     'Used '
                                                                                     'interchangeably '
                                                                                     'with '
                                                                                     '“test” '
                                                                                     'and '
                                                                                     '“assay”.',
                                                                      'source': 'https://doi.org/10.1787/e1f1244b-en'}},
         'comments': ["A test method protocol is recorded with Protocol's own "
                      'attributes. Attributes of its own, for exposure, readout and '
                      'the prediction model that interprets the result, are proposed '
                      'in namo#77.',
                      'One document often holds both kinds. A Test Guideline describes '
                      'how to grow or reconstruct the test system and how to run the '
                      'test; record them as two protocols, linked from the same model '
                      'system.',
                      'The interpretation step is what OECD calls a prediction model, '
                      "which GIVIMP's second edition defines for in vitro methods as "
                      '"The method by which the in vitro endpoint value(s) is used to '
                      'predict the in vivo equivalent activity (i.e., degree of '
                      'toxicity)". NAMO has no class for it; for now it is stated in '
                      '`acceptance_criteria`.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    objective: Optional[str] = Field(default=None, description="""What following this protocol is meant to achieve, such as producing macrophages in a given polarization state, or classifying a substance for a hazard endpoint.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['IAO:0000005'],
         'comments': ["What a protocol's steps are taken in order to bring about is "
                      'what IAO calls an objective specification. The mapping is '
                      "close, not exact: IAO's class is the information entity, while "
                      'this slot holds a statement of it.'],
         'domain_of': ['Protocol']} })
    steps: Optional[list[ProtocolStep]] = Field(default=None, description="""The protocol's steps, in order. Each step carries its own duration, conditions and reagents.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    total_duration: Optional[QuantityValue] = Field(default=None, description="""How long the whole protocol takes, as a value with a unit, such as 21 days. Give the units in `has_unit`; do not assume days.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    acceptance_criteria: Optional[list[str]] = Field(default=None, description="""How to judge whether the protocol worked, such as a marker that must be expressed, a morphology that must be seen, or a control that must fall in range. GD 34 counts \"all criteria and procedures for generating and evaluating test data\" as part of a protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    based_on: Optional[str] = Field(default=None, description="""The id of the protocol this one is a modification of, when it was derived from a published protocol rather than written from scratch. This is how a protocol variant is recorded: the variant is its own record, pointing at the protocol it changes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    references: Optional[list[Reference]] = Field(default=None, description="""Publications that describe this protocol, such as the paper or guideline it was published in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Study', 'ModelSystem', 'Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["TestMethodProtocol"] = Field(default="TestMethodProtocol", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CellPopulation(ConfiguredBaseModel):
    """
    The cells of one cell type in a model system, with where they came from: how they were obtained, and the state and disease of the tissue they came from. A model system that combines cells from more than one source or tissue lists one population for each cell type from each source or tissue, so that its record says which cells came from where.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A model system that lists populations keeps its own cell_types, '
                      'cell_source, donor_tissue_state and donor_disease as the values '
                      'for all of its cells. Each of those lists holds exactly the '
                      'values its populations hold, no more and no fewer, and every '
                      'cell type has a population. A query on the system-level slots '
                      'therefore finds every model with a value, and every '
                      'system-level value says which cells it belongs to. LinkML '
                      'cannot express a rule across two lists, so the check is '
                      'namo.cell_populations.disagreements(), which a registry holding '
                      "NAMO records can run on its own; NAMO's tests run it on the "
                      'examples.',
                      'A population is not a record of its own and has no id. It is '
                      'written inside the model system it belongs to. (namo#24)'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'slot_usage': {'cell_type': {'name': 'cell_type', 'required': True}}})

    cell_type: Cell = Field(default=..., description="""One cell type, as a Cell Ontology term: the cell type a ratio, a proportion or a cell population is about.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellPopulation', 'CellRatio', 'CellTypeProportion']} })
    cell_source: Optional[list[CellSourceEnum]] = Field(default=None, description="""How the cells were obtained: taken from tissue as primary cells, grown from adult stem cells, differentiated from pluripotent stem cells, converted directly from another cell type, or taken from an immortalized line. On a model system it covers all of the model's cells; on a CellPopulation, that population's. Give more than one value when a model combines cells obtained in different ways, such as a cell line co-cultured with primary cells, and list cell_populations to say which cells were obtained which way. This says nothing about the donor or the state of the tissue: whether it was healthy or diseased goes in donor_tissue_state and donor_disease, and any other detail in cell_source_description. A model built on a cell line is its culture format's class with IMMORTALIZED_CELL_LINE here; there is no separate cell line class. IPSC_DERIVED and ESC_DERIVED are children of PSC_DERIVED, and PRIMARY and ADULT_STEM_CELL_DERIVED are children of SOMATIC_TISSUE_DERIVED, so a query for pluripotent-derived or somatic-derived models asks for the parent and its descendants. (namo#24, namo#123)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    cell_source_description: Optional[str] = Field(default=None, description="""Free-text detail on where the cells came from that cell_source, donor_tissue_state and donor_disease do not hold: the donor or patient, the tissue, the supplier, a genotype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'MicrophysiologicalSystem', 'CellPopulation']} })
    donor_tissue_state: Optional[list[DonorTissueStateEnum]] = Field(default=None, description="""Whether the tissue the cells came from was healthy or diseased. Give both values when the model combines cells from healthy and diseased tissue, and list cell_populations to say which cells came from which. Leave it unset when the source does not say. This is a fact about the cells' origin, not about what the model is used for: a model built from healthy donor cells can still model a disease, and the disease a model stands in for is recorded on its ModelsRelationship. (namo#124)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })
    donor_disease: Optional[list[Disease]] = Field(default=None, description="""The disease of the tissue the cells came from, as a MONDO term, when donor_tissue_state is DISEASED. On a model system it covers all of the model's cells, so it says only that some of them came from tissue with that disease; where the cells came from more than one tissue, list cell_populations to say which. Bound to MONDO, so a query for tumour-derived models asks for MONDO:0005070 (neoplasm) and its descendants. A cell line from a tumour takes the tumour's disease here. (namo#124)""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'DiseaseEnum'}],
         'domain_of': ['CellularSystem',
                       'MicrophysiologicalSystem',
                       'ExplantSystem',
                       'CellPopulation']} })


class CellRatio(ConfiguredBaseModel):
    """
    Ratio specification for different cell types in co-culture systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    cell_type: Optional[Cell] = Field(default=None, description="""One cell type, as a Cell Ontology term: the cell type a ratio, a proportion or a cell population is about.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellPopulation', 'CellRatio', 'CellTypeProportion']} })
    ratio: Optional[float] = Field(default=None, description="""Proportion or ratio of this cell type (0.0-1.0 or absolute numbers)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellRatio']} })
    ratio_type: Optional[RatioTypeEnum] = Field(default=None, description="""Type of ratio specification (percentage, absolute, fold)""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellRatio']} })


class ModelDataSource(ConfiguredBaseModel):
    """
    One source of the data behind an in silico model: a model system, what was measured in it, and what the in silico model used those data for. A model system that plays two roles, such as one that supplied both the data a model was fitted to and the data it was then tested against, gets one entry for each.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    source_model: Optional[str] = Field(default=None, description="""The id of the record that describes the model system the data came from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })
    source_name: Optional[str] = Field(default=None, description="""The source as the in silico model's authors name it. Use it with source_model to keep the authors' wording, or alone where the source has no record, either because none has been written or because it is not a model system, such as a set of physicochemical properties.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })
    role: Optional[DataSourceRoleEnum] = Field(default=None, description="""What the in silico model used the data for.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })
    endpoints_measured: Optional[list[str]] = Field(default=None, description="""The endpoints measured in the source that the in silico model uses, as the source names them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })
    species: Optional[OrganismTaxon] = Field(default=None, description="""The species the data were measured in.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesEnum'}],
         'domain_of': ['AnimalModel', 'ExplantSystem', 'ModelDataSource']} })
    population_stratum: Optional[str] = Field(default=None, description="""The part of the population the data were measured in, where the in silico model treats it separately, such as one sex or one life stage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })
    substances_tested: Optional[list[str]] = Field(default=None, description="""The chemicals or other stressors the data cover, by name, or a description of the set where it is too large to list.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelDataSource']} })


class KeyEventReference(ConfiguredBaseModel):
    """
    A key event of an adverse outcome pathway, as a source names it, with its AOP-Wiki id where the source's event can be matched to one.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    name: str = Field(default=..., description="""The key event as the source names it.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity']} })
    key_event: Optional[str] = Field(default=None, description="""The AOP-Wiki key event, e.g. aop.events:36. Leave it empty where the source's wording could match more than one key event.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventReference']} })


class ModelPerformance(ConfiguredBaseModel):
    """
    Statistical performance metrics for computational models.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    accuracy: Optional[float] = Field(default=None, description="""Overall accuracy of the model (0.0-1.0)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })
    sensitivity: Optional[float] = Field(default=None, description="""Sensitivity/recall of the model (0.0-1.0)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })
    specificity: Optional[float] = Field(default=None, description="""Specificity of the model (0.0-1.0)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })
    r_squared: Optional[float] = Field(default=None, description="""R-squared value for regression models""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })
    rmse: Optional[float] = Field(default=None, description="""Root mean square error""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })
    auc: Optional[float] = Field(default=None, description="""Area under the ROC curve""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelPerformance']} })


class PBPKCompartment(NamedThing):
    """
    A physiological compartment in a PBPK model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    compartment_type: Optional[PBPKCompartmentEnum] = Field(default=None, description="""Type of physiological compartment""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKCompartment']} })
    volume: Optional[float] = Field(default=None, description="""Volume of the compartment (L)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKCompartment']} })
    blood_flow: Optional[float] = Field(default=None, description="""Blood flow to the compartment (L/h)""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKCompartment']} })
    partition_coefficient: Optional[float] = Field(default=None, description="""Tissue-to-plasma partition coefficient""", json_schema_extra = { "linkml_meta": {'domain_of': ['PBPKCompartment']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PBPKCompartment"] = Field(default="PBPKCompartment", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class DrugProperties(ConfiguredBaseModel):
    """
    Physicochemical and pharmacological properties of a drug in PBPK models.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    molecular_weight: Optional[float] = Field(default=None, description="""Molecular weight (g/mol)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DrugProperties']} })
    logp: Optional[float] = Field(default=None, description="""Lipophilicity (log P)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DrugProperties']} })
    pka: Optional[float] = Field(default=None, description="""Acid dissociation constant""", json_schema_extra = { "linkml_meta": {'domain_of': ['DrugProperties']} })
    protein_binding: Optional[float] = Field(default=None, description="""Fraction bound to plasma proteins (0.0-1.0)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DrugProperties']} })
    clearance: Optional[float] = Field(default=None, description="""Total body clearance (L/h)""", json_schema_extra = { "linkml_meta": {'domain_of': ['DrugProperties']} })


class CrossValidation(ConfiguredBaseModel):
    """
    Cross-validation strategy and results for ML models.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    cv_method: Optional[CrossValidationMethodEnum] = Field(default=None, description="""Type of cross-validation used""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossValidation']} })
    n_folds: Optional[int] = Field(default=None, description="""Number of folds in cross-validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossValidation']} })
    cv_score: Optional[float] = Field(default=None, description="""Average cross-validation score""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossValidation']} })
    cv_std: Optional[float] = Field(default=None, description="""Standard deviation of cross-validation scores""", json_schema_extra = { "linkml_meta": {'domain_of': ['CrossValidation']} })


class MicrofluidicDesign(NamedThing):
    """
    Detailed specification of a microfluidic device design including its architecture, materials, dimensions, and functional features.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['ISO 10991:2023 is the ISO vocabulary for microfluidics. The '
                      'terms here have not been checked against it.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.iso.org/standard/82146.html']})

    architecture_type: Optional[MicrofluidicArchitectureEnum] = Field(default=None, description="""The overall architecture type of the microfluidic device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    number_of_channels: Optional[int] = Field(default=None, description="""Total number of channels in the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    channel_configuration: Optional[list[ChannelConfigurationEnum]] = Field(default=None, description="""Configuration of channels (e.g., parallel, serial, branching)""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    membrane_type: Optional[MembraneTypeEnum] = Field(default=None, description="""Type of membrane used in the device if applicable""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    membrane_pore_size: Optional[float] = Field(default=None, description="""Pore size of the membrane in micrometers""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    membrane_thickness: Optional[float] = Field(default=None, description="""Thickness of the membrane in micrometers""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    interface_type: Optional[list[InterfaceTypeEnum]] = Field(default=None, description="""Type of interface(s) present in the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    channel_dimensions: Optional[list[ChannelDimensions]] = Field(default=None, description="""Dimensions of the channels in the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    material: Optional[list[DeviceMaterialEnum]] = Field(default=None, description="""Materials used to construct the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    surface_treatment: Optional[list[SurfaceCoatingEnum]] = Field(default=None, description="""Surface treatments or coatings applied to the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    flow_control_method: Optional[list[FlowControlMethodEnum]] = Field(default=None, description="""Methods used to control fluid flow in the device""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    sensors_integrated: Optional[list[IntegratedSensorEnum]] = Field(default=None, description="""Sensors integrated into the device for monitoring""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    special_features: Optional[list[str]] = Field(default=None, description="""Additional special features of the device (e.g., valves, mixers, gradient generators)""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicrofluidicDesign']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MicrofluidicDesign"] = Field(default="MicrofluidicDesign", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ChannelDimensions(ConfiguredBaseModel):
    """
    Dimensions of a microfluidic channel
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['ISO 10991:2023 is the ISO vocabulary for microfluidics, '
                      'including microchannels. These dimensions have not been checked '
                      'against it.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'see_also': ['https://www.iso.org/standard/82146.html']})

    channel_name: Optional[str] = Field(default=None, description="""Name or identifier of the channel (e.g., apical, basolateral, vascular)""", json_schema_extra = { "linkml_meta": {'domain_of': ['ChannelDimensions']} })
    width: Optional[float] = Field(default=None, description="""Width of the channel in micrometers""", json_schema_extra = { "linkml_meta": {'domain_of': ['ChannelDimensions']} })
    height: Optional[float] = Field(default=None, description="""Height of the channel in micrometers""", json_schema_extra = { "linkml_meta": {'domain_of': ['ChannelDimensions']} })
    length: Optional[float] = Field(default=None, description="""Length of the channel in millimeters""", json_schema_extra = { "linkml_meta": {'domain_of': ['ChannelDimensions']} })


class MechanicalStimulation(NamedThing):
    """
    Specification of mechanical forces applied to the model system
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    stimulation_type: Optional[list[MechanicalStimulationTypeEnum]] = Field(default=None, description="""Type of mechanical stimulation applied""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    cyclic_stretch_percent: Optional[float] = Field(default=None, description="""Percentage of cyclic stretch applied (if applicable)""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    frequency_hz: Optional[float] = Field(default=None, description="""Frequency of mechanical stimulation in Hertz""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    shear_stress: Optional[float] = Field(default=None, description="""Shear stress applied in dyn/cm²""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    pressure_pascal: Optional[float] = Field(default=None, description="""Pressure applied in Pascals""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    duration_minutes: Optional[float] = Field(default=None, description="""Duration of mechanical stimulation in minutes""", json_schema_extra = { "linkml_meta": {'domain_of': ['MechanicalStimulation']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MechanicalStimulation"] = Field(default="MechanicalStimulation", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Endpoint(NamedThing):
    """
    A biological or chemical process, response or effect that a test method assesses, or that an in silico model predicts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'https://doi.org/10.1787/5ba6777b-en': {'description': 'Method '
                                                                                     'endpoint: '
                                                                                     'Quantitative '
                                                                                     'or '
                                                                                     'quantitative '
                                                                                     'measurable '
                                                                                     'characteristics '
                                                                                     'that '
                                                                                     'serve '
                                                                                     'as '
                                                                                     'indicators '
                                                                                     'of '
                                                                                     'a '
                                                                                     'putatively '
                                                                                     'pathologic '
                                                                                     'process '
                                                                                     'or '
                                                                                     'related '
                                                                                     'biochemical '
                                                                                     'or '
                                                                                     'molecular '
                                                                                     'events, '
                                                                                     'e.g., '
                                                                                     'measured '
                                                                                     'absorbance '
                                                                                     'in '
                                                                                     'a '
                                                                                     'cytotoxicity '
                                                                                     'assay '
                                                                                     'or '
                                                                                     'a '
                                                                                     'skin '
                                                                                     'irritation '
                                                                                     'in '
                                                                                     'vitro '
                                                                                     'method.',
                                                                      'source': 'https://doi.org/10.1787/5ba6777b-en'},
                              'https://doi.org/10.1787/e1f1244b-en': {'description': 'Endpoint: '
                                                                                     'The '
                                                                                     'biological '
                                                                                     'or '
                                                                                     'chemical '
                                                                                     'process, '
                                                                                     'response, '
                                                                                     'or '
                                                                                     'effect, '
                                                                                     'assessed '
                                                                                     'by '
                                                                                     'a '
                                                                                     'test.',
                                                                      'source': 'https://doi.org/10.1787/e1f1244b-en'}},
         'comments': ["This definition is broader than OECD GD 34's, quoted below, in "
                      'one respect: an in silico model predicts an endpoint rather '
                      'than assessing one, and NAMO describes in silico models '
                      'alongside test methods.',
                      'Two senses are in use, and both are quoted below. An endpoint '
                      "can be the process, response or effect itself, which is GD 34's "
                      'sense and the one this class takes; or it can be the measurable '
                      "characteristic that indicates it, which GIVIMP's second edition "
                      'calls a method endpoint and illustrates with "measured '
                      'absorbance in a cytotoxicity assay". The first is what a study '
                      'or a method is about; the second is what an instrument reads. A '
                      'class or slot for the second sense should carry its own name '
                      'rather than reuse this one.',
                      'The endpoint sense of "measurable characteristic that serves as '
                      'an indicator" is close to a biomarker, and GIVIMP\'s wording '
                      'for a method endpoint is a biomarker definition in all but '
                      'name.',
                      'Where the two quoted definitions sit in their sources. The '
                      'first is OECD GD 34, ENV/JM/MONO(2005)14, section "Definitions '
                      'and Glossary". The second is the Guidance Document on Good In '
                      'Vitro Method Practices (GIVIMP), Second Edition, OECD Series on '
                      "Testing and Assessment No. 421 (2025), Glossary. GIVIMP's entry "
                      'reads "Quantitative or quantitative measurable '
                      'characteristics", quoted here as published; "Qualitative or '
                      'quantitative" appears to be intended.',
                      'Three slots name an endpoint and none ranges over this class: '
                      '`Study.endpoints`, `QSARModel.activity_endpoint` and '
                      '`ModelDataSource.endpoints_measured`, each free text in the '
                      "source's own wording. What they should range over, and which "
                      'sense each means, is namo#59.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'source': 'https://doi.org/10.1787/e1f1244b-en'})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Endpoint"] = Field(default="Endpoint", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class BiologicalSystem(NamedThing):
    """
    A native biological system that a model system stands in for: the organism, organ, tissue, cell population or pathway that the model is used to obtain information about. It is the system as it occurs, not a system built or computed to represent it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ["This is the target side of the relation ModelSystem's "
                      'definition names. The two classes are defined against each '
                      'other: a model system is a stand-in, and a biological system is '
                      'what it stands in for. Nothing is both at once in a single '
                      "ModelsRelationship, although one record's biological system can "
                      "be another record's model system, as when an organoid is the "
                      'system a computational model predicts.',
                      '"Native" is not a claim about being healthy, unperturbed or '
                      'human. A diseased human liver, an exposed population and a '
                      'wild-type mouse are each a native biological system when a '
                      'model system is used to stand in for them.',
                      'No ontology term is mapped here. OBI and BFO have no class for '
                      'the target of a modelling relation as such, and binding this to '
                      '"organism", "anatomical structure" or similar would be narrower '
                      'than what the class has to hold.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["BiologicalSystem"] = Field(default="BiologicalSystem", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ModelsRelationship(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    biological_system_modeled: Optional[str] = Field(default=None, description="""The native biological system this model system stands in for. See BiologicalSystem.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelsRelationship']} })
    biological_organization_level: Optional[BiologicalOrganizationLevelEnum] = Field(default=None, description="""The level of biological organization at which the model system stands in for the biological system: the level of what is being modelled, not of what the model system is made of. A hepatocyte monolayer used to study hepatocyte metabolism stands in for the liver at the CELLULAR level, and a perfused liver chip used to study organ clearance stands in for it at the ORGAN level. A model that predicts an outcome in a whole animal or person takes ORGANISM whatever its inputs are.""", json_schema_extra = { "linkml_meta": {'comments': ['Recorded on the relationship, not on the model system or the '
                      'biological system, because one biological system can be '
                      'modelled at several levels and one model system can stand in '
                      'for systems at different levels. Any model system can state it, '
                      'an animal model included.',
                      'Single-valued: where a model spans several levels, as a '
                      'quantitative AOP does from a molecular initiating event to an '
                      'adverse outcome, give the level of the outcome it is used to '
                      'predict. The levels of the intermediate events it measures are '
                      'a matter for what a model measures (namo#59).'],
         'domain_of': ['ModelsRelationship']} })
    is_computed: Optional[bool] = Field(default=None, description="""Indicates whether the model is computed or derived from experimental data.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelsRelationship']} })
    concordance: Optional[ConcordanceResult] = Field(default=None, description="""Metrics used to assess the concordance between the model system and the biological system, such as sensitivity, specificity, and accuracy.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelsRelationship']} })
    structured_concordance: Optional[StructuredConcordanceResult] = Field(default=None, description="""Detailed structured assessment of concordance between the model system and the biological system, with rich metadata and supporting evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelsRelationship']} })


class ConcordanceResult(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    phenotype_overlap: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    molecular_similarity: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    pathway_concordance: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    cell_type_coverage: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    functional_parity: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    reproducibility: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })


class StructuredConcordanceResult(ConfiguredBaseModel):
    """
    Detailed structured assessment of concordance between model and biological systems with rich metadata, evidence, and quantitative measures.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    molecular_similarity: Optional[MolecularSimilarity] = Field(default=None, description="""Detailed assessment of molecular-level similarity including gene expression, protein levels, and metabolic profiles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    pathway_concordance: Optional[PathwayConcordance] = Field(default=None, description="""Assessment of biological pathway conservation and activity levels.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    phenotype_overlap: Optional[PhenotypeOverlap] = Field(default=None, description="""Comparison of phenotypic manifestations between model and biological system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    cell_type_coverage: Optional[CellTypeCoverage] = Field(default=None, description="""Assessment of cell type representation and cellular diversity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    functional_parity: Optional[FunctionalParity] = Field(default=None, description="""Evaluation of functional capabilities and physiological responses.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })
    reproducibility: Optional[ReproducibilityAssessment] = Field(default=None, description="""Assessment of experimental reproducibility and consistency.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ConcordanceResult', 'StructuredConcordanceResult']} })


class MolecularSimilarity(NamedThing):
    """
    Detailed assessment of molecular-level concordance between model and biological systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    similarity_score: Optional[float] = Field(default=None, description="""Quantitative similarity score (0.0-1.0) based on molecular profiles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity']} })
    correlation_coefficient: Optional[float] = Field(default=None, description="""Pearson correlation coefficient for expression profiles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity', 'DoseResponseSimilarity']} })
    differentially_expressed_genes: Optional[list[Gene]] = Field(default=None, description="""List of genes that are differentially expressed in the model system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity']} })
    conserved_genes: Optional[list[Gene]] = Field(default=None, description="""List of genes with conserved expression patterns between model and target.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity']} })
    methodology: Optional[str] = Field(default=None, description="""Description of experimental methods used for molecular comparison.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity', 'FunctionalAssay']} })
    data_source: Optional[str] = Field(default=None, description="""Source of molecular data (e.g., RNA-seq, proteomics, metabolomics).""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity']} })
    statistical_significance: Optional[StatisticalSignificance] = Field(default=None, description="""Statistical measures of significance for the molecular similarity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["MolecularSimilarity"] = Field(default="MolecularSimilarity", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PathwayConcordance(NamedThing):
    """
    Assessment of biological pathway conservation and activity between model and biological systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    pathway_overlap_score: Optional[float] = Field(default=None, description="""Quantitative score (0.0-1.0) representing pathway overlap.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PathwayConcordance']} })
    active_pathways: Optional[list[Pathway]] = Field(default=None, description="""List of biological pathways that are active in both systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PathwayConcordance']} })
    divergent_pathways: Optional[list[Pathway]] = Field(default=None, description="""List of pathways that show different activity patterns.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PathwayConcordance']} })
    pathway_analysis_method: Optional[str] = Field(default=None, description="""Method used for pathway analysis (e.g., GSEA, Over-representation analysis).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PathwayConcordance']} })
    enrichment_statistics: Optional[list[EnrichmentStatistics]] = Field(default=None, description="""Statistical measures of pathway enrichment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PathwayConcordance']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PathwayConcordance"] = Field(default="PathwayConcordance", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class PhenotypeOverlap(NamedThing):
    """
    Comparison of phenotypic manifestations between model and biological systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    phenotype_similarity_score: Optional[float] = Field(default=None, description="""Quantitative score (0.0-1.0) representing phenotypic similarity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PhenotypeOverlap']} })
    shared_phenotypes: Optional[list[PhenotypicFeature]] = Field(default=None, description="""List of phenotypes present in both model and biological system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'PhenotypeEnum'}],
         'domain_of': ['PhenotypeOverlap']} })
    model_specific_phenotypes: Optional[list[PhenotypicFeature]] = Field(default=None, description="""List of phenotypes present only in the model system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'PhenotypeEnum'}],
         'domain_of': ['PhenotypeOverlap']} })
    biological_specific_phenotypes: Optional[list[PhenotypicFeature]] = Field(default=None, description="""List of phenotypes present only in the biological system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'PhenotypeEnum'}],
         'domain_of': ['PhenotypeOverlap']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["PhenotypeOverlap"] = Field(default="PhenotypeOverlap", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class CellTypeCoverage(NamedThing):
    """
    Assessment of cell type representation and cellular diversity between systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    coverage_percentage: Optional[float] = Field(default=None, description="""Percentage of target cell types represented in the model system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeCoverage']} })
    represented_cell_types: Optional[list[Cell]] = Field(default=None, description="""List of cell types present in both model and biological system.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellTypeCoverage']} })
    missing_cell_types: Optional[list[Cell]] = Field(default=None, description="""List of cell types present in biological system but missing in model.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellTypeCoverage']} })
    cell_type_proportions: Optional[list[CellTypeProportion]] = Field(default=None, description="""Quantitative comparison of cell type proportions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeCoverage']} })
    single_cell_method: Optional[str] = Field(default=None, description="""Method used for single-cell analysis (e.g., scRNA-seq, flow cytometry).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeCoverage']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["CellTypeCoverage"] = Field(default="CellTypeCoverage", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class FunctionalParity(NamedThing):
    """
    Evaluation of functional capabilities and physiological responses between systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    functional_similarity_score: Optional[float] = Field(default=None, description="""Quantitative score (0.0-1.0) representing functional similarity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalParity']} })
    conserved_functions: Optional[list[str]] = Field(default=None, description="""List of biological functions conserved between model and biological system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalParity']} })
    impaired_functions: Optional[list[str]] = Field(default=None, description="""List of functions that are impaired or absent in the model system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalParity']} })
    functional_assays: Optional[list[FunctionalAssay]] = Field(default=None, description="""List of functional assays used to assess parity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalParity']} })
    dose_response_similarity: Optional[DoseResponseSimilarity] = Field(default=None, description="""Comparison of dose-response relationships for therapeutic compounds.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalParity']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["FunctionalParity"] = Field(default="FunctionalParity", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class ReproducibilityAssessment(NamedThing):
    """
    Assessment of experimental reproducibility and consistency of the model system.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    reproducibility_score: Optional[float] = Field(default=None, description="""Quantitative score (0.0-1.0) representing reproducibility.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    coefficient_of_variation: Optional[float] = Field(default=None, description="""Coefficient of variation across experimental replicates.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    batch_to_batch_variation: Optional[float] = Field(default=None, description="""Measure of variation between different experimental batches.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    inter_laboratory_consistency: Optional[float] = Field(default=None, description="""Measure of consistency across different laboratories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    replicate_count: Optional[int] = Field(default=None, description="""Number of experimental replicates used in assessment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    quality_control_metrics: Optional[list[QualityControlMetric]] = Field(default=None, description="""List of quality control measures and their values.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ReproducibilityAssessment']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["ReproducibilityAssessment"] = Field(default="ReproducibilityAssessment", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Gene(NamedThing):
    """
    A gene entity with identifiers and expression information.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    gene_symbol: Optional[str] = Field(default=None, description="""Standard gene symbol (e.g., HGNC symbol for human genes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene']} })
    ensembl_id: Optional[str] = Field(default=None, description="""Ensembl gene identifier.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene']} })
    entrez_id: Optional[int] = Field(default=None, description="""NCBI Entrez gene identifier.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene']} })
    fold_change: Optional[float] = Field(default=None, description="""Fold change in expression compared to control or reference.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene']} })
    p_value: Optional[float] = Field(default=None, description="""Statistical p-value for differential expression.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene', 'StatisticalSignificance', 'EnrichmentStatistics']} })
    adjusted_p_value: Optional[float] = Field(default=None, description="""Multiple testing corrected p-value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene', 'StatisticalSignificance']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Gene"] = Field(default="Gene", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class Pathway(NamedThing):
    """
    A biological pathway with activity and enrichment information.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    pathway_database: Optional[str] = Field(default=None, description="""Source database (e.g., KEGG, Reactome, GO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Pathway']} })
    pathway_id: Optional[str] = Field(default=None, description="""Database-specific pathway identifier.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Pathway']} })
    activity_score: Optional[float] = Field(default=None, description="""Quantitative measure of pathway activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Pathway']} })
    enrichment_score: Optional[float] = Field(default=None, description="""Statistical enrichment score for the pathway.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Pathway', 'EnrichmentStatistics']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["Pathway"] = Field(default="Pathway", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class StatisticalSignificance(ConfiguredBaseModel):
    """
    Statistical measures of significance for molecular comparisons.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    p_value: Optional[float] = Field(default=None, description="""Statistical p-value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene', 'StatisticalSignificance', 'EnrichmentStatistics']} })
    adjusted_p_value: Optional[float] = Field(default=None, description="""Multiple testing corrected p-value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene', 'StatisticalSignificance']} })
    confidence_interval_lower: Optional[float] = Field(default=None, description="""Lower bound of confidence interval.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StatisticalSignificance']} })
    confidence_interval_upper: Optional[float] = Field(default=None, description="""Upper bound of confidence interval.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StatisticalSignificance']} })
    statistical_test: Optional[str] = Field(default=None, description="""Name of statistical test used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StatisticalSignificance']} })


class EnrichmentStatistics(ConfiguredBaseModel):
    """
    Statistical measures for pathway enrichment analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    enrichment_score: Optional[float] = Field(default=None, description="""Quantitative enrichment score.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Pathway', 'EnrichmentStatistics']} })
    p_value: Optional[float] = Field(default=None, description="""Statistical p-value for enrichment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Gene', 'StatisticalSignificance', 'EnrichmentStatistics']} })
    q_value: Optional[float] = Field(default=None, description="""False discovery rate corrected p-value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EnrichmentStatistics']} })
    genes_in_pathway: Optional[int] = Field(default=None, description="""Number of genes in the pathway.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EnrichmentStatistics']} })
    genes_in_dataset: Optional[int] = Field(default=None, description="""Number of genes from dataset found in pathway.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EnrichmentStatistics']} })


class CellTypeProportion(ConfiguredBaseModel):
    """
    Quantitative comparison of cell type proportions between systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    cell_type: Optional[Cell] = Field(default=None, description="""One cell type, as a Cell Ontology term: the cell type a ratio, a proportion or a cell population is about.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeEnum'}],
         'domain_of': ['CellPopulation', 'CellRatio', 'CellTypeProportion']} })
    model_proportion: Optional[float] = Field(default=None, description="""Proportion of this cell type in the model system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeProportion']} })
    biological_proportion: Optional[float] = Field(default=None, description="""Proportion of this cell type in the biological system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeProportion']} })
    proportion_ratio: Optional[float] = Field(default=None, description="""Ratio of model to biological proportions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellTypeProportion']} })


class FunctionalAssay(NamedThing):
    """
    A functional assay used to assess biological capabilities: a process that produces information about the model system by examining it, together with the result it produced.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'alt_descriptions': {'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl': {'description': 'A '
                                                                                                       'planned '
                                                                                                       'process '
                                                                                                       'that '
                                                                                                       'has '
                                                                                                       'the '
                                                                                                       'objective '
                                                                                                       'to '
                                                                                                       'produce '
                                                                                                       'information '
                                                                                                       'about '
                                                                                                       'a '
                                                                                                       'material '
                                                                                                       'entity '
                                                                                                       '(the '
                                                                                                       'evaluant) '
                                                                                                       'by '
                                                                                                       'examining '
                                                                                                       'it.',
                                                                                        'source': 'http://purl.obolibrary.org/obo/obi/2026-11-03/obi.owl'},
                              'https://doi.org/10.1787/5ba6777b-en': {'description': 'Assay: '
                                                                                     'A '
                                                                                     'defined '
                                                                                     'laboratory '
                                                                                     'procedure '
                                                                                     'for '
                                                                                     'qualitatively '
                                                                                     'or '
                                                                                     'quantitatively '
                                                                                     'measuring '
                                                                                     'the '
                                                                                     'presence '
                                                                                     'or '
                                                                                     'amount '
                                                                                     'or '
                                                                                     'the '
                                                                                     'functional '
                                                                                     'activity '
                                                                                     'of '
                                                                                     'a '
                                                                                     'target '
                                                                                     'or '
                                                                                     'analyte. '
                                                                                     'An '
                                                                                     'assay '
                                                                                     'can '
                                                                                     'be '
                                                                                     'considered '
                                                                                     'as '
                                                                                     'a '
                                                                                     'technical '
                                                                                     'operation '
                                                                                     'that '
                                                                                     'consists '
                                                                                     'of '
                                                                                     'determination '
                                                                                     'of '
                                                                                     'one '
                                                                                     'or '
                                                                                     'more '
                                                                                     'characteristics '
                                                                                     'of '
                                                                                     'a '
                                                                                     'given '
                                                                                     'product, '
                                                                                     'process '
                                                                                     'or '
                                                                                     'service '
                                                                                     'according '
                                                                                     'to '
                                                                                     'a '
                                                                                     'specified '
                                                                                     'procedure.',
                                                                      'source': 'https://doi.org/10.1787/5ba6777b-en'},
                              'https://doi.org/10.1787/e1f1244b-en': {'description': 'Test '
                                                                                     '(or '
                                                                                     'assay): '
                                                                                     'An '
                                                                                     'experimental '
                                                                                     'system '
                                                                                     'used '
                                                                                     'to '
                                                                                     'obtain '
                                                                                     'information '
                                                                                     'on '
                                                                                     'the '
                                                                                     'adverse '
                                                                                     'effects '
                                                                                     'of '
                                                                                     'a '
                                                                                     'substance. '
                                                                                     'Used '
                                                                                     'interchangeably '
                                                                                     'with '
                                                                                     'assay.',
                                                                      'source': 'https://doi.org/10.1787/e1f1244b-en'}},
         'close_mappings': ['OBI:0000070'],
         'comments': ['NAMO uses "assay" in the sense of the measuring process within '
                      "a test method, which is OBI's sense and GIVIMP's.",
                      'Sources differ on the term, and both senses are current. OECD '
                      'GD 34 makes "assay" a synonym of test method. GIVIMP\'s second '
                      'edition carries both senses at once: its "assay" is a '
                      'laboratory procedure for measuring a target or analyte, while '
                      'its "testing method" is "also known as assay". So a source that '
                      'calls its whole method an assay, as ToxCast and the OECD Test '
                      'Guidelines do, is using the term in the other sense; in NAMO '
                      'that is a model system, not a FunctionalAssay.',
                      'This class is not mapped to OBI:0000070, although its '
                      "definition is drawn from it and quotes it below. OBI's assay is "
                      'the planned process alone, while this class carries '
                      '`assay_result`, `reference_value` and `units` as well, so it is '
                      'a measurement together with its result. Whether the result '
                      'belongs here, and whether a name such as functional measurement '
                      'or functional readout would say what it holds, is namo#113.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    assay_type: Optional[str] = Field(default=None, description="""Type of functional assay (e.g., TEER, permeability, metabolic activity).""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalAssay']} })
    assay_result: Optional[float] = Field(default=None, description="""Quantitative result of the assay.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalAssay']} })
    reference_value: Optional[float] = Field(default=None, description="""Reference or control value for comparison.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalAssay']} })
    units: Optional[str] = Field(default=None, description="""Units of measurement for the assay result.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FunctionalAssay']} })
    methodology: Optional[str] = Field(default=None, description="""Detailed methodology for the assay.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity', 'FunctionalAssay']} })
    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })
    type: Literal["FunctionalAssay"] = Field(default="FunctionalAssay", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['NamedThing']} })


class DoseResponseSimilarity(ConfiguredBaseModel):
    """
    Comparison of dose-response relationships between model and biological systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    correlation_coefficient: Optional[float] = Field(default=None, description="""Correlation coefficient between dose-response curves.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularSimilarity', 'DoseResponseSimilarity']} })
    ec50_ratio: Optional[float] = Field(default=None, description="""Ratio of EC50 values between model and biological system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseResponseSimilarity']} })
    max_response_ratio: Optional[float] = Field(default=None, description="""Ratio of maximum responses between systems.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseResponseSimilarity']} })
    compound_tested: Optional[str] = Field(default=None, description="""Name of compound used in dose-response testing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseResponseSimilarity']} })


class QualityControlMetric(ConfiguredBaseModel):
    """
    A quality control measure and its associated value.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    metric_name: Optional[str] = Field(default=None, description="""Name of the quality control metric.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualityControlMetric']} })
    metric_value: Optional[float] = Field(default=None, description="""Value of the quality control metric.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualityControlMetric']} })
    threshold: Optional[float] = Field(default=None, description="""Acceptable threshold for this metric.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualityControlMetric']} })
    pass_fail_status: Optional[bool] = Field(default=None, description="""Whether this metric passes quality control criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualityControlMetric']} })


class Reference(ConfiguredBaseModel):
    """
    A literature reference with identifier and title for citing published work.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    id: str = Field(default=..., description="""Persistent identifier for the reference (DOI, PMID, PMCID, etc.)""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'implements': ['dcterms:references']} })
    title: str = Field(default=..., description="""Title of the referenced publication or dataset. Checked against the title the publisher or PubMed gives for the reference's id.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference'], 'slot_uri': 'dcterms:title'} })
    authors: Optional[list[str]] = Field(default=None, description="""Authors of the publication""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })
    journal: Optional[str] = Field(default=None, description="""Journal or publication venue""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })
    year: Optional[int] = Field(default=None, description="""Publication year""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference']} })
    url: Optional[str] = Field(default=None, description="""URL to access the publication""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference', 'Database', 'DatabaseEntry']} })


class Database(ConfiguredBaseModel):
    """
    A database, catalogue or registry outside NAMO, named so that a record can point at it. It says which database is meant and where to find it. A description of the database itself, such as what it covers, who maintains it and how it is accessed, belongs in the database's record in the NAMs Registry, which `registry_id` names.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    name: str = Field(default=..., description="""The database's name, as the database gives it, e.g. CAMERA.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity']} })
    url: Optional[str] = Field(default=None, description="""The database's home page.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference', 'Database', 'DatabaseEntry']} })
    registry_id: Optional[str] = Field(default=None, description="""The database's id in the NAMs Registry (https://github.com/monarch-initiative/nams-registry), which keeps one record for each database in its `resources/` folder, e.g. camera. Leave it out for a database the NAMs Registry has no record for. It lets two records be seen to name the same database when they spell its name differently.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Database']} })


class DatabaseEntry(ConfiguredBaseModel):
    """
    One entry for a model system in a database that holds it: which database, the entry's identifier and page there, and what the database calls it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['An entry is a listing of the model system itself. A database '
                      'whose data a model system was compared against, or was built '
                      'from, is not one of its entries.',
                      'A database of test methods lists a method and not the system '
                      'the method runs on. Its entry is recorded on the model system '
                      'the method uses.',
                      "A vendor's catalogue page for a product is not an entry, and "
                      'neither is the place a curator came across the model system.'],
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    database: Database = Field(default=..., description="""The database that holds the entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatabaseEntry']} })
    entry_id: Optional[str] = Field(default=None, description="""The database's own identifier for the entry, written as the database writes it, e.g. 288. Leave it out for a database that gives its entries no identifier.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatabaseEntry']} })
    url: Optional[str] = Field(default=None, description="""The entry's page in the database.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Reference', 'Database', 'DatabaseEntry']} })
    name_in_database: Optional[str] = Field(default=None, description="""The entry's title as the database gives it. It can differ from the model system's `name`, and from the title another database gives the same model system.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DatabaseEntry']} })


class BiolinkEntity(ConfiguredBaseModel):
    """
    Abstract parent for NAMO classes that stand in for a class in the Biolink Model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True, 'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class OrganismTaxon(BiolinkEntity):
    """
    A classification of a set of organisms. Can also be used to represent strains or subspecies.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:OrganismTaxon',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['NCBITaxon', 'MESH']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class Cell(BiolinkEntity):
    """
    The basic structural and functional unit of all organisms. Includes the plasma membrane and any external encapsulating structures such as the cell wall and cell envelope.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:Cell',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['CL', 'UBERON', 'NCIT', 'MESH']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class GrossAnatomicalStructure(BiolinkEntity):
    """
    An anatomical structure that has more than one cell as a part.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:GrossAnatomicalStructure',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['UBERON', 'NCIT', 'MESH']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class Disease(BiolinkEntity):
    """
    Introduced to track the disease of the tissue a model's cells came from (donor_disease).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:Disease',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['MONDO']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class PhenotypicFeature(BiolinkEntity):
    """
    A combination of entity and quality that makes up a phenotyping statement.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:PhenotypicFeature',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['HP', 'MP', 'UPHENO']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class LifeStage(BiolinkEntity):
    """
    A stage of development or growth of an organism, including post-natal adult stages.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:LifeStage',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['HsapDv', 'MmusDv', 'UBERON']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class EnvironmentalExposure(BiolinkEntity):
    """
    A discrete event type where an organism is exposed to an environmental condition.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:EnvironmentalExposure',
         'from_schema': 'https://w3id.org/monarch-initiative/namo',
         'id_prefixes': ['ECTO', 'ENVO']})

    id: str = Field(default=..., description="""A unique identifier for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Reference', 'BiolinkEntity'],
         'slot_uri': 'schema:identifier'} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'KeyEventReference', 'Database', 'BiolinkEntity'],
         'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'BiolinkEntity'], 'slot_uri': 'schema:description'} })


class QuantityValue(ConfiguredBaseModel):
    """
    A value of an attribute that is quantitative and measurable, expressed as a combination of a unit and a numeric value. Biolink models this as an annotation rather than a named thing, so it has no identifier and is inlined by value.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'biolink:QuantityValue',
         'from_schema': 'https://w3id.org/monarch-initiative/namo'})

    has_numeric_value: Optional[float] = Field(default=None, description="""The numeric portion of the quantity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue'], 'slot_uri': 'biolink:has_numeric_value'} })
    has_unit: Optional[str] = Field(default=None, description="""The unit of measurement, as a UO CURIE.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue'], 'slot_uri': 'biolink:has_unit'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Dataset.model_rebuild()
NamedThing.model_rebuild()
Study.model_rebuild()
ModelSystem.model_rebuild()
AnimalModel.model_rebuild()
CellularSystem.model_rebuild()
TwoDCellCulture.model_rebuild()
ThreeDCellCulture.model_rebuild()
AirLiquidInterfaceCulture.model_rebuild()
CoCulture.model_rebuild()
Organoid.model_rebuild()
MicrophysiologicalSystem.model_rebuild()
OrganOnChip.model_rebuild()
TissueOnChip.model_rebuild()
CellFreeSystem.model_rebuild()
BiochemicalAssay.model_rebuild()
PeptideReactivityAssay.model_rebuild()
SimulatedFluidSystem.model_rebuild()
PhysicochemicalAssay.model_rebuild()
ExplantSystem.model_rebuild()
PrecisionCutTissueSlice.model_rebuild()
InSilicoModel.model_rebuild()
QSARModel.model_rebuild()
MolecularModel.model_rebuild()
PBPKModel.model_rebuild()
DigitalTwin.model_rebuild()
MLModel.model_rebuild()
KineticModel.model_rebuild()
LogicalModel.model_rebuild()
AgentBasedModel.model_rebuild()
BiomechanicalModel.model_rebuild()
RuleBasedModel.model_rebuild()
BayesianNetworkModel.model_rebuild()
ComputationalFluidDynamicsModel.model_rebuild()
CompartmentalPKModel.model_rebuild()
MetabolicModel.model_rebuild()
QuantitativeKERModel.model_rebuild()
QuantitativeAOPModel.model_rebuild()
UnclassifiedModelSystem.model_rebuild()
Protocol.model_rebuild()
ProtocolStep.model_rebuild()
ProtocolReagent.model_rebuild()
DerivationProtocol.model_rebuild()
TestMethodProtocol.model_rebuild()
CellPopulation.model_rebuild()
CellRatio.model_rebuild()
ModelDataSource.model_rebuild()
KeyEventReference.model_rebuild()
ModelPerformance.model_rebuild()
PBPKCompartment.model_rebuild()
DrugProperties.model_rebuild()
CrossValidation.model_rebuild()
MicrofluidicDesign.model_rebuild()
ChannelDimensions.model_rebuild()
MechanicalStimulation.model_rebuild()
Endpoint.model_rebuild()
BiologicalSystem.model_rebuild()
ModelsRelationship.model_rebuild()
ConcordanceResult.model_rebuild()
StructuredConcordanceResult.model_rebuild()
MolecularSimilarity.model_rebuild()
PathwayConcordance.model_rebuild()
PhenotypeOverlap.model_rebuild()
CellTypeCoverage.model_rebuild()
FunctionalParity.model_rebuild()
ReproducibilityAssessment.model_rebuild()
Gene.model_rebuild()
Pathway.model_rebuild()
StatisticalSignificance.model_rebuild()
EnrichmentStatistics.model_rebuild()
CellTypeProportion.model_rebuild()
FunctionalAssay.model_rebuild()
DoseResponseSimilarity.model_rebuild()
QualityControlMetric.model_rebuild()
Reference.model_rebuild()
Database.model_rebuild()
DatabaseEntry.model_rebuild()
BiolinkEntity.model_rebuild()
OrganismTaxon.model_rebuild()
Cell.model_rebuild()
GrossAnatomicalStructure.model_rebuild()
Disease.model_rebuild()
PhenotypicFeature.model_rebuild()
LifeStage.model_rebuild()
EnvironmentalExposure.model_rebuild()
QuantityValue.model_rebuild()
