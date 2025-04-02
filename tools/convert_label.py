import os
import json
from tools.crop_image import process_windows_path

"""
把所有的label名称都改为PH
"""


def convert_label(json_data):
    # json_data["imageData"] = None
    # json_data["imageHeight"] = 1920
    # json_data["imageWidth"] = 1440

    shapes = json_data["shapes"]
    for i, shape in enumerate(shapes):
        box = shape["points"]
        x1, y1 = box[0]
        x2, y2 = box[1]

    labels = json_data["shapes"]
    d = []
    for i, label in enumerate(labels):
        label['label'] = 'thrip'
        if len(label['points']) == 1:
            # print(label['points'])
            d.append(i)
    for j in reversed(d):
        del labels[j]
    return json_data


if __name__ == '__main__':
    tangle_folder_path = r'D:\00Dataset\huangdongxue_thrip\thrips\val\annodations'
    for filename in os.listdir(tangle_folder_path):
        if filename.lower().endswith('.json'):
            label_file_path = os.path.join(tangle_folder_path, filename)
            _, fname = process_windows_path(label_file_path)

            # 读取标签文件
            with open(label_file_path, 'r') as file:
                label_data = json.load(file)
                c_data = convert_label(label_data)
            with open(label_file_path, 'w') as file:
                json.dump(c_data, file, indent=2)
