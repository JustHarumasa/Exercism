"""Functions for developing a targeted therapy for a rare type of cancer by RNA Interference."""


def to_rna(dna_strand: str) -> str:
    """Determine the RNA complement of a given DNA sequence."""
    return dna_strand.translate(str.maketrans("GCTA", "CGAU"))