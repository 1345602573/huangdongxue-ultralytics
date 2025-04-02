import cv2

def get_image_size(image_path):
    try:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("无法读取图片，请检查路径或文件格式。")
        height, width = img.shape[:2]
        return width, height
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    image_path = r"D:\00Dataset\huangdongxue_thrip\thrips\temp-split\719_4_DSC_0471_rectangle_13.JPG"
    size = get_image_size(image_path)
    if size:
        print(f"图片尺寸: {size[0]}*{size[1]}")
