set -xv

pip install func_timeout


while read task_file
    do
        task_num=`ps -efww |grep -v grep|grep format.py| wc -l`

        #处理进程数控制
        while (($task_num >= 100))
        do
            echo "task_num:"$task_num
            sleep 10
            task_num=`ps -efww |grep -v grep|grep format.py| wc -l`
        done
	python format.py -i $task_file &
	sleep 0.2
    
    done < data_files_1.txt

