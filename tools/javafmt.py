import os
import subprocess
import json
from pathlib import Path


def java_format(origin_code: str):
    """
    Suport for: java
    Formatting tool: https://github.com/google/google-java-format
    """
    # Path to the Google Java Format JAR file
    google_java_format_jar = "/mmu_nlp_ssd/baixue05/LLM/CodeData/tools/env/google-java-format-1.16.0-all-deps.jar"
    
    # Run the Google Java Format tool using subprocess
    result = subprocess.run(
        ["java", "-jar", google_java_format_jar, "-"],
        input=origin_code,
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )

    formatted_code = result.stdout
    # # Check if formatting was successful
    # if result.returncode == 0:
    #     formatted_code = result.stdout
    # else:
    #     # print(result.stderr)
    #     formatted_code = ""

    return formatted_code


if __name__ == '__main__':

    output_dir = './example/java'
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    root_directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/0529/github_0001.txt"

    num = 0
    with open(root_directory, 'r') as fr:
        for line in fr:
            line = json.loads(line)
            data_path = Path(line['path'])
            if num > 20:
                break
            if data_path.suffix == '.java':
                num += 1
                sample = line['content']
                output_file = output_dir + '/' + data_path.name
                with open(output_file, 'w') as fw:
                    fw.write(sample)  
                formatted_code = java_format(sample)
                output_file_format = output_dir + '/' + data_path.stem + 'format' + data_path.suffix 
                with open(output_file_format, "w") as file:
                    file.write(formatted_code)
    print("Java Done!")

                    







