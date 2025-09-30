import os
import json
from pathlib import Path
import sys
sys.path.append('../')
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
from tools.prettierfmt import prettier_javascript_format, prettier_css_format, prettier_typescript_format, prettier_html_format
import argparse
import time
import numpy as np

root_directory = "/nlp_group/liupeng15/github/download/content/github000000005000.json"
json_format_file = "/nlp_group/baixue05/LLM/CodeData/debug/github000000005000_format.json"
output_dir = './example/python'
Path(output_dir).mkdir(parents=True, exist_ok=True)

num = 0
other_num = 1
python_num = 1
c_num = 1
js_num = 1
css_num = 1
ts_num = 1
html_num = 1
cs_num = 1
go_num = 1
java_num = 1
perl_num = 1
php_num = 1
rust_num = 1
bash_num = 1 
sql_num = 1
swift_num = 1
python_dur, c_dur, js_dur, css_dur, ts_dur = 0, 0, 0, 0, 0
html_dur, cs_dur, go_dur, java_dur, perl_dur = 0, 0, 0, 0, 0
php_dur, rust_dur, bash_dur, sql_dur, swift_dur = 0, 0, 0, 0, 0 

A = time.time()
with open(root_directory, 'r') as fr, open(json_format_file, 'w') as fw:
    for line in fr:
        line = json.loads(line)
        data_path = Path(line['path'])
        origin_code = line['content']
        if num > 10000:
            break
        num += 1
        print(num)
        # print(data_path)
        time_list = []
        try:

            if data_path.suffix in ['.py', '.pyc', '.pyd', '.pyo', '.pyw', '.pyx', '.pxd', '.pxi', '.pyi', '.pyz', '.pywz', '.pyp']:
                start = time.time()
                formatted_code = black_format(origin_code)
                python_num += 1
                python_dur += time.time() - start
                time_list.append(time.time() - start)
        
            elif data_path.suffix in ['.c', '.cpp', '.cxx', '.cc', '.c++', '.hpp', '.h', '.hxx', '.hh', '.h++']:
                start = time.time()
                formatted_code = clang_format(origin_code)
                c_num += 1
                c_dur += time.time() - start
                time_list.append(time.time() - start)
                
            elif data_path.suffix in ['.js', '.mjs']:
                start = time.time()
                formatted_code = prettier_javascript_format(origin_code, data_path.suffix)
                js_num += 1
                js_dur += time.time() - start
                time_list.append(time.time() - start)
                
            elif data_path.suffix in ['.css']:
                start = time.time()
                formatted_code = prettier_css_format(origin_code, data_path.suffix)
                css_num += 1
                css_dur += time.time() - start
                time_list.append(time.time() - start)
        
            elif data_path.suffix in ['.ts', '.tsx']:
                start = time.time()
                formatted_code = prettier_typescript_format(origin_code, data_path.suffix)
                ts_num += 1
                ts_dur += time.time() - start
                time_list.append(time.time() - start)
            
            elif data_path.suffix in ['.html', '.htm']:
                start = time.time()
                formatted_code = prettier_html_format(origin_code, data_path.suffix)
                html_num += 1
                html_dur += time.time() - start
                time_list.append(time.time() - start)
            
            elif data_path.suffix in ['.cs']:
                start = time.time()
                formatted_code = csharp_format(origin_code, data_path.suffix)
                cs_num += 1
                cs_dur += time.time() - start
                time_list.append(time.time() - start)
                
            elif data_path.suffix in ['.go']:
                start = time.time()
                formatted_code = gofmt_format(origin_code)    
                go_num += 1
                go_dur += time.time() - start
                time_list.append(time.time() - start)

            elif data_path.suffix in ['.java']:
                start = time.time()
                formatted_code = java_format(origin_code)  
                java_num += 1
                java_dur += time.time() - start
                time_list.append(time.time() - start)
            
            elif data_path.suffix in ['.pl', '.pm', '.t']:
                start = time.time()
                formatted_code = perl_format(data_path, origin_code)
                perl_num += 1
                perl_dur += time.time() - start
                time_list.append(time.time() - start)
            
            elif data_path.suffix in ['.php', '.php3', '.php4', '.php5', '.php7', '.phtml']:
                start = time.time()
                formatted_code = php_format(origin_code)
                php_num += 1
                php_dur += time.time() - start
                time_list.append(time.time() - start)
                
            elif data_path.suffix in ['.rs']:
                start = time.time()
                formatted_code = rust_format(origin_code)
                rust_num += 1
                rust_dur += time.time() - start
                time_list.append(time.time() - start)

            elif data_path.suffix in ['.sh', '.bash', '.zsh', '.csh', '.tcsh', '.ksh', '.fish']:
                start = time.time()
                formatted_code = shell_format(origin_code)
                bash_num += 1
                bash_dur += time.time() - start
                time_list.append(time.time() - start)
                
            elif data_path.suffix in ['.sql']:
                start = time.time()
                formatted_code = sql_format(origin_code)
                sql_num += 1
                sql_dur += time.time() - start
                time_list.append(time.time() - start)
            
            elif data_path.suffix in ['.swift']:
                start = time.time()
                formatted_code = swift_format(origin_code)
                swift_num += 1
                swift_dur += time.time() - start
                time_list.append(time.time() - start)
            else:
                formatted_code = origin_code
                other_num += 1
        except:
            other_num += 1
            # line['content'] = formatted_code
            # line_formated = json.dumps(line)
            # fw.write(line_formated + '\n')
            
            
