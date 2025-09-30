
import os
import json
import subprocess
from pathlib import Path
import black
import yapf.yapflib.yapf_api
from func_timeout import func_set_timeout


def detect_python_version(content):
    if "print " in content:
        return 2
    else:
        return 3


@func_set_timeout(10)
def black_format(origin_code: str):
    """
    Support for: python 
    Formatting tool: https://github.com/psf/black
    """
    python_version = detect_python_version(origin_code)
    if python_version == 2:
        formatted_code, _ = yapf.yapflib.yapf_api.FormatCode(origin_code, style_config='google')
    elif python_version == 3:
        formatted_code = black.format_str(origin_code, mode=black.Mode())
        
    return formatted_code


if __name__ == '__main__':

    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"
    output_dir = './example/python'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.py':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample) 
                formatted_code = black_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("Python Done!")

