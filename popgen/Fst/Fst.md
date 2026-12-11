# Fst

```sh
# make pfile
plink2 --vcf wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20.biallelic.snps.tags.vcf.gz \
  --make-pgen --out wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20

# calculate Fst using Weir & Cockerham (1984)
plink2 --pfile wgs89.noout.prune05.maf05.10FMISS.minDP10.maxDP50.GQ20 --pheno popmap_spp.txt \
  --fst POP method=wc ids=similis onocrepis egregius insularis lividus --out fst_results
```