dict_num = {"num": num, "other_num": other_num,
            "python_num": python_num, "c_num": c_num, "js_num": js_num, "css_num": css_num,
            "ts_num":  ts_num, "html_num": html_num, "cs_num": cs_num, "go_num": go_num, 
            "java_num": java_num, "perl_num": perl_num, "php_num": php_num, "rust_num": rust_num,
            "bash_num": bash_num, "sql_num": sql_num, "swift_num": swift_num}

dict_dur = {
            "python_dur": python_dur/python_num, "c_dur": c_dur/c_num, "js_dur": js_dur/js_num, "css_dur": css_dur/css_num,
            "ts_dur":  ts_dur/ts_num, "html_dur": html_dur/html_num, "cs_dur": cs_dur/cs_num, "go_dur": go_dur/go_num, 
            "java_dur": java_dur/java_num, "perl_dur": perl_dur/perl_num, "php_dur": php_dur/php_num, "rust_dur": rust_dur/rust_num,
            "bash_dur": bash_dur/bash_num, "sql_num": sql_dur/sql_num, "swift_num": swift_dur/swift_num}

print(time.time()-A)
dict_num_sort = sorted(dict_num.items(), key=lambda x:x[1])
dict_dur_sort = sorted(dict_dur.items(), key=lambda x:x[1])
print(dict_num_sort)
print(dict_dur_sort)
percentile_90 = np.percentile(time_list, 90)
print("90th percentile:", percentile_90)

percentile_95 = np.percentile(time_list, 95)
print("95th percentile:", percentile_95)

percentile_99 = np.percentile(time_list, 99)
print("99th percentile:", percentile_99)
# 2727=45.45min
# [('cs_num', 1), ('php_num', 1), ('rust_num', 5), ('perl_num', 15), ('sql_num', 22), ('swift_num', 32), ('bash_num', 62), ('ts_num', 101), ('python_num', 393), ('css_num', 492), ('go_num', 504), ('html_num', 598), ('java_num', 693), ('c_num', 938), ('other_num', 2067), ('js_num', 4093), ('num', 10001)]
# [('cs_dur', 0.0), ('php_dur', 0.0), ('go_dur', 0.008802502401291377), ('bash_dur', 0.009049369442847467), 
#  ('swift_num', 0.0451614111661911), ('c_dur', 0.05378692211118588), ('rust_dur', 0.05595297813415527), 
#  ('python_dur', 0.06871908068960253), ('perl_dur', 0.16424503326416015), ('sql_num', 0.17570792544971814), 
#  ('js_dur', 0.415214872814582), ('css_dur', 0.4370599020787371), ('html_dur', 0.4564664818371419), 
#  ('ts_dur', 0.5119745495295761), ('java_dur', 0.5644230938921071)]