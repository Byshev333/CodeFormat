
import os
import json
import subprocess
from pathlib import Path
import tempfile

def kotlin_format(origin_code: str):
    """
    Support for: kotlin 
    Formatting tool: https://pinterest.github.io/ktlint/install/cli/#command-line-usage
    """

    # 创建 subprocess.run 命令列表
    cmd = ["ktlint", "--stdin", "-F", "--log-level=none"]

    # 运行 subprocess.run
    process = subprocess.run(cmd, input=origin_code, text=True, check=True, capture_output=True, timeout=10)
    
    formatted_code = process.stdout
    

    return formatted_code


if __name__ == '__main__':
    
    
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"
    # root_directory = "/nlp_group/baixue05/LLM/CodeData/logs/tmp.json"
    output_dir = './example/kotlin'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix in ['.kt', '.kts']:
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                # print(data_path)
                # python_version = detect_python_version(sample)
                # if python_version == 2:
                #     print(data_path)
                with open(output_file, 'w') as fw:
                    fw.write(sample) 
                try: 
                    formatted_code = kotlin_format(sample)
                except subprocess.CalledProcessError as e:
                    formatted_code = sample
                    # print(data_path.name)

                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    
    print("Kotlin Done!")
                    