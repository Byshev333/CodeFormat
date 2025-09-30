#!/bin/bash

num=0

while read -r line; do
    data_path=$(echo "$line" | jq -r '.path')
    file_ext="${data_path##*.}"

    if [ "$file_ext" == "css" ]; then
        num=$((num+1))
        sample=$(echo "$line" | jq -r '.content')
        file_path="input.${file_ext}"

        echo "$sample" | prettier --stdin-filepath "$file_path" --parser "typescript" > formatted_code.txt

        formatted_code=$(cat formatted_code.txt)
    fi
done < <(jq -c '.[]' '/nlp_group/liupeng15/github/download/content/github000000004999.json')

echo "Number of processed CSS files: $num"
