#!/bin/bash

# split -l 5091 /mmu_nlp_ssd/liupeng15/github/to_baixue/github.0611.300w.json -d -a 3 /mmu_nlp_ssd/liupeng15/github/to_baixue/0611_300w/github_
# for file in /mmu_nlp_ssd/liupeng15/github/to_baixue/0611_300w/github_*; do
#     mv "$file" "$file.txt"
# done


find /mmu_nlp_ssd/liupeng15/github/to_baixue/0611_300w/*.txt > data_files.txt
split -l 100 /mmu_nlp_ssd/baixue05/LLM/CodeData/data_files.txt -d -a 1 /mmu_nlp_ssd/baixue05/LLM/CodeData/data_files_
for file in /mmu_nlp_ssd/baixue05/LLM/CodeData/data_files_*; do
    mv "$file" "$file.txt"
done