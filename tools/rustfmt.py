import os
import json
import subprocess
from pathlib import Path


def rust_format(origin_code: str):
    """
    Suport for: rust
    https://github.com/rust-lang/rustfmt
    """

    # command = f"rustfmt"
    process = subprocess.run(
        ["rustfmt"], 
        shell=True, 
        text=True, 
        input=origin_code, 
        capture_output=True, 
        check=True,
        timeout=10,
    )
    
    formatted_code = process.stdout

    return formatted_code


if __name__ == '__main__':
    
    output_dir = './example/rust'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"

    num = 0
    flag = []
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.rs':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                try:
                    formatted_code = rust_format(sample)
                    flag.append(1)
                except subprocess.CalledProcessError as e:
                    formatted_code = sample
                    flag.append(0)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    # print('Rust Done!')
    if sum(flag) != 0:
        print('Rust Done!')
    else:
        print('Rust Fail!')