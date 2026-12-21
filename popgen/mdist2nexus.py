# Custom Python script to reformat PLINK2.0 distance matrices (.mdist and .mdist.id) into NEXUS format 
# Generated with the assistance of Google Gemini (Google, accessed December 21, 2026)

import sys

def convert_to_nexus(prefix, output_file):
    id_file = f"{prefix}.mdist.id"
    dist_file = f"{prefix}.mdist"

    # Read sample IDs (takes the 2nd column, IID; change to parts[0] for FID)
    with open(id_file, 'r') as f:
        taxa = [line.strip().split()[-1] for line in f if line.strip()]

    # Read distance matrix rows
    with open(dist_file, 'r') as f:
        matrix = [line.strip().split() for line in f if line.strip()]

    n_taxa = len(taxa)
    if len(matrix) != n_taxa:
        raise ValueError(f"Mismatch: {n_taxa} IDs found, but {len(matrix)} rows in matrix.")

    # Detect if matrix is lower-triangular or full square
    is_lower = len(matrix[0]) == 1
    triangle_type = "LOWER" if is_lower else "BOTH"

    # Write NEXUS output
    with open(output_file, 'w') as out:
        out.write("#NEXUS\n\n")
        out.write("BEGIN TAXA;\n")
        out.write(f"    DIMENSIONS NTAX={n_taxa};\n")
        out.write("    TAXLABELS\n")
        for taxon in taxa:
            out.write(f"        '{taxon}'\n")
        out.write("    ;\n")
        out.write("END;\n\n")

        out.write("BEGIN DISTANCES;\n")
        out.write(f"    FORMAT TRIANGLE={triangle_type} DIAGONAL LABELS;\n")
        out.write("    MATRIX\n")
        for taxon, row in zip(taxa, matrix):
            out.write(f"        '{taxon}'    {' '.join(row)}\n")
        out.write("    ;\n")
        out.write("END;\n")

    print(f"Successfully converted {n_taxa} taxa to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python plink_to_nexus.py <plink_prefix> <output.nex>")
        sys.exit(1)
    convert_to_nexus(sys.argv[1], sys.argv[2])
