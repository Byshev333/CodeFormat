import os
import json
import subprocess
from pathlib import Path


def clang_format(origin_code: str):
    """
    Suport for: c/c++
    Formatting tool: https://clang.llvm.org/docs/ClangFormat.html
    """
    # # 使用Clang-Format格式化代码
    # formatted_code = clang.cindex.CodeCompletionResults.format(
    #     origin_code, options=["-style", "Google"], filename="example.cpp"
    # )

    # 使用Clang-Format格式化代码
    command = ["clang-format", "-style=file"]    
    # command = ["clang-format", "-style={BasedOnStyle: Google, IndentWidth: 4}"]
    # command = ["clang-format", "-style={BasedOnStyle: llvm, FixNamespaceComments: false}"]
    # FixNamespaceComments 为命名空间添加缺失的命名空间结束注释
    formatted_code = subprocess.check_output(command, input=origin_code.encode(), timeout=10).decode()

    return formatted_code


if __name__ == '__main__':
    
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"
    output_dir = './example/c_c++'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.cpp':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = clang_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("C&C++ Done!")
    

