import os
import json
import subprocess
import tempfile
from pathlib import Path


def scala_format(origin_code: str):
    """
    Support for: scala
    Formatting tool: https://scalameta.org/scalafmt/docs/installation.html
    """

    # 指定 Scalafmt 命令
    scalafmt_cmd = "scalafmt --stdin --stdout"

    # 使用 subprocess 运行 Scalafmt 命令，并传入 Scala 代码
    process = subprocess.run(
        ["scalafmt", "--stdin"],
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    formatted_code = process.stdout
    
    # # 返回格式化后的代码
    # if process.returncode == 0:
    #     formatted_code = process.stdout
    # else:
    #     formatted_code = ""

    return formatted_code



if __name__ == '__main__':
    output_dir = './example/scala'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/nlp_group/liupeng15/github/download/content/github000000005000.json"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 5:
                break
            if data_path.suffix == '.scala':
                if num <= 5:
                    # print(data_path.name)
                    num += 1
                    sample = line['content']
                    output_file = output_dir + '/' + data_path.name
                    with open(output_file, 'w') as fw:
                        fw.write(sample)  
                    formatted_code = scala_format(sample)

                    output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                    with open(output_file_format, "w") as file:
                        file.write(formatted_code)
