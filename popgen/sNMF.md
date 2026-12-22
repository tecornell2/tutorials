# sNMF and MapMixture

Sparse non-negative factorization (sNMF) is a method used to estimates ancestry coefficients from population genomic data. It is similar to ADMXITURE and STRUCTURE, 
but computationally less intensive. sNMF algorithms use non-negative factorization and least-squares optimization, and they allow for departures from traditional 
population genetic assumptions.

1. Filter .vcf file

3. Run sNMF to determine K-cluster
```sh
module load anaconda3/2023.09-0
source activate LEA

# Rscript sNMF_model2.1.R <file.vcf> <K_val>
Rscript sNMF_model2.1.R --cpus 8 subset.recode.vcf 10
```
Read output .pdf

3. Generate the Map Mixture files
```sh
Rscript ../../Make_MapMixture_Files2.R *snmfProject 5 popmap_geog_subset.txt
```

5. Run plotting script
```sh
Rscript ../../MapMixture3.R Admixture_Dataframe.csv \
  sites_subset.csv -p colors.txt -s site_order.txt -f both --outfile map3.pdf
```

