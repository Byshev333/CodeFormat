import os
import json
import subprocess
from pathlib import Path


def csharp_format(origin_code: str):
    """
    Suport for: c#
    Formatting tool: https://github.com/belav/csharpier
    """
    
    process = subprocess.run(
        ["dotnet-csharpier", "--write-stdout"],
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
    output_dir = './example/c#'
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.cs':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = csharp_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("C# Done!")








