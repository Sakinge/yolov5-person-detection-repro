# YOLOv5 单类人形检测 · 复现记录

> 在**汪子健老师**指导下完成的 YOLOv5 单类（person）检测复现实验。
> 复现对象是汪老师 Gitee 上的 [wzjahucm/yolov5](https://gitee.com/wzjahucm/yolov5) —— 一个基于 Ultralytics YOLOv5 的单类检测工程。
>
> 本仓库**只收录我自己产出的东西**：一次完整的训练复现结果、一个网页 Demo 脚本、以及用 Apifox 联调这个 Demo 的截图。
> **上游源码、数据集与预训练权重版权归汪子健老师，均未包含在本仓库中。**

![训练曲线](docs/screenshots/training-curves.png)

---

## 我做了什么 / 没做什么

先把边界写清楚，避免误解：

| | 内容 |
|---|---|
| ✅ **复现训练** | 用上游提供的数据集，从 `yolov5s.pt` 起训 100 个 epoch，在本机 CPU 上跑出 mAP@0.5 = **0.814** 的模型 |
| ✅ **网页 Demo** | 自己写的 `flask_yolo_view.py`：上传图片 → 调 YOLOv5 推理 → 页面直接回显带框结果 |
| ✅ **接口联调** | 用 Apifox 以 `form-data` 调自己的 Demo 接口，验证请求参数与响应 |
| ❌ **检测/训练框架** | YOLOv5 来自 Ultralytics，训练脚本的改造由**汪子健老师**完成，不是我写的 |
| ❌ **数据集** | `human_detection_dataset`（39 训练 / 8 验证）由汪老师采集与标注，版权归其所有，未随本仓库分发 |

## 复现结果

| 指标 | 值 |
|---|---|
| mAP@0.5 | **0.814** |
| mAP@0.5:0.95 | 0.416 |
| Precision | 0.773 |
| Recall | 0.750 |
| 训练配置 | 100 epochs / batch 2 / imgsz 640 / SGD / CPU / 单类 person |
| 完成时间 | 2026-04-29 |

| 训练曲线（100 轮） | 混淆矩阵 |
|---|---|
| ![](docs/screenshots/training-curves.png) | ![](docs/screenshots/confusion-matrix.png) |

| PR 曲线 | 训练日志 |
|---|---|
| ![](docs/screenshots/pr-curve.png) | ![](docs/screenshots/training-log.png) |

损失从 `box_loss 0.080 → 0.025`、`obj_loss 0.028 → 0.009`，mAP@0.5 在第 40 轮左右开始爬升、最终稳定在 0.8 上下 —— 与曲线一致。

## 网页 Demo

`flask_yolo_view.py` 是我自己写的一个最小可用 Demo：

- 直接用 `torch.hub.load('./', 'custom', path=..., source='local')` 加载本地 YOLOv5 仓库，不依赖额外的服务端；
- 上传的图片读到内存后用 `cv2.imdecode` 解码，推理完 `results.render()` 画框，再 `cv2.imencode` 转 base64 内联回页面；
- 整个交互只有一个页面，没有前端框架。

因为要加载 YOLOv5 本地源码，运行前需要把本脚本放进一个 YOLOv5 仓库目录下：

```bash
# 1. 准备 YOLOv5 环境（用 YOLOv5 上游仓库自带的 requirements.txt）
pip install -r requirements.txt

# 2. 把本仓库的 flask_yolo_view.py 放到 YOLOv5 根目录
# 3. 权重：默认读同目录的 yolov5s.pt（通用 80 类预训练权重，需自行下载）
#    也可以改成自己的人形检测权重，路径在脚本第 13 行
python flask_yolo_view.py
# 按脚本里配置的端口访问（仓库中这一版是 8000）
```

### 运行效果

启动后浏览器访问，上传一张图片就能看到带框的检测结果：

| 初始界面（未上传） | 上传图片后的结果 |
|---|---|
| ![](docs/screenshots/web-demo-form.png) | ![](docs/screenshots/web-demo-detect.png) |

终端里可以看到模型加载信息（213 层 / 7,225,885 参数 / 16.4 GFLOPs）和每次请求的访问日志：

![终端启动与请求日志](docs/screenshots/web-demo-console.png)

## 用 Apifox 联调

用 Apifox 以 `POST` + `form-data`（字段 `image`，类型 `file`）调用上面这个 Demo 接口，返回 `200`，说明请求构造与响应链路是通的：

![Apifox 请求配置](docs/screenshots/apifox-request.png)

> 截图里请求的是 `127.0.0.1:5000`，那是当时本地启动的端口；仓库里这一版脚本默认端口改成了 8000，两者不影响接口行为。

## 环境

运行环境是 Python 3.9 + `torch 2.2.2+cpu`，依赖按 YOLOv5 上游仓库的 `requirements.txt` 安装即可。

> 本仓库**不附个人环境的 pip freeze** —— 上游仓库里那份 `myrequirements.txt` 是汪老师的环境快照，不代表我这边，因此没有收录。

## 来源与版权声明

| 内容 | 来源 | 本仓库是否包含 |
|---|---|---|
| YOLOv5 框架 | [Ultralytics YOLOv5](https://github.com/ultralytics/yolov5)，AGPL-3.0 | ❌ |
| 改造后的训练/推理脚本、检测接口 | **汪子健老师** · [gitee.com/wzjahucm/yolov5](https://gitee.com/wzjahucm/yolov5) | ❌ |
| 人形检测数据集（39 + 8 张） | 同上（汪子健老师采集标注） | ❌ |
| 预训练权重 `yolov5s.pt` / `yolov5s_human_det.pt` | 同上 | ❌ |
| `flask_yolo_view.py`、训练结果与运行截图、README | **本人整理** | ✅ |

- 本仓库**不包含数据集图像或监控画面**；截图除 matplotlib 图表与终端日志外，Demo 效果图里那张被检测的图片是**网络素材**，仅用于演示接口输出，不属于本仓库资产；
- 复现对象与数据集的权利归**汪子健老师**所有，此处仅作学习记录与技术交流；如需使用上游代码，请遵守 AGPL-3.0 并同时署名 Ultralytics 与汪子健老师。

## 致谢

感谢**汪子健老师**提供 YOLOv5 单类检测的工程框架与数据集，并指导本次复现训练；本仓库只展示我在此基础上做的训练复现、网页 Demo 与接口联调部分。

## 局限

- 训练在 CPU 上完成、batch 只有 2，收敛偏慢；
- 只复现了训练与最小 Demo，没有做服务化部署、并发压测；
- 数据集规模很小（39 张训练图），换场景后效果会明显下降。

## 许可

[MIT License](LICENSE) —— 仓库中由我编写的代码与文档可自由使用，保留版权声明即可。

> 第三方内容（如 STM32 标准外设库、iTransformer 模型实现、上游数据集等）仍遵循其各自的许可证，详见上方的「来源与版权」说明。
