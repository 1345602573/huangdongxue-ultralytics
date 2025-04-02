import os
import shutil
import labelme2coco


def move_json(src_folder):
    json_files = [f for f in os.listdir(src_folder) if f.endswith('.json')]
    base_folder = os.path.basename(src_folder)
    dst_folder = src_folder.replace(base_folder, base_folder + '_json')
    if not os.path.exists(dst_folder):
        os.makedirs(dst_folder)
    for file in json_files:
        shutil.move(os.path.join(src_folder, file), os.path.join(dst_folder, file))


if __name__ == "__main__":
    dataset_root = r'D:\00Dataset\huangdongxue_thrip\trips-split'

    train_folder = os.path.join(dataset_root, 'train')
    val_folder = os.path.join(dataset_root, 'val')
    test_folder = os.path.join(dataset_root, 'test')
    annotations_folder = os.path.join(dataset_root, 'annotations')

    os.makedirs(annotations_folder, exist_ok=True)

    labelme2coco.convert(train_folder, annotations_folder)
    shutil.move(os.path.join(annotations_folder, 'dataset.json'), os.path.join(annotations_folder, 'train.json'))
    labelme2coco.convert(val_folder, annotations_folder)
    shutil.move(os.path.join(annotations_folder, 'dataset.json'), os.path.join(annotations_folder, 'val.json'))
    labelme2coco.convert(test_folder, annotations_folder)
    shutil.move(os.path.join(annotations_folder, 'dataset.json'), os.path.join(annotations_folder, 'test.json'))

    move_json(train_folder)
    move_json(val_folder)
    move_json(test_folder)
