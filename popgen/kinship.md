# Kinship

Kinship coefficients use identity by descent (IBD) to identify shared segments of DNA between samples. One method to delineate first and second-degree relationships (ie. parents, siblings) in sequenced samples is using the KING-robust kinship estimator, 
implemented in PLINK2.0. 

A dataset of several populations does not have to be paritioned to run this comparison. However, the input dataset should be 1) filtered for genotype missingness (ideally 5-10%) 2) not pruned for linkage disequilibrium and 3) not filtered by minor allele frequency


## Prepare a .vcf file
```
# filtered for GQ score (> 20), depth (10 < x < 50), and biallelic SNPs
# remove outgroup samples
bcftools view -s ^SCHREY004,SCHREY104,SCHREY152,SCHREY176 --force-samples \
  -Oz -o wgs89.noout.10FMISS.minDP10.maxDP50.GQ20.biallelic.snps.tags.vcf.gz \
  wgs89.10FMISS.minDP10.maxDP50.GQ20.biallelic.snps.tags.vcf.gz
```

## Generate a kinship matrix
```
# load plink2
module load plink

# generate a psam file from the .vcf file
plink2 --vcf wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20.biallelic.snps.tags.vcf.gz --make-pgen \
  --out wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20

# run KING
plink2 --pfile wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20 --make-king-table --out kinship
```

This generates a table of estimated kinship (`kinship.kin0`) among the samples. PLINK2 has additional flags for filtering out samples above a threshold of kinship. Alternatively, the kinship coefficients above a threshold can be identfied and printed in the terminal using `awk`

```
awk '$6 > 0.48' kinship.kin0
# #IID1	IID2	NSNP	HETHET	IBS0	KINSHIP
# EEL32	EEL18	330848	0.0407831	0	0.484279
```

```
# although not advised by the KING manual, an LD pruned (r2=0.5 10kb window) and
#     MAF filtered (maf > 0.05) dataset still identified the same samples in a whole genome dataset

awk '$6 > 0.48' kinship.kin0
# #IID1	IID2	NSNP	HETHET	IBS0	KINSHIP
# EEL32	EEL18	20299	0.260407	0	0.493962
```

#### KING scale

The KING values are scaled to 0.5 (instead of 1) being identical twins. These are ideal values and real samples with be near these values. 
"It is conventional to use a cutoff of ~0.354 (the geometric mean of 0.5 and 0.25) to screen for monozygotic twins and duplicate samples, ~0.177 to add first-degree relations, etc." (https://www.cog-genomics.org/plink/2.0/distance)
| Relationship  |  Degree | PIHAT | KING kinship |
| -------- | ------- | -------- | ------- |
| Unrelated |	- | 0	|  0 |
| Parent–offspring | 1st | 0.5 | 0.25 |
| Full siblings | 1st	| 0.5	| 0.25 |
| Half-siblings | 2nd | 0.25 | 0.125 |
| Grandparent–grandchild | 2nd | 0.25	| 0.125 |
| Uncle/aunt–niece/nephew	| 2nd | 0.25 | 0.125 |
| First cousins	| 3rd |	0.125	| 0.0625 |
| Identical (MZ) twins (or duplicate DNA sample) | - | 1 | 0.5 |

## Plot a heatmap

```

```

---

Documentation: https://www.kingrelatedness.com/manual.shtml

Tutorial: https://cloufield.github.io/GWASTutorial/04_Data_QC/#ibd-pi_hat-kinship-coefficient 

Citations

Manichaikul, A., Mychaleckyj, J. C., Rich, S. S., Daly, K., Sale, M., & Chen, W. M. (2010). Robust relationship inference in genome-wide association studies. Bioinformatics, 26(22), 2867-2873.
