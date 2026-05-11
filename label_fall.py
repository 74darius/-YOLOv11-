import os

# 你的跌倒图片文件夹路径
IMG_FOLDER = r"E:\qimo\qimo1\archive1\lay"

for file in os.listdir(IMG_FOLDER):
    if file.lower().endswith(('.png', '.jpg', '.jpeg')):
        name = os.path.splitext(file)[0]
        txt_path = os.path.join(IMG_FOLDER, f"{name}.txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("1\n")  # 跌倒 = 1

print("✅ 所有跌倒图片标签生成完成：1")