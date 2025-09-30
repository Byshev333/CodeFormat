
import os
import json
import subprocess
from pathlib import Path
import yapf.yapflib.yapf_api


def julia_format(origin_code: str):
    """
    Support for: julia 
    Formatting tool: https://domluna.github.io/JuliaFormatter.jl/dev/
    """

    # 创建 subprocess.run 命令列表
    cmd = ["julia", "-e", 'using JuliaFormatter; print(format_text("""{}"""))'.format(origin_code)]

    # 运行 subprocess.run
    process = subprocess.run(cmd, text=True, check=True, capture_output=True, timeout=20)

    # 输出格式化后的代码
    formatted_code = process.stdout.strip()

    return formatted_code



if __name__ == '__main__':
    
    
    root_directory = "/nlp_group/liupeng15/github/download/content/github000000005000.json"
    # root_directory = "/nlp_group/baixue05/LLM/CodeData/logs/tmp.json"
    output_dir = './example/julia'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.jl':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                # print(data_path)
                # python_version = detect_python_version(sample)
                # if python_version == 2:
                #     print(data_path)
                with open(output_file, 'w') as fw:
                    fw.write(sample) 
                formatted_code = julia_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("Julia Done!")
                    