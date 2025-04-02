import json
import os

def update_image_path(json_file):
    """修改单个 JSON 文件的 imagePath 字段"""
    filename_without_ext = os.path.splitext(os.path.basename(json_file))[0]
    new_image_path = f"{filename_without_ext}.JPG"

    # 读取 JSON 文件
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 修改 imagePath
    data["imagePath"] = new_image_path

    # 重新保存 JSON 文件
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"✅ 已修改 {json_file} 的 imagePath 为 {new_image_path}")

def batch_update_json(folder_path):
    """批量修改文件夹中的所有 JSON 文件的 imagePath"""
    json_files = [f for f in os.listdir(folder_path) if f.endswith(".json")]

    if not json_files:
        print("⚠️  目录中没有 JSON 文件！")
        return

    for file in json_files:
        json_file_path = os.path.join(folder_path, file)
        update_image_path(json_file_path)

# 指定 JSON 文件所在的文件夹路径
folder_path = r"D:\00Dataset\huangdongxue_thrip\thrips1\test\annodations"  # ⚠️ 需要替换为你的 JSON 文件所在文件夹路径
batch_update_json(folder_path)
