## Help! I think a sample was mislabelled.

If you have plotted your population of samples and find discrepancies in phylogenetic relationships, this could be due to sample mislabelling.

Here is what the sample has (likely) gone through already:
1. DNA extraction, library preparation and sequencing
3. Demutiplexing
4. Trimming, (maybe) concatenating, and aligning reads to a reference

So, let's retrace our steps, starting at the beginning.

---

### 0. Note patterns in phylogeny or admixture
Before tracing your steps, note the 'problem' samples and any associations you can make based on the analyses you have run.

### 1. Review lab notes
Are there multiple 'problem' samples from the same batch/day?

### 2. Review sequencing sample sheet
Are barcodes switched? Do barcodes on the sample sheet match your lab notes?
Are there many Undetermined reads? 

### 3. Rerun bioinformatic steps a-fresh
If all previous checks have been verified, use the raw .fastq files and redo your pipeline. Check intermediary steps in your pipeline(s) for mixups.





## Testing for duplicates, replicates, or kinship

#### Compare sequence content of 2 sequence files 
In this situation, I believe a sample was mislabelled, sequencing a sample that I already have DNA sequence data for. But, I cannot use the header information because the sequences were produced using different methods and libraries. 
To compare the sequence content, I can reduce the DNA sequences into 'sketches' and look at pairwise distances.

```
module load mash

# concatenate R1 and R2 and pipe that output into mash sketch
cat ../../01_trim_galore/CLPT1259/CLPT1259_R1.trim.fq.gz \
  ../../01_trim_galore/CLPT1259/CLPT1259_R2.trim.fq.gz | \
  mash sketch -m 2 -I CLPT1259 -o CLPT1259 -

# mash sketch hifi reads
mash sketch ../../../genome/00_raw/Pegre-CLP3001/WGS/Muscle/2026_03_27_UDel_PacBio_HiFi/Pegre-CLP3001_WGS_muscle_hifi.fastq \
  -I CLP3001 -o CLP3001 -

# compare distances of the sketches
mash dist CLP3001.msh CLPT1259.msh
```



