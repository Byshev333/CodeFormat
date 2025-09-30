

import os
import json
from pathlib import Path
import argparse
import subprocess
import logging
    

if __name__ == '__main__':

    root_directory = "/nlp_group/liupeng15/github/download/content/github000000004998.json"
    format_directory = "/nlp_group/liupeng15/github/download/content_format_0427/github000000004998_format.json"

        
    with open(root_directory, 'r') as fr1, open(format_directory, 'r') as fr2:
        num = 0
        output_dir = './example/check'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        for line1, line2 in zip(fr1, fr2):
            line1 = json.loads(line1)
            line2 = json.loads(line2)
            data_path1 = Path(line1['path'])
            data_path2 = Path(line2['path'])
            if num > 10:
                break

            num += 1
            sample1 = line1['content']
            sample2 = line2['content']

            output_file = output_dir + '/' + data_path1.name
            with open(output_file, 'w') as fw:
                fw.write(sample1)  

            output_file_format = output_dir + '/' + data_path2.stem + 'format' + data_path2.suffix 
            with open(output_file_format, "w") as file:
                file.write(sample2)
        print('Javasript Done!')
        
