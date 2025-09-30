import os
import json
import subprocess
import tempfile
from pathlib import Path
import shutil
from bs4 import BeautifulSoup


def prettier_format_tempfile(data_path: Path, origin_code: str):
    """
    Support for: 
    JavaScript、JSX、Angular、Vue、Flow、TypeScript、
    CSS、Less、SCSS、HTML、Ember/Handlebars、JSON、
    GraphQL、Markdown(including GFM and MDX、YAML)
    
    Formatting tool: https://github.com/prettier/prettier
    """

    # Get the path to the Prettier executable
    prettier_path = Path(shutil.which("prettier"))

    # Format the code using Prettier's CLI
    with tempfile.NamedTemporaryFile(mode="w", delete=True, dir='./', suffix=data_path.suffix) as temp_file:
        temp_file.write(origin_code)
        temp_file.flush()
        temp_file.seek(0)  # 将指针放在文件开头

        formatted_code = subprocess.check_output(
            [str(prettier_path), temp_file.name], text=True)
    return formatted_code


def prettier_javascript_format(origin_code: str, stuffix: str):
    
    file_path = 'input{}'.format(stuffix)
    command = ['prettier', "--stdin-filepath", file_path]
    
    process = subprocess.run(
        command,
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    
    formatted_code = process.stdout

    return formatted_code


def prettier_css_format(origin_code: str, stuffix: str):
    
    file_path = 'input{}'.format(stuffix)
    command = ['prettier', "--stdin-filepath", file_path, "--parser", "css"]
    process = subprocess.run(
        command,
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    formatted_code = process.stdout

    return formatted_code


def prettier_typescript_format(origin_code: str, stuffix: str):
    file_path = 'input{}'.format(stuffix)
    command = ['prettier', "--stdin-filepath", file_path, "--parser", "typescript"]

    process = subprocess.run(
        command,
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )

    formatted_code = process.stdout

    return formatted_code


def prettier_html_format(origin_code: str, stuffix: str):
    file_path = 'input{}'.format(stuffix)
    command = ['prettier', "--stdin-filepath", file_path, "--parser", "html"]
    
    process = subprocess.run(
        command,
        input=origin_code,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    
    formatted_code = process.stdout


    return formatted_code

    

if __name__ == '__main__':

    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"
    # root_directory = "/nlp_group/baixue05/LLM/CodeData/tmp1.json"

        
    with open(root_directory, 'r') as fr:
        num = 0
        output_dir = './example/javascript'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.js':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = prettier_javascript_format(sample, data_path.suffix)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
        print('Javasript Done!')
        
        num = 0
        output_dir = './example/css'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 10:
                break
            if data_path.suffix == '.css':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = prettier_css_format(sample, data_path.suffix)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
        print('Css Done!')

        
        num = 0
        flag = []
        output_dir = './example/typescript'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 10:
                break
            if data_path.suffix == '.ts':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                try:
                    formatted_code = prettier_typescript_format(sample, data_path.suffix)
                    flag.append(1)
                except subprocess.CalledProcessError as e:
                    formatted_code = sample
                    flag.append(0)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
        if sum(flag) != 0:
            print('Typescript Done!')
        else:
            print('Typescript Fail!')


        num = 0
        flag = []
        output_dir = './example/html'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 10:
                break
            if data_path.suffix == '.html':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)
                try:
                    formatted_code = prettier_html_format(sample, data_path.suffix)
                    flag.append(1)
                except subprocess.CalledProcessError as e:
                    formatted_code = sample
                    flag.append(0)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
                    
        if sum(flag) != 0:
            print('HTML Done!')
        else:
            print('HTML Fail!')

