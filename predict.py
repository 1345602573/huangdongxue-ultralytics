# yolo detect predict mode = predict model = E:\YoloV8\ultralytics\runs\detect\yolov11l3\weights\best.pt conf = 0.25 source = E:\YoloV8\ultralytics\data\ph_data_2024_split_yolo\val\images save = True

from ultralytics import YOLO
import os
import json

model = YOLO("runs/detect/yolov11l6/weights/best.pt")
results = model.predict(source=r"E:\YoloV8\ultralytics\data\ph_data_2024_split_yolo\test\images", save=False,
                        save_conf=True, save_txt=False, name='test_output', conf=0.0001)
# Open a text file to write the results

save_list = []
for result in results:
    save_dict = {}
    path = result.path
    img_name = os.path.basename(path)
    score = result.boxes.conf.tolist()
    boxes = result.boxes.xyxy.tolist()
    save_dict['image_id'] = img_name
    save_dict['bboxes'] = boxes
    save_dict['scores'] = score
    save_list.append(save_dict)

with open('jima_v11_test_res.json', 'w') as f:
    json.dump(save_list, f)


# with open('output.txt', 'w') as f:
#     for result in results:
#         # Write result.names
#         # f.write("Class Names:\n")
#         # f.write(str(result.names))
#
#         # Write result.path
#         f.write("Image Path:\n")
#         f.write(result.path)
#         f.write("\n")
#         result_json = result.to_json()
#         f.write(result_json)
#         f.write("\n")
#         #
#         # # Write result.boxes
#         # f.write("Bounding Boxes:\n")
#         # # print(result.boxes)
#         # print(result.)
#         # # Assuming boxes are in xyxy format
#         # f.write(result.boxes)
#         #
#         # # Write result.probs
#         # f.write("Class Probabilities:\n")
#         # f.write(result.probs)
#         # # Optionally, add a separator between results
#         # f.write("\n\n")6
#
# # model.predict(source=r"E:\YoloV8\ultralytics\data\ph_data_2024_split_yolo\val\images", save=True, save_conf=True,save_json=True, name='val_output')
#
# # source后为要预测的图片数据集的的路径
# # save=True为保存预测结果
# # save_conf=True为保存坐标信息
# # save_txt=True为保存txt结果，但是yolov8本身当图片中预测不到异物时，不产生txt文件
