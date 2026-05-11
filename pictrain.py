from ultralytics import YOLO
from multiprocessing import freeze_support

if __name__ == '__main__':
    freeze_support()
    
    # 加载预训练模型
    model = YOLO(r"E:\qimo\qimo1\ultralytics-main\ultralytics-main\yolo11n.pt")
    
    # 训练配置：兼顾fall高识别+safe小幅提升
    results = model.train(
        data=r"E:\qimo\qimo1\laying_dataset\dataset.yaml",
        epochs=45,          # 40→45：给模型更多时间学safe特征
        imgsz=640,
        batch=2,            
        device=0,
        patience=20,        # 15→20：延长早停，避免提前终止
        save=True,
        plots=True,
        workers=0,
        
        # 🔴 核心调整：平衡两类的分类权重
        single_cls=False,      
        cls=1.5,               # 1.2→1.5：小幅提升分类损失，同时兼顾两类
        box=5.5,               # 6.0→5.5：平衡框损失，不压制safe类学习
        iou=0.55,              # 0.5→0.55：更严格的IOU，减少safe类框重叠
        conf=0.45,             # 0.5→0.45：稍降低训练置信度，让safe类更多被识别
        
        # 🟢 数据增强：轻微放开，帮助学safe类特征
        mixup=0.05,            # 0.0→0.05：极轻微混合增强，不混淆两类
        hsv_h=0.015,           # 0.01→0.015：轻微色调增强，适配safe类不同场景
        flipud=0.15,           # 0.1→0.15：小幅提升翻转，学safe类不同姿态
        mosaic=0.4,            # 0.3→0.4：适度提升马赛克，增强safe类泛化
        close_mosaic=15,       # 10→15：晚一点关闭马赛克，多学safe类特征
        copy_paste=0.05,       # 0.1→0.05：降低复制粘贴，避免干扰safe类
        
        # 🔵 优化器&学习率：更适配两类均衡
        optimizer="SGD",       
        lr0=0.0009,            # 0.0008→0.0009：小幅提升学习率，加快safe类学习
        lrf=0.009,             # 0.008→0.009：缓慢衰减，稳定学两类特征
        warmup_epochs=4,       # 5→4：缩短预热，快速进入正常学习
        weight_decay=0.0001,   # 0.0002→0.0001：降低权重衰减，不压制safe类
        
        # 🟡 正则化：防止过拟合，保护safe类学习
        dropout=0.06,          # 0.08→0.06：降低失活率，保留更多safe类特征
        val=True               
    )

    print("✅ 训练完成！最佳模型在 runs/detect/train/weights/best.pt")