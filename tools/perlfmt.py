import os
import json
import subprocess
from pathlib import Path
import tempfile


def perl_format(data_path: Path, origin_code: str):
    """
    Suport for: perl
    Formatting tool: https://metacpan.org/dist/Perl-Tidy/view/bin/perltidy
    """
    # command = ["npx", "sql-formatter", "--config", config_file]
    # command = ["npx", "sql-formatter", "--config", "--sql-dialect", "mysql"]

    with tempfile.NamedTemporaryFile(mode="w", delete=True, dir='./', suffix=data_path.suffix) as temp_file:
        temp_file.write(origin_code)
        temp_file.flush()
        temp_file.seek(0)  # 将指针放在文件开头

        process = subprocess.run(
            ["perltidy", temp_file.name, "-st", "-se"], 
            capture_output=True, 
            text=True,
            check=True,
            timeout=10,
        )

        errors = process.stderr
        if errors:
            formatted_code = origin_code
        else:
            formatted_code = process.stdout

    return formatted_code



if __name__ == '__main__':
    
    output_dir = './example/perl'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.pl':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = perl_format(data_path, sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("Perl Done!")
