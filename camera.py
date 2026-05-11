# 完整的摄像头实时跌倒检测代码
from ultralytics import YOLO
import cv2
import warnings

# 忽略无关警告，提升运行体验
warnings.filterwarnings('ignore')

def fall_detection_camera(model_path, camera_id=0, fall_thresh=0.6, safe_thresh=0.5):
    """
    摄像头实时跌倒检测函数
    :param model_path: 训练好的best.pt模型路径
    :param camera_id: 摄像头ID，默认0（电脑内置摄像头），外接摄像头可尝试1、2等
    :param fall_thresh: fall类（跌倒）置信度阈值
    :param safe_thresh: safe类（正常）置信度阈值
    """
    # -------------------------- 1. 加载训练好的模型 --------------------------
    try:
        model = YOLO(model_path)
        print(f"✅ 模型加载成功：{model_path}")
    except Exception as e:
        print(f"❌ 模型加载失败！错误信息：{e}")
        print("⚠️ 请检查模型路径是否正确，确保best.pt文件存在")
        return

    # -------------------------- 2. 初始化摄像头 --------------------------
    cap = cv2.VideoCapture(camera_id)
    # 检查摄像头是否成功打开
    if not cap.isOpened():
        print(f"❌ 无法打开摄像头（ID：{camera_id}），请检查摄像头是否连接或被占用")
        return
    
    # 设置摄像头参数（提升画面质量）
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)   # 画面宽度
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)  # 画面高度
    cap.set(cv2.CAP_PROP_FPS, 30)            # 帧率
    print("✅ 摄像头已成功打开，开始实时检测（按 'q' 退出）")

    # -------------------------- 3. 实时检测主循环 --------------------------
    while True:
        # 读取摄像头帧
        ret, frame = cap.read()
        if not ret:
            print("⚠️ 无法读取摄像头画面，检测结束")
            break

        # ---------------------- 模型推理 ----------------------
        # conf=0.45：基础置信度过滤，减少低置信度结果
        results = model(frame, conf=0.45, verbose=False)

        # 标记是否检测到跌倒
        fall_detected = False

        # ---------------------- 结果处理与可视化 ----------------------
        for r in results:
            boxes = r.boxes
            if boxes is not None:
                for box in boxes:
                    # 获取边界框坐标、类别ID、置信度
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cls = int(box.cls)
                    conf = float(box.conf)

                    # 1. 跌倒类（fall，ID=1）：红色粗框，高优先级
                    if cls == 1 and conf >= fall_thresh:
                        color = (0, 0, 255)  # BGR格式：红色
                        label = f"⚠️ FALL! : {conf:.2f}"
                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)  # 线宽3
                        fall_detected = True  # 标记检测到跌倒

                    # 2. 正常类（safe，ID=0）：绿色细框
                    elif cls == 0 and conf >= safe_thresh:
                        color = (0, 255, 0)  # BGR格式：绿色
                        label = f"✅ Safe : {conf:.2f}"
                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)  # 线宽2

                    # 3. 低置信度结果：过滤不显示
                    else:
                        continue

                    # 绘制标签（加粗字体）
                    cv2.putText(frame, label, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        # ---------------------- 跌倒告警（控制台+画面提示） ----------------------
        if fall_detected:
            # 控制台红色告警（仅支持终端/命令行）
            print("\033[91m⚠️ ！！！！！！！！！！！⚠️\033[0m")
            # 画面顶部添加红色告警文字
            cv2.putText(frame, "⚠️ 检测到跌倒！请及时查看 ⚠️", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

        # ---------------------- 显示画面 ----------------------
        cv2.imshow("👵 老人跌倒实时检测系统", frame)

        # 按 'q' 键退出检测
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("🛑 用户手动退出检测")
            break

    # -------------------------- 4. 释放资源 --------------------------
    cap.release()
    cv2.destroyAllWindows()
    print("✅ 摄像头已关闭，检测结束")

# -------------------------- 主函数调用 --------------------------
if __name__ == "__main__":
    # 替换为你的best.pt模型实际路径
    MODEL_PATH = r"E:\qimo\qimo1\runs\detect\train-6\weights\best.pt"
    
    # 启动摄像头检测
    # camera_id=0：默认摄像头，若外接摄像头可改为1
    fall_detection_camera(
        model_path=MODEL_PATH,
        camera_id=0,
        fall_thresh=0.5,  # 跌倒置信度阈值（建议0.6~0.7）
        safe_thresh=0.5   # 正常状态置信度阈值
    )