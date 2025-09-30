import os
import subprocess
import tempfile
from pathlib import Path
import shutil
import json
import clang.cindex
from func_timeout import func_set_timeout


root_directory = "/nlp_group/liupeng15/github/download/content/github000000005000.json"


def rubocop_format(origin_code: str):
    """
    Suport for: ruby
    Formatting tool: https://github.com/rubocop/rubocop
    Install: 参考env.sh
    """
    # 运行 RuboCop 进行格式化
    command = ['rubocop', '-a', '-c', '.rubocop.yml', '-']
    formatted_code = subprocess.check_output(command, input=origin_code.encode()).decode()

    return formatted_code


def ruby_format(origin_code: str, suffix: str):
    """
    Suport for: ruby
    Formatting tool: https://github.com/prettier/plugin-ruby
    Install: npm install --global prettier @prettier/plugin-ruby
    """
    
    prettier_bin = os.path.abspath("./node_modules/.bin/prettier")
    input_file = 'input{}'.format(suffix)

    
    process = subprocess.run(
        [prettier_bin, "--stdin-filepath", input_file, "--parser", "ruby"],
        input=origin_code,
        text=True,
        capture_output=True
        )
    formatted_code = process.stdout
    
    return formatted_code


output_dir = './ruby'
Path(output_dir).mkdir(parents=True, exist_ok=True)


# php_num = 0
# with open(root_directory, 'r') as fr:
#     for line in fr:
#         line = json.loads(line)
#         data_path = Path(line['path'])
#         if php_num > 5:
#             break
#         if data_path.suffix == '.rb':
#             if php_num <= 5:
#                 # print(data_path.name)
#                 php_num += 1
#                 sample = line['content']
#                 output_file = output_dir + '/' + data_path.name
#                 with open(output_file, 'w') as fw:
#                     fw.write(sample)  
#                 formatted_code = ruby_format(sample, data_path.suffix)

                
#                 output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
#                 with open(output_file_format, "w") as file:
#                     file.write(formatted_code)



data_path = Path('./ruby/routes.rb')
with open(data_path, 'r') as fr:
    sample = fr.read()
    

formatted_code = ruby_format(sample, '.rb')
print(formatted_code)
output_file_format = output_dir + '/' + data_path.stem + 'format111' + data_path.suffix 
with open(output_file_format, "w") as file:
    file.write(formatted_code)




