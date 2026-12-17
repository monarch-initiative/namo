# How organisations define NAMs

NAMO's scope is the 3Rs: the Replacement, Reduction and Refinement of animal use (see the [home page](../index.md)). "NAM" is defined differently by each organisation that uses it, so this page sets their definitions side by side to show where NAMO's scope sits among them.

Each organisation defines NAMs for its own remit. A regulator of chemicals defines them for chemical hazard and risk assessment, and a research funder for biomedical research. One organisation's definition therefore says how that organisation uses the term, not where the field's boundary lies.

- Every quote is in [nam-definitions.yaml](https://github.com/monarch-initiative/namo/blob/main/docs/background/nam-definitions.yaml), with the page it comes from, and is checked against that page by `just test`.
- Sources were read on 2026-12-16. Definitions change: EPA says of its own that "The definition of NAMs has evolved over time."

## Comparison

| Source | What NAMs are for | Where the line on animals falls |
|---|---|---|
| [NIH Complement-ARIE](https://www.grants.nih.gov/grants/guide/rfa-files/RFA-RM-24-010.html) (RFA-RM-24-010) | "intended to more accurately model human biology, and … enable improved disease models, including toxicology as well as complex human-relevant models" | "laboratory (in vitro and in chemico) or computer-based (in silico) research approaches" that "complement animal models in biomedical research" |
| [NIH ACD Working Group](https://acd.od.nih.gov/working-groups/novel-alternatives.html) ([report, December 2023](working-group-report.md)) | "enhancing understanding of the human system and for more effectively treating human conditions" | Methods that "can potentially reduce reliance on animal model systems for specific types of studies" |
| [FDA](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams) | "to assess the safety, efficacy, and quality of drugs, biologics, and other FDA-regulated products"; to "evaluate immunogenicity, toxicity, and pharmacodynamics in humans" | "reducing or replacing animal use" |
| [NCAC NAMs Glossary](https://acceleratecures.org/glossary) | "chemical hazard characterization, risk assessment, pharmacology profiling, and drug development" | "avoiding or reducing reliance on traditional animal testing" |
| [ICCVAM](https://ntp.niehs.nih.gov/iccvamreport/2025/about/01-iccvam-purpose) (Biennial Report 2025) | "can be used to obtain information about chemical hazards and risk assessments" | "any technology, methodology, approach, or combination of these that support the 3Rs" |
| [EPA](https://www.epa.gov/chemical-research/epa-new-approach-methods-efforts-reduce-use-vertebrate-animals-chemical-testing) | "that can be used to provide information on chemical hazard and risk assessment" | "any non-vertebrate animal technology, methodology, approach, or combination thereof" |
| [EFSA](https://www.efsa.europa.eu/en/topics/new-approach-methodologies-nams) | "used in hazard and risk assessments" | "any non-animal approach, methodology, technology or combination of these" |
| [NC3Rs](https://nc3rs.org.uk/replacement-its-all-name) | "We use the term new approach methodologies specifically to refer to full and partial replacement approaches for assessing chemical or drug toxicity" | Full and partial replacement. [Partial replacement](https://nc3rs.org.uk/who-we-are/3rs) "includes the use of some animals that, based on current scientific thinking, are not considered capable of experiencing suffering." |

The acronym itself varies. The ACD Working Group writes "Novel Alternative Methods" and notes that NAMs are "sometimes defined as New Approach Methodologies, Non-Animal Methods, or New Alternative Methods". The NC3Rs separates the two most common readings: "non-animal methods and new approach methodologies".

## What the comparison shows

**Purpose.** NAMs are not limited to toxicology. NIH, FDA and the NCAC glossary use the term for disease models, pharmacology, efficacy and the study of human biology. The organisations that tie NAMs to chemical hazard and risk assessment (EPA, EFSA, ICCVAM) are those whose remit is chemical safety, and the NC3Rs says the toxicity restriction is its own usage.

**Animals.** This is where the definitions differ most. From narrowest to widest:

1. **Non-animal only**: EFSA.
2. **Laboratory and computer-based methods that complement animal models**: NIH Complement-ARIE.
3. **Non-vertebrate**: EPA, which leaves invertebrates in.
4. **Full and partial replacement**: NC3Rs, which admits animals not considered capable of suffering.
5. **Reducing reliance on animals**: the ACD Working Group, FDA and the NCAC glossary.
6. **Anything that supports the 3Rs**: ICCVAM.

Only ICCVAM defines NAMs by the 3Rs as a whole, which is the scope NAMO takes.

## What this means for NAMO

NAMO's class `NAMModel` is defined as a model system "that does not involve the use of animals", the narrowest reading above. Reduction and Refinement mostly concern methods that still use animals, so a 3Rs scope does not fit that definition. Two questions follow, to be settled in NAMO's issues:

- Does "NAM" in NAMO mean new approach methodology or non-animal method?
- Should whether a method is a NAM depend on its class (no animals), or on what it contributes (which of the 3Rs it serves)?

## Not covered

- **OECD** and **EURL ECVAM**: no single definition of NAMs was found from either.
- **EPA's earlier definition under TSCA**, reported elsewhere as "alternative test methods and strategies to reduce, refine, or replace vertebrate animals": not yet checked against an EPA document, so it is not quoted here.
