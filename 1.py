import os
import shutil

# ====================== 改成你的路径 ======================
IMAGE_DIR = r"E:\qimo\qimo1\archive1\sort\lay"   # 你的图片文件夹
LABEL_DIR = r"E:\qimo\qimo1\archive1\sort\laytxt"   # 你的标签文件夹
# ==========================================================

# 自动创建文件夹放缺标签的图片
missing_dir = os.path.join(IMAGE_DIR, "MISSING_LABELS")
os.makedirs(missing_dir, exist_ok=True)

count = 0

# 遍历所有图片
for img_file in os.listdir(IMAGE_DIR):
    if img_file.endswith(('.jpg', '.png', '.jpeg')):
        # 图片名去掉后缀 → 改成 .txt
        txt_file = os.path.splitext(img_file)[0] + ".txt"
        txt_path = os.path.join(LABEL_DIR, txt_file)

        # 如果没有标签 → 移走
        if not os.path.exists(txt_path):
            img_path = os.path.join(IMAGE_DIR, img_file)
            shutil.move(img_path, os.path.join(missing_dir, img_file))
            count += 1

print(f"✅ 完成！")
print(f"找到 {count} 张没有标签的图片，已移动到：")
print(missing_dir)