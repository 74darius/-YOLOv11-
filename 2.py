import os

# ---------------------- 只改这里的路径 ----------------------
# 改成你截图里这个文件夹的完整路径
label_folder = r"E:\qimo\qimo1\archive1\sort\laytxt"  # 比如 r"E:\qimo\qimo1\laytxt"
# -----------------------------------------------------------

for filename in os.listdir(label_folder):
    if filename.endswith(".txt"):
        file_path = os.path.join(label_folder, filename)
        
        # 读取文件内容
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        # 把每一行的第一个数字改成1
        new_lines = []
        for line in lines:
            if line.strip():  # 跳过空行
                parts = line.strip().split()
                parts[0] = "1"  # 核心：把0改成1
                new_line = " ".join(parts) + "\n"
                new_lines.append(new_line)
        
        # 写回文件
        with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
        
        print(f"已修改：{filename}")

print("\n✅ 所有标签ID已改为1！")