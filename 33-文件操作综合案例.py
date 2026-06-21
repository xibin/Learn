import os

# 给予一个源目录/Users/binshiy/PycharmProjects/avator
# 需求：把该目录（目录下可能还有目录）中所有的.py文件拷贝到另外一个目录中

def copy_dir(source_dir, destination_dir):
    """
    拷贝source_dir目录中的所有.py文件，到另外一个目录destination_dir中
    :param source_dir:原始目录
    :param destination_dir:目标目录
    :return:返回一共拷贝的文件数量
    """
    count = 0
    for f in os.listdir(source_dir):
        f_path = os.path.join(source_dir, f)
        if os.path.isfile(f_path) and f.endswith('.py'):
            if not os.path.exists(destination_dir):
                os.makedirs(destination_dir)
            sink_path = os.path.join(destination_dir, f)
            num = copy_file(f_path, sink_path)
            count += num
        elif os.path.isdir(f_path):
            # 采用递归函数的写法。
            # 为了保持目录的结构，目标目录要跟着变化
            new_destination_path = os.path.join(destination_dir, f)
            copy_dir(f_path, new_destination_path)
    return count

def copy_file(source_file, sink_file):
    """
    拷贝单个文件，source_file文件内容拷贝到sink_file去
    :param source_file:源文件的绝对路径
    :param sink_file:目标文件的绝对路径
    :return:拷贝成功后返回1，拷贝没有成功返回0
    """

    # 第一种：考虑到都是小文件，可以一次性读取文件的全部内容，并一次性写入文件
    # with (open(source_file,mode='r',encoding='utf-8') as source_file):
    #     content = source_file.read()
    #     with open(sink_file,mode='w',encoding='utf-8') as sink_file:
    #         sink_file.write(content)
    # return 1
    # 第二种 考虑到文件都比较大，每次从源文件中读取一部分内容，并且写入到新文件（多次循环）
    source_file = open(source_file, mode='r', encoding='utf-8')
    sink_file = open(sink_file, mode='w', encoding='utf-8')
    while True:
        content = source_file.read(1024 * 10)
        if content == '' or content is None:
            break #意味着文件读完
        sink_file.write(content)
    source_file.close()
    sink_file.close()
    return 1
copy_dir(r'/Users/binshiy/PycharmProjects/avator',r'/Users/binshiy/Downloads/test_dir')