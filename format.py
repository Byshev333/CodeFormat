#!/usr/bin/env python
# -*- encoding: utf-8 -*-
'''=================================================
@Author  :   baixue
@Date    :   2023/04/19 11:29:31
@Desc    :   format code
================================================='''

import os
import json
from pathlib import Path
from tools.blackfmt import black_format
from tools.clangfmt import clang_format
from tools.csharpfmt import csharp_format
from tools.goformat import gofmt_format
from tools.javafmt import java_format
from tools.perlfmt import perl_format
from tools.phpfmt import php_format
from tools.rustfmt import rust_format
from tools.shellfmt import shell_format
from tools.sqlfmt import sql_format
from tools.switchfmt import swift_format
from tools.dartfmt import dart_format
from tools.haskellfmt import haskell_format
# from tools.juliafmt import julia_format
from tools.kotlinfmt import kotlin_format
from tools.luafmt import lua_format
from tools.prettierfmt import prettier_javascript_format, prettier_css_format, prettier_typescript_format, prettier_html_format
import argparse
import func_timeout
import logging
import subprocess


if __name__ == '__main__':
    # Set the root directory where you have cloned the GitHub repositories
    # root_directory = "/nlp_group/liupeng15/github/download/content"
    
    parser = argparse.ArgumentParser(description='代码格式化')
    parser.add_argument('--input_json', '-i', type=str, help='输入文件')
    args = parser.parse_args()
    
    # 输入文件
    json_file = Path(args.input_json)
    
    # log文件
    json_name = args.input_json.strip().split('/')[-1].split('.')[0]
    logs_file = './logs/0607/{}.log'.format(json_name)
    if not Path(logs_file).parent.exists():
        Path(logs_file).parent.mkdir(parents=True, exist_ok=True)
        
        
    logging.basicConfig(filename=logs_file, filemode='w', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger()
    
    # 输出文件
    output_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/format_0607"
    Path(output_directory).mkdir(parents=True, exist_ok=True) 
    json_format_file = '{}/{}_format{}'.format(output_directory, json_file.stem, json_file.suffix)
    
    # 记录err文件
    # err_directory = "/nlp_group/liupeng15/github/download/content_format_err_tmp"
    # Path(err_directory).mkdir(parents=True, exist_ok=True) 
    # json_err_file = '{}/{}_err{}'.format(err_directory, json_file.stem, json_file.suffix)
    
    # 进行格式化
    logging.info('-' * 50)
    logging.info("{} Start.".format(json_file))
    with open(json_file, 'r') as fr, open(json_format_file, 'w') as fw:
        for num, line in enumerate(fr):
            origin_line = line
            line = json.loads(line)
            repo_name = line['repo_name']
            data_path = Path(line['path'])
            origin_code = line['content']
            dic_info = {"id": line["id"], "repo_name": line["repo_name"], "path": line["path"], "ref": line["ref"]}
            # data_info = json.dumps(dic_info)
            # print(data_info)
            try:
                if data_path.suffix in ['.py', '.pyc', '.pyd', '.pyo', '.pyw', '.pyx', '.pxd', '.pxi', '.pyi', '.pyz', '.pywz', '.pyp']:
                    formatted_code = black_format(origin_code)
                
                elif data_path.suffix in ['.c', '.cpp', '.cxx', '.cc', '.c++', '.hpp', '.h', '.hxx', '.hh', '.h++']:
                    formatted_code = clang_format(origin_code)

                elif data_path.suffix in ['.js', '.mjs', '.jsx']:
                    formatted_code = prettier_javascript_format(origin_code, data_path.suffix)
                
                elif data_path.suffix in ['.css']:
                    formatted_code = prettier_css_format(origin_code, data_path.suffix)
            
                elif data_path.suffix in ['.ts', '.tsx']:
                    formatted_code = prettier_typescript_format(origin_code, data_path.suffix)
                
                elif data_path.suffix in ['.html', '.htm']:
                    formatted_code = prettier_html_format(origin_code, data_path.suffix)
                
                elif data_path.suffix in ['.cs']:
                    formatted_code = csharp_format(origin_code)
                    
                elif data_path.suffix in ['.go']:
                    formatted_code = gofmt_format(origin_code)    

                elif data_path.suffix in ['.java']:
                    formatted_code = java_format(origin_code)  
                
                elif data_path.suffix in ['.pl', '.pm', '.t']:
                    formatted_code = perl_format(data_path, origin_code)
                
                elif data_path.suffix in ['.php', '.php3', '.php4', '.php5', '.php7', '.php8', '.phtml']:
                    formatted_code = php_format(data_path, origin_code)
                    
                elif data_path.suffix in ['.rs']:
                    formatted_code = rust_format(origin_code)

                elif data_path.suffix in ['.sh', '.bash', '.zsh', '.csh', '.tcsh', '.ksh', '.fish']:
                    formatted_code = shell_format(origin_code)
                
                elif data_path.suffix in ['.sql']:
                    formatted_code = sql_format(origin_code)
                
                elif data_path.suffix in ['.swift']:
                    formatted_code = swift_format(origin_code)
                
                elif data_path.suffix in ['.dart']:
                    formatted_code = dart_format(data_path, origin_code)
                
                elif data_path.suffix in ['.hs', '.lhs']:
                    formatted_code = haskell_format(data_path, origin_code)
                
                elif data_path.suffix in ['.kt', '.kts']:
                    formatted_code = kotlin_format(origin_code)

                elif data_path.suffix in ['.lua']:
                    formatted_code = lua_format(data_path, origin_code)

                else:
                    formatted_code = origin_code
                    
                if formatted_code == '':
                    formatted_code = origin_code
                    logging.info("CodeEmpty:{}".format(dic_info))
                else:
                    logging.info("Success:{}".format(dic_info))
                
            except func_timeout.exceptions.FunctionTimedOut:
                formatted_code = origin_code
                logging.info('Timeout:{}'.format(dic_info))
                
            except subprocess.TimeoutExpired:
                formatted_code = origin_code
                logging.info('Timeout:{}'.format(dic_info))
            
            except subprocess.CalledProcessError as e:
                formatted_code = origin_code
                logging.info("Error:{}. {}".format(dic_info, e))
    
            except Exception as e:
                formatted_code = origin_code
                logging.info("Error:{}. {}".format(dic_info, e))

            line['content'] = formatted_code
            line_formated = json.dumps(line, ensure_ascii=False)
            fw.write(line_formated + '\n')
    logging.info("{} Done.".format(json_file))
    logging.info('-' * 50)
    
