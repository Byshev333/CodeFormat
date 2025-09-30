
import json
from pathlib import Path


# directory_format = "/mmu_nlp_ssd/liupeng15/github/to_baixue/github_format.json"
# directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/github.json"
# output_dir = './example/go'
# Path(output_dir).mkdir(parents=True, exist_ok=True)

# num = 0
# with open(directory_format, 'r') as frfmt, open(directory, 'r') as fr:
#     id_list = []
#     for line in frfmt:
#         line = json.loads(line)
#         data_path = Path(line['path'])
#         if num > 100:
#             break
#         if data_path.suffix == '.go':
#             print(data_path.name)
#             num += 1
#             id_list.append(line['id'])
#             sample = line['content']
#             output_file = output_dir + '/' + data_path.stem + 'format' + data_path.suffix
#             with open(output_file, 'w') as fw:
#                 fw.write(sample) 
                
    
#     for line in fr:
#         line = json.loads(line)
#         data_path = Path(line['path'])
#         if line['id'] in id_list:
#             num += 1
#             sample = line['content']
#             output_file = output_dir + '/' + data_path.name
#             with open(output_file, 'w') as fw:
#                 fw.write(sample) 

# print("Python Done!")



directory_format = "/nlp_group/liupeng15/pretraining_data_check/github_test_0615.json"
# directory = "/mmu_nlp_ssd/liupeng15/github/to_baixue/github.json"
output_dir = '/nlp_group/baixue05/LLM/CodeData/example/check1111'
Path(output_dir).mkdir(parents=True, exist_ok=True)

with open(directory_format, 'r') as frfmt:
    id_list = []
    for line in frfmt:
        line = json.loads(line)
        data_path = Path(line['title'])
        sample = line['content']
        output_file = output_dir + '/' + data_path.stem + 'format' + data_path.suffix
        print(output_file)
        with open(output_file, 'w') as fw:
            fw.write(sample) 
            

# num = 0
# with open(directory_format, 'r') as frfmt:
#     id_list = []
#     for line in frfmt:
#         line = json.loads(line)
#         data_path = Path(line['title'])
#         if num > 200:
#             break

#         num += 1
#         id_list.append(line['id'])
#         sample = line['content']
#         output_file = output_dir + '/' + data_path.stem + 'format' + data_path.suffix
#         with open(output_file, 'w') as fw:
#             fw.write(sample) 
                
    
#     for line in fr:
#         line = json.loads(line)
#         data_path = Path(line['path'])
#         if line['id'] in id_list:
#             num += 1
#             sample = line['content']
#             output_file = output_dir + '/' + data_path.name
#             with open(output_file, 'w') as fw:
#                 fw.write(sample) 

print("Python Done!")


