import os
import json
import subprocess
import tempfile
from pathlib import Path



# def php_format(origin_code: str):
#     """
#     Suport for: php
#     Formatting tool: https://github.com/PHP-CS-Fixer/PHP-CS-Fixer
#     Install: 参考env.sh
#     """
#     # Format the code using Prettier's CLI
#     with tempfile.NamedTemporaryFile(mode="w", delete=True, dir='./', suffix=data_path.suffix) as temp_file:
#         temp_file.write(origin_code)
#         temp_file.seek(0)  # 将指针放在文件开头
        
#         # PHP-CS-Fixer 可能会更改代码中方法和属性的可见性，如果不希望更改可见性声明，可通过--visibility=protected进行设置
#         # subprocess.run(['php-cs-fixer', 'fix', '--rules=@PSR2', '--using-cache=no', '--quiet', '--visibility=protected', temp_file.name])
#         subprocess.run(['php-cs-fixer', 'fix', '--rules=@PSR2', '--using-cache=no', '--quiet', temp_file.name])
#         formatted_code = subprocess.check_output(['cat', temp_file.name]).decode()

#     return formatted_code


def php_format(data_path: Path, origin_code: str):
    """
    Suport for: php
    Formatting tool: https://github.com/PHP-CS-Fixer/PHP-CS-Fixer
    Install: 参考env.sh
    """
    # Format the code using Prettier's CLI
    with tempfile.NamedTemporaryFile(mode="w", delete=True, dir='./', suffix=data_path.suffix) as temp_file:
        temp_file.write(origin_code)
        temp_file.flush()
        temp_file.seek(0)  # 将指针放在文件开头
        
        process = subprocess.run(
            ['php-cs-fixer', 'fix', '--rules=@PSR12', '--using-cache=no', '--quiet', temp_file.name], 
            check=True, 
            timeout=10,
        )
        formatted_code = subprocess.check_output(['cat', temp_file.name]).decode()
        
    if os.path.exists(temp_file.name): 
        os.remove(temp_file.name)
            
    return formatted_code


if __name__ == '__main__':

    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"
    output_dir = './example/php'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    php_num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if php_num > 20:
                break
            if data_path.suffix == '.php':
                php_num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = php_format(data_path, sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print('PHP Done!')


                    







