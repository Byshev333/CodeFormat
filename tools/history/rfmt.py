import os
import json
import subprocess
from pathlib import Path


def r_format(origin_code: str):
    """
    Suport for: r
    Formatting tool: https://www.rdocumentation.org/packages/utils/versions/3.6.2/topics/Rscript
    """
    
    cmd = ["Rscript", "-e", "library(formatR);tidy_source(text=stdin(), options = formatR::tidy_source_options())"]
    process = subprocess.run(
        cmd,
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    formatted_code = process.stdout
    # if process.returncode == 0:
    #     formatted_code = process.stdout
    # else:
    #     print(process.stderr)
    #     formatted_code = ""
    
    return formatted_code



if __name__ == '__main__':
    
    output_dir = './example/r'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/nlp_group/liupeng15/github/download/content/github000000005000.json"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 5:
                break
            if data_path.suffix == '.r':
                if num <= 5:
                    # print(data_path.name)
                    num += 1
                    sample = line['content']
                    output_file = output_dir + '/' + data_path.name
                    with open(output_file, 'w') as fw:
                        fw.write(sample)  
                    formatted_code = r_format(sample)

                    output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                    with open(output_file_format, "w") as file:
                        file.write(formatted_code)
