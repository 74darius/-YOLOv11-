import os

# 你的站立图片文件夹路径
IMG_FOLDER = r"E:\qimo\qimo1\archive1\standandother"

for file in os.listdir(IMG_FOLDER):
    if file.lower().endswith(('.png', '.jpg', '.jpeg')):
        name = os.path.splitext(file)[0]
        txt_path = os.path.join(IMG_FOLDER, f"{name}.txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("0\n")  # 站立 = 0

print("✅ 所有站立图片标签生成完成：0")