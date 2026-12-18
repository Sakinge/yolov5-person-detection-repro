# YOLOv5 Single-Class Person Detection · Reproduction Log

> Reproduction experiment of YOLOv5 single-class (`person`) detection completed under the guidance of **Prof. Zijian Wang**.
> The reproduction target is [wzjahucm/yolov5](https://gitee.com/wzjahucm/yolov5) on Gitee — a single-class detection project based on Ultralytics YOLOv5.
>
> This repository **only includes my own outputs**: one complete training reproduction result, a web demo script, and screenshots of API integration testing with Apifox.
> **The upstream source code, dataset, and pretrained weights belong to Prof. Zijian Wang and are not included in this repository.**

![Training Curves](docs/screenshots/training-curves.png)

---

## What I Did / Did Not Do

To make the boundaries clear and avoid misunderstanding:

| | Content |
|---|---|
| ✅ **Training Reproduction** | Trained for 100 epochs from `yolov5s.pt` using the upstream dataset on a local CPU, achieving **mAP@0.5 = 0.814** |
| ✅ **Web Demo** | Wrote `flask_yolo_view.py`: upload image → run YOLOv5 inference → display bounding-box results directly on the page |
| ✅ **API Integration Testing** | Tested the demo endpoint with Apifox using `form-data` to verify request parameters and responses |
| ❌ **Detection / Training Framework** | YOLOv5 is from Ultralytics, and the training script modifications were done by **Prof. Zijian Wang**, not me |
| ❌ **Dataset** | `human_detection_dataset` (39 train / 8 val) was collected and annotated by Prof. Wang; copyright belongs to him and it is not distributed with this repository |

## Reproduction Results

| Metric | Value |
|---|---|
| mAP@0.5 | **0.814** |
| mAP@0.5:0.95 | 0.416 |
| Precision | 0.773 |
| Recall | 0.750 |
| Training Config | 100 epochs / batch 2 / imgsz 640 / SGD / CPU / single-class `person` |
| Completed Date | 2026-04-29 |

| Training Curves (100 Epochs) | Confusion Matrix |
|---|---|
| ![](docs/screenshots/training-curves.png) | ![](docs/screenshots/confusion-matrix.png) |

| PR Curve | Training Log |
|---|---|
| ![](docs/screenshots/pr-curve.png) | ![](docs/screenshots/training-log.png) |

Losses decreased from `box_loss 0.080 → 0.025` and `obj_loss 0.028 → 0.009`, while mAP@0.5 began climbing around epoch 40 and stabilized around 0.8 — consistent with the curves.

## Web Demo

`flask_yolo_view.py` is a minimal viable demo I wrote:

- Uses `torch.hub.load('./', 'custom', path=..., source='local')` to load the local YOLOv5 repository directly without an external server;
- Reads the uploaded image into memory, decodes it with `cv2.imdecode`, draws bounding boxes via `results.render()`, and encodes it back as base64 with `cv2.imencode` to display inline;
- Single-page interaction with no frontend framework.

Because it loads the local YOLOv5 source code, place this script inside a YOLOv5 repository directory before running:

```bash
# 1. Prepare the YOLOv5 environment (using requirements.txt from the upstream YOLOv5 repo)
pip install -r requirements.txt

# 2. Place flask_yolo_view.py from this repo into the YOLOv5 root directory
# 3. Weights: defaults to yolov5s.pt in the same directory (general 80-class pretrained weights, download separately)
#    You can also switch to your own person-detection weights on line 13 of the script
python flask_yolo_view.py
# Access via the port configured in the script (port 8000 in this version)
```

### Demo Preview

After starting the server, open it in a browser and upload an image to view the detection result with bounding boxes:

| Initial UI (Before Upload) | Result After Uploading Image |
|---|---|
| ![](docs/screenshots/web-demo-form.png) | ![](docs/screenshots/web-demo-detect.png) |

The terminal displays model loading details (213 layers / 7,225,885 parameters / 16.4 GFLOPs) and access logs for each request:

![Terminal Startup and Request Logs](docs/screenshots/web-demo-console.png)

## API Testing with Apifox

Called the demo endpoint above with Apifox using `POST` + `form-data` (field `image`, type `file`), returning `200`, which verifies that the request format and response pipeline work end-to-end:

![Apifox Request Configuration](docs/screenshots/apifox-request.png)

> The screenshot shows a request to `127.0.0.1:5000`, which was the local port used at the time; the script in this repository defaults to port 8000, which does not affect endpoint behavior.

## Environment

The runtime environment is Python 3.9 + `torch 2.2.2+cpu`. Dependencies can be installed from the upstream YOLOv5 `requirements.txt`.

> This repository **does not include a personal `pip freeze`** — `myrequirements.txt` in the upstream repository is Prof. Wang's environment snapshot, not mine, so it is not included here.

## Sources & Copyright Notice

| Content | Source | Included in This Repo |
|---|---|---|
| YOLOv5 Framework | [Ultralytics YOLOv5](https://github.com/ultralytics/yolov5), AGPL-3.0 | ❌ |
| Modified training/inference scripts, detection API | **Prof. Zijian Wang** · [gitee.com/wzjahucm/yolov5](https://gitee.com/wzjahucm/yolov5) | ❌ |
| Person detection dataset (39 + 8 images) | Same as above (collected & annotated by Prof. Zijian Wang) | ❌ |
| Pretrained weights `yolov5s.pt` / `yolov5s_human_det.pt` | Same as above | ❌ |
| `flask_yolo_view.py`, training results & screenshots, README | **Compiled by me** | ✅ |

- This repository **does not include dataset images or surveillance footage**; apart from matplotlib charts and terminal logs, the detected image shown in the demo screenshot is **publicly sourced online media** used solely to demonstrate output and is not an asset of this repository;
- Rights to the reproduction target and dataset belong to **Prof. Zijian Wang**, and this repo is for study notes and technical exchange only; if you use the upstream code, please comply with AGPL-3.0 and credit both Ultralytics and Prof. Zijian Wang.

## Acknowledgements

Thanks to **Prof. Zijian Wang** for providing the YOLOv5 single-class detection project framework and dataset, and for guiding this reproduction training; this repository only showcases my training reproduction, web demo, and API testing work.

## Limitations

- Training was run on CPU with a batch size of 2, resulting in slower convergence;
- Only training reproduction and a minimal demo were implemented, without production service deployment or concurrency load testing;
- The dataset is very small (39 training images), so performance will drop noticeably on different scenes.

## License

[MIT License](LICENSE) — Code and documentation written by me in this repository may be used freely as long as the copyright notice is preserved.

> Third-party content (such as STM32 standard peripheral libraries, iTransformer model implementations, upstream datasets, etc.) remains subject to its respective licenses; see the "Sources & Copyright Notice" section above for details.
