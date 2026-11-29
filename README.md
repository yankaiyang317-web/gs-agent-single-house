# GSAgent Single House

从故居 3DGS 中提取的单体房屋场景，用于测试 Agent 是否会从清楚的一面自主绕到薄弱的一面，并采集有重叠的照片用于增强与补建。与 [gs-agent](https://github.com/yankaiyang317-web/gs-agent) 配合使用。

![默认初始视角](previews/initial_view.jpg)

## 下载与运行

```bash
git clone https://github.com/yankaiyang317-web/gs-agent-single-house.git
cd gs-agent-single-house
python scripts/verify_assets.py
python scripts/install_scene.py --agent-root /path/to/gs-agent
```

PLY、碰撞 GLB、配置和预览全部直接随仓库下载，无需 Git LFS 或额外数据包。安装脚本将资产复制到 Agent 项目的 `test_data/guju_single_house/`，新增 `scenes/guju_single_house.json`。若目标文件已存在，脚本停止，避免覆盖已有场景。

原项目的 machine25 MCP 服务中选择 `scene="guju_single_house"`。例如一段覆盖探索使用 `gs_configure_campaign(scene="guju_single_house", video_clips=1, objective="coverage")`，再按原项目的观察、移动与录制流程运行。场景资产目录须在服务容器中可见；原项目标准 compose 已挂载 `scenes` 和 `test_data`。

也可以在已安装 gs-agent 的 Python/CUDA 环境中直接加载本仓库配置：

```bash
python -m gs_mcp.server --scene-manifest /path/to/gs-agent-single-house/scenes/guju_single_house.json
```

## 场景设置

| 项目 | 当前设置 |
| --- | --- |
| 场景名 | `guju_single_house` |
| 高斯数 | 168,060 |
| 初始位置 | `[15, -45, 13]`，正对清楚的门窗立面 |
| 初始视角 | 960×720，fx=fy=480，cx=480，cy=360 |
| 世界向上 | `[0, -1, 0]` |
| 碰撞 | 从此房屋 PLY 生成的独立 GLB，体素分辨率 0.12 |
| 碰撞坐标变换 | `diag(-1,-1,1,1)`，已写入配置 |

![清楚面与薄弱面对比](previews/single_house_comparison.jpg)

原模型部分立面较清楚，另一侧仍有建筑结构，但模糊、漂浮和拉伸明显。两者相连，适合测试需要可见上下文的视频增强。此版本只提取和清理，未重新训练。未强制 Agent 绕行，也未向 Agent 提供背面位置提示。黑色是渲染背景，不代表建筑外存在待补建表面。

## 来源与验证范围

源模型为故居 `1lpn0524.ply`。先做空间包围盒裁剪，再按两个清楚视图的建筑轮廓视锥交集筛选高斯中心，去除大部分外围树木。仍可能残留树枝、漂浮，也可能删除轮廓边缘高斯；不是精确语义分割。源全场景、训练输入照片不包含在此仓库。

碰撞使用 splat-transform 3.0.0 连通筛选与平滑网格生成。起点检查通过；半径 14、16、19 的三条环绕测试路径，每条 72 个采样位置和 72 条相邻边均通过胶囊碰撞检查。朝房屋内部的探测会被阻挡。见 [验证记录](metadata/runtime_validation.json) 和 [提取记录](metadata/extraction.json)。这些是离线检查，不是自主 Agent 成绩，未证明所有路线均可行走；保留局部地面，未补造连续地面或天空。

此场景尚无完整背面 GT、固定 A/B 评分状态或补建成功结果。原始 PLY 的薄弱面也较差，不能把它渲染为“完整背面真值”。可用于环绕发现与增强补建可行性实验；严格评估真实背面恢复需要独立参考，或在原本清楚的区域设置可控退化。

完整 12 方位检查见 [环绕预览](previews/house_orbit.jpg)。相机矩阵保存在提取记录中，仅供复现实验，不会安装为 Agent 的预设轨迹。
