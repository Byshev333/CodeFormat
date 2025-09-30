import os
import json
import subprocess
import tempfile
from pathlib import Path

def lua_format(data_path: Path, origin_code: str):
    """
    Suport for: lua
    Formatting tool: https://github.com/JohnnyMorganz/StyLua
    """
    # Format the code using lua's CLI
    with tempfile.NamedTemporaryFile(mode="w", delete=True, dir='./', suffix=data_path.suffix) as temp_file:
        temp_file.write(origin_code)
        temp_file.flush()
        temp_file.seek(0)  # 将指针放在文件开头

        process = subprocess.run(['stylua', temp_file.name], text=True, capture_output=True, check=True, timeout=10)
        formatted_code = subprocess.check_output(['cat', temp_file.name]).decode()
        
    if os.path.exists(temp_file.name): 
        os.remove(temp_file.name)
            
    return formatted_code



if __name__ == '__main__':
    output_dir = './example/lua'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix in ['.lua']:
                if num <= 20:
                    # print(data_path.name)
                    num += 1
                    sample = line['content']
                    output_file = output_dir + '/' + data_path.name
                    with open(output_file, 'w') as fw:
                        fw.write(sample)

                    try:
                        formatted_code = lua_format(data_path, sample)
                    except subprocess.CalledProcessError as e:
                        formatted_code = sample
                        # print(data_path.name)

                    output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                    with open(output_file_format, "w") as file:
                        file.write(formatted_code)
    print("lua Done!")
