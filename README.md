### 代码格式化
目前支持20种编程语言：
```python
    file_extensions = {
        'C': ['.c'],
        'C++': ['.cpp', '.cxx', '.cc', '.c++', '.hpp', '.h', '.hxx', '.hh', '.h++'],
        'CSS': ['.css'],
        'C#': ['.cs'],
        # 'Common Lisp': ['.lisp', '.lsp', '.cl'],
        'Dart': ['.dart'],
        # 'Forth': ['.fs', '.fth', '.f', '.for', '.forth'],
        'Go': ['.go'],
        'HTML': ['.html', '.htm'],
        'Haskell': ['.hs', '.lhs'], 
        'Java': ['.java'],
        'JavaScript': ['.js', '.mjs'],
        # 'Julia': ['.jl'],
        # 'Jupyter': ['.ipynb'],
        'Kotlin': ['.kt', '.kts'],
        'Lua': ['.lua'],
        # 'Matlab': ['.m', '.mat'],
        'PHP': ['.php', '.php3', '.php4', '.php5', '.php7', '.phtml'],
        'Perl': ['.pl', '.pm', '.t'],
        'Python': ['.py', '.pyc', '.pyd', '.pyo', '.pyw', '.pyx', '.pxd', '.pxi', '.pyi', '.pyz'],
        # 'R': ['.r', 'R'],
        # 'Ruby': ['.rb'],
        'Rust': ['.rs'],
        'SQL': ['.sql'],
        # 'Scala': ['.scala', '.sc'],
        'Shell': ['.sh', '.bash', '.zsh', '.csh', '.tcsh', '.ksh', '.fish'],
        'Swift': ['.swift'],
        'TypeScript': ['.ts', '.tsx']}   
```

### 环境
镜像
```bash
registry.corp.kuaishou.com/kml-mmu/allinone:rapids0.19-cuda10.2-ub18.04-py3.7-base-vscode-v5.1-safe-log4j-codeformat-v3
```

* 检查每种格式化工具是否能正常运行
```bash 
bash test_env.sh
```

### 运行
```
python format.py -i /nlp_group/liupeng15/github/download/content/github000000005001.json
```

### 工具存留问题

1. python python2用yapf进行格式化，python3用black进行格式化。
   
2. clang_format 为命名空间添加缺失的命名空间结束注释。
   
3. gofmt 从Go1.17 开始，gofmt 会自动在包含老式 // +build 行的文件中添加新的 //go:build 行。这是为了帮助过渡到新的 //go:build 表达式，它们被设计得更具可读性和可扩展性。
   
4. sql 会出现
   Parse error: Unexpected ... at line ...
   错误。
   错误原因：没有指定，SQL dialect。从原始数据中无法获得这些指定。

5. php 会加上public 声明

6. perl: 由于代码中会出现错误，导致不能进行格式化，策略：不进行格式化，直接使用原文本

