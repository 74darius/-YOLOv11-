import os

# ====================== 你的图片文件夹路径
img_dir = r"E:\qimo\qimo1\archive1\Images"

# ====================== 关键词识别
# 文件名里包含这些词 → 判定为 站立 = 0
stand_keywords = ["stand", "normal", "up", "站立", "正常", "walk", "run", "sit"]
# 文件名里包含这些词 → 判定为 跌倒 = 1
fall_keywords = ["fall", "down", "lie", "跌倒", "摔倒", "躺"]

# 支持的图片格式
img_exts = (".jpg", ".jpeg", ".png", ".bmp", ".JPG", ".PNG")

# 开始自动打标签
for filename in os.listdir(img_dir):
    name, ext = os.path.splitext(filename)

    if ext.lower() in img_exts:
        txt_path = os.path.join(img_dir, name + ".txt")
        label = -1

        # 判断是站立还是跌倒
        for k in stand_keywords:
            if k in filename:
                label = 0
                break
        for k in fall_keywords:
            if k in filename:
                label = 1
                break

        # 写入标签
        if label == 0:
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write("0\n")
            print(f"✅ {filename} → 站立 0")
        elif label == 1:
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write("1\n")
            print(f"✅ {filename} → 跌倒 1")
        else:
            print(f"⚠️  {filename} 无法识别，跳过")

print("\n🎉 全部标签生成完成！")