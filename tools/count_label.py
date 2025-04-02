import os
import json

"""
该标签文件的文件名与图片名相同，图片与标签文件存放在同一个文件夹内。请你编写一个Python函数，用来统计所有的标签文件中包含的标签类别以及数量
这个函数遍历指定文件夹内的所有 .json 文件，读取每个标签文件，然后统计每个标签的数量。最后，它会返回一个字典，其中键是标签类别，值是该标签在所有标签文件中出现的次数。
请替换 your_folder_path 为实际的文件夹路径。这个代码假设每个标签文件中的标签信息都在 "shapes" 键下。如果数据结构有所不同，请相应修改代码。
"""


def count_labels_in_folder(folder_path):
    label_counts = {}

    # 遍历文件夹内的所有文件
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.json'):
            label_file_path = os.path.join(folder_path, filename)

            # 读取标签文件
            try:
                with open(label_file_path, 'r') as file:
                    label_data = json.load(file)

                # 获取标签中的矩形信息
                rectangles = label_data.get("shapes", [])

                # 统计每个标签的数量
                for rectangle in rectangles:
                    label = rectangle.get("label")
                    label_counts[label] = label_counts.get(label, 0) + 1
            except:
                print(label_file_path)

    return label_counts


# 使用示例
if __name__ == "__main__":
    folder_path = r"G:\ph_data_2024\split_10_40\40"  # 替换为实际的文件夹路径
    result = count_labels_in_folder(folder_path)

    # 打印结果
    for label, count in result.items():
        print(f"Label: {label}, Count: {count}")
    print('总计: {}'.format(sum(result.values())))
