import os
from time import sleep
import cv2
import tkinter
from tkinter import filedialog
from pathlib import Path


# 用来将拍摄模糊的图片进行手动ROI截取，保留清晰的部分，截取部分的分辨率会被resize成3456*4608

def process_windows_path(file_path):
    """
    帮我编写一个python函数，该函数输入一个Windows系统文件的绝对路径字符串，
    使用pathlib包处理该绝对路径，返回该文件所在的文件夹路径和该文件去除后缀的文件名称
    """
    # 使用Path创建路径对象
    path = Path(file_path)

    # 获取文件所在的文件夹路径
    folder_path = path.parent

    # 获取文件去除后缀的文件名
    file_name = path.stem

    return folder_path, file_name


def resize_and_show(image):
    """
    请帮我编写一段Python代码，使用Opencv-python对图像进行处理。
    该代码读取一张图片，首先将该图像缩放至768*1024的分辨率并用一个新变量存储它，
    保存缩放比例，再显示该缩放副本，用户在该显示图像上选定一个ROI范围，该范围大小由用户决定。
    选定ROI结束后，将ROI按之前的缩放比例映射到原图像上进行裁剪，并将裁剪后得到的图像分辨率更改为3456*4608。
    注意，修改图像分辨率时应最大程度保留图像的原质量与细节。
    """
    # 缩放图像至768*1024
    # print(image.shape)
    scaled_image = cv2.resize(image, (int(image.shape[1] / 4.5), int(image.shape[0] / 4.5)))
    scale_factor = image.shape[0] / scaled_image.shape[0]

    # 保存缩放比例
    # cv2.imwrite("scaled_image.jpg", scaled_image)

    # 显示缩放图像
    # cv2.imshow("Scaled Image", scaled_image)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()

    # 用户选择ROI
    roi = cv2.selectROI("Select ROI", scaled_image, showCrosshair=False)
    cv2.destroyAllWindows()

    # 将ROI映射到原图像上并裁剪
    x, y, w, h = roi
    x = int(x * scale_factor)
    y = int(y * scale_factor)
    w = int(w * scale_factor)
    h = int(h * scale_factor)
    cropped_image = image[y:y + h, x:x + w]

    # 将裁剪后的图像分辨率更改为3456*4608
    final_cropped_image = cv2.resize(cropped_image, (3456, 4608), interpolation=cv2.INTER_AREA)

    return final_cropped_image


# 使用示例
if __name__ == "__main__":
    i = 0
    while True:
        root = tkinter.Tk()
        root.wm_withdraw()
        fileDirPathInputName = filedialog.askopenfilename()
        root.destroy()
        root.mainloop()

        if fileDirPathInputName == '':
            print('程序结束')
            sleep(3)
            break

        print(fileDirPathInputName)

        folder_path, file_name = process_windows_path(fileDirPathInputName)

        save_path = os.path.join(folder_path, 'crop')
        origin_path = os.path.join(folder_path, 'original')
        if not os.path.exists(save_path):
            os.mkdir(save_path)
        if not os.path.exists(origin_path):
            os.mkdir(origin_path)
        # print(save_path)

        input_image_path = fileDirPathInputName  # 替换为输入图像的路径

        original_image = cv2.imread(input_image_path)
        if original_image is not None:
            result_image = resize_and_show(original_image)
            cv2.imwrite(os.path.join(save_path, (file_name + str(i) + '.jpg')), result_image)
            # os.rename(fileDirPathInputName, os.path.join(origin_path, file_name + '.jpg'))
            print("Processing complete.")
        else:
            print("Error loading image.")
        i += 1
        print()
