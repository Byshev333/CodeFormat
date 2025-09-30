import os
import json
import subprocess
from pathlib import Path


def gofmt_format(origin_code: str):
    """
    Suport for: go
    Formatting tool: https://pkg.go.dev/cmd/gofmt
    """

    formatted_code = subprocess.check_output(["gofmt"], input=origin_code.encode(), timeout=10).decode()
    
    return formatted_code


if __name__ == '__main__':

    output_dir = './example/go'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.go':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = gofmt_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("Go Done!")

    # num = 0
    # with open(root_directory, 'r') as fr:
    #     for line in fr:
    #         line = json.loads(line)
    #         data_path = Path(line['path'])
    #         if num > 10000:
    #             break
    #         if data_path.suffix == '.go':
    #             num += 1
    #             sample = line['content']
    #             formatted_code = gofmt_format(sample)

    # print("Go Done!")
                    







