# sNMF and MapMixture

Sparse non-negative factorization (sNMF) is a method used to estimates ancestry coefficients from population genomic data. It is similar to ADMXITURE and STRUCTURE, 
but computationally less intensive. sNMF algorithms use non-negative factorization and least-squares optimization, and they allow for departures from traditional 
population genetic assumptions.

1. **Prepare .vcf file**

Hard filter input .vcf file for biallelic SNPs, pruned for linkage disequilibrium and filtered for minor allele frequency, genotypes missingness, and depth. This can be done using command-line tools such as PLINK2.0, vcftools, or bcftools.

3. **Run sNMF to determine K-cluster**
```sh
module load r
module load anaconda3/2023.09-0
source activate LEA

# Rscript sNMF_model2.1.R <file.vcf> <K_val>
Rscript sNMF_model2.1.R --cpus 8 subset.recode.vcf 10
```
Read output .pdf

3. **Generate the Map Mixture files**
```sh
# Rscript Make_MapMixture_Files2.R <.snmfProject file> <optimal K_val> <popmap .txt file>
Rscript ../../Make_MapMixture_Files2.R *.snmfProject 5 popmap_geog_subset.txt
```

5. **Plot admixture**
```sh
Rscript ../../MapMixture3.R Admixture_Dataframe.csv \
  sites_subset.csv -p colors.txt -s site_order.txt -f both --outfile map3.pdf
```
---

### Set-up
```sh
module load anaconda3/2023.09-0
conda create -n LEA -c conda-forge -c bioconda bioconductor-lea

# if you cannot successfully install the sf package in R, create a new conda envr for it
conda create -n sf -c conda-forge r-base r-sf

```
---

#### References
Eric Frichot, François Mathieu, Théo Trouillon, Guillaume Bouchard, Olivier François, Fast and Efficient Estimation of Individual Ancestry Coefficients, Genetics, Volume 196, Issue 4, 1 April 2014, Pages 973–983, https://doi.org/10.1534/genetics.113.160572
