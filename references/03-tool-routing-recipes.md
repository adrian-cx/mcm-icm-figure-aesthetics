# 03 工具协同与复现配方

按入口选管线。先定实宽、画区和数据口径，再用下列配方锁定图层。色板与字号见 [02 色彩与排版](./02-color-and-typography.md)。

## Python 统计层

### 基础样式与固定色尺

在 `mpl.rc_context(style)` 中应用。网格按需在单轴启用。Matplotlib 源保持实宽，裁框只有在确需改版时使用，随后复算文字与有效 DPI。

```python
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize

style = {
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.facecolor": "white", "savefig.dpi": 300,
    "pdf.fonttype": 42, "svg.fonttype": "none",
    "font.family": "sans-serif", "mathtext.fontset": "stixsans",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "axes.prop_cycle": mpl.cycler(color=["#3B608E", "#A73730"]),
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#8C96A0", "axes.linewidth": 0.8,
    "axes.labelsize": 9.5, "axes.titlesize": 10.5,
    "xtick.labelsize": 8.2, "ytick.labelsize": 8.2,
    "axes.axisbelow": True, "grid.color": "#E6EAF0", "grid.linewidth": 0.45,
    "legend.frameon": False, "legend.fontsize": 8.2, "lines.linewidth": 2.0,
}
```

- 用 `fig.add_gridspec`／`subgridspec` 给主次图、色尺、行头和引线分槽。如 `gs[:, :2]` 主证据，`gs[0, 2]` 对照，`gs[1, 2]` 差值。含色条的同类图把色条放到单独 `cax`，用 `ax.get_position()` 核有效画区。
- 异形网格的自动布局出现画区塌缩或 3D 标签相撞时，固定版芯宽，用 `GridSpec` 显式设置 `left/right/top/bottom` 与 `hspace/wspace`。先疏化重复刻度，给轴名和外标槽留净距，再按证据调整总高度。
- 2×3 栅格设 `width_ratios=[1,1,1,.06]`。同量栅格对齐 CRS、`extent`、`origin`、像元边界、掩膜与 `Normalize`。均匀格使用 `imshow(..., interpolation="nearest")`，非等距格用真边网格。固定空间纵横比，外侧留刻度。`fig.colorbar(im, cax=cax, label=unit, extend=extend)`。多变量为各自的量配色尺，共用观察域。
- 由选用色板的锚点构造 `LinearSegmentedColormap.from_list`，用 `.with_extremes(bad="#D5DBE1")` 标缺测。不同样本量比较先选计数或率，在颜色尺或图注说明分母与截断范围。

### 局部窗、端帽与点边

- `ax.inset_axes([x,y,w,h])` 设局部窗，以本轴比例坐标摆放，按实际 ROI 取原数据、范围和方向。`indicate_inset_zoom` 可连同轴窗。跨轴用 `ConnectionPatch`，源端 `coordsA="data"`、窗端 `coordsB="axes fraction"`，两角显式对应后 `fig.add_artist`，必要时 `set_in_layout(False)`。输出核图层和剪切。
- `fill_between(x, lo, hi, linewidth=0, alpha=.18, zorder=1)` 上叠实线。密集背景点用小点无描边，另设焦点 `scatter` 层，可用 `edgecolors="white", linewidths=.45`。
- 复杂背景的主线可套 `path_effects.Stroke(linewidth=2.6, foreground=paper)` 与 `path_effects.Normal()`，适用于约 `1.6 pt` 主线。窄衬只保留足够的净空。
- 配对横条用 `barh`，真实端值以 `vlines` 定帽。`FancyArrowPatch((before,y), (after,y), arrowstyle="-|>", mutation_scale=7, linewidth=.9, shrinkA=0, shrinkB=0)`。用 `ax.transData` 和 DPI 将端距换算为 pt，空间不足时画双端点及 Δ。
- 内嵌键用可复用实际符号。预留共享 `fig.legend(frameon=False)`，调用 `canvas.draw()` 后读取文字和键的 `get_window_extent(renderer)`，按渲染字框定尾标密度与净距。

### 常用 O 奖组合

| 结构 | Python 实现 |
| --- | --- |
| 原函数＋导数，Parity＋有符号误差 | `axvspan` 画同期浅带，导数各自单位。Parity 同比例和 `y=x`，残差以零线分两侧 |
| 权衡区＋最优点 | `axvspan(..., alpha=.12)` 配白边星。最优标注与正文值出自同一记录 |
| 双森林＋相关矩阵，三线表＋森林 | 相关上三角 mask 和色尺专槽。森林与表同一行心 `axhspan` 加暖米行，`errorbar` 超界标截断，比值基线为 1 |
| 联合＋边缘 KDE，有序档分布 | `GridSpec(2,2)` 从 4 比 1 轴比试排，边际共享 x/y。离散档可用 ECDF 或点列，图注给单点代表量 |
| 空间路线及换乘 | GeoPandas／rasterio 对齐 CRS、范围及 mask。`LineCollection` 叠细路网，站点按状态设环或端点。重投影后复算比例尺和北向 |

## 条件、时序与证据轨

### 条件密度阶梯、分类归因、数值响应面

- **密度阶梯**按情景对实际样本用一致的带宽规则与支持域，各层概率密度归一。等距情景槽写出实际参数值，连续参数轴按真坐标。由远及近 `fill_between(x, offset, offset + gain*density)`，一套 `gain` 和密度参考高度，浅面加细边以免叠区压尾。要直接比峰高和尾部时给共 y 小倍图，离散分布保留真实档和占比。
- **分类归因**按 `(目标,条件,类别)` 重索引，`pcolormesh(..., shading="flat")` 或分面点线绘条件剖面。每个面板用同一类别序，缺键遮罩或留空。类别间以显式分隔示意，代表条件以符号、极值及穿零位置直标。下方放共类序 `boxplot` 或点列，基线随目标尺度定义。跨目标数值比较需同归因定义、基准样本及单位。
- **数值响应面**在两个自变量都具连续数值意义时画真曲面。连续模型可 `plot_surface(X,Y,Z,rcount=Z.shape[0],ccount=Z.shape[1],shade=False,cmap=cmap,norm=norm)`，各面锁相机、展示域、`zlim` 和色尺。阈值模型用原定义的分段面片或 `pcolormesh(x_edges,y_edges,Z,shading="flat")` 核边。竖面限有明确几何意义的区域。配同口径剖线查遮挡、阶跃和零等值线，模型域外保留空白。

### 年序趋势、同轴摘要与极轴值序

- 每一指标一行，`subgridspec` 给时序大槽、`sharey` 的摘要小槽、极轴、独立 `cax`。保留原单位及统计区间定义。阶段编码用实点形状与浅区，摘要标实际 Δ 及基准。斜率／相对变化与绝对差分别注明。
- 用观测 ID 生成年份、期别及值序。数值相同的记录按 ID 稳定排列并保留并列。极轴设 `set_theta_zero_location("N")`、`set_theta_direction(-1)`，角中心为 `(arange(n)+.5)*2π/n`，扇宽约 `0.88–0.92` 个角槽。低端基准 `v0` 已定义时用 `bar(theta, value-v0, bottom=r0)`，物理值 `v` 的刻度放在 `r0+v-v0`，按原 `value` 着色。切口标排序方向，环外短划或符号标期别。
- 不同指标各自排名时以 ID 查回同一年。环外仅排关键与规则抽样年份，跨半圆翻转字向。用 `set_rlabel_position` 把径向刻度挪到净区。量值跨两侧基准或扇区太密时用直接标值的线性排行，保留同一观测键。

### 组成、微分布、注释热图与外标

- 按唯一 `row_ids` 和分组 `column_ids` 重排组成、年龄／条件分布、主矩阵和附带轨。为行画共享数据轴，行中心设 `i+.5`，`pcolormesh` 行边用 `0…n`。组成轨按真实分母选比例 `0–1` 或百分数 `0–100%`，微分布说明局部或全局归一。缺类别以原位留空。
- `subgridspec` 分给键列、多个窄轨、数据格和外标槽。顶端区域与亚型轨共享热图真实 x 边界，区间分隔用 `axvline` 或窄白槽，连续像元无内部格缝。跨地区伪时间遵循实际标定。色尺置于扇出走线槽外。点云、密度底或热图可单层栅格化，轨、标尺和文字保留矢量。
- 数组同时输出 `(id, row_center, group)` 和图内坐标。以同一主键配对两栏语义锚，扇出折线从行中心经槽位接标签栏，按渲染字框移字或减少标签。照片及显微通道用真实图层，标尺由各窗口原始校准给出。

## 三维数据与轴测机制

### 三轴点云、低墨投影和量键

- 用 mplot3d `set_proj_type("ortho")`、`view_init`、`set_box_aspect` 和范围锁定镜头、读数与配对。轴表示真实数据维度，类别间不插值。对同组 `(x,y,z)` 复制坐标，仅把对应坐标替换为后侧轴面常量，画较小、无描边的低 alpha 影点。`depthshade=False` 保全主点的原编码色，重点区域核遮挡并配二维投影或切片。
- 面积量以 `scatter(..., s=area(weight))` 的 pt² 映射并生成同函数大小键，注明缩放和截断。点数多时给少量实边焦点。若独立任务重用“Cluster 1”，键写出所属数据域。同尺度的策略小倍图共享数值轴。

### 真时空体素、爆炸片与事件轨迹

- 以 `(t,row,col)` 对齐真实日期边、空间格、强度、掩膜和事件 ID。经纬数据按目的用合适投影，标明空间和时间单位。对 `ax.voxels` 重排占据和面色数组到 `(col,row,t)`，顶点用 `np.meshgrid(x_edges,y_edges,t_edges,indexing="ij")`。`shade=False` 保持量尺颜色。稀疏长序列可从占据数组提取可见平面面片用 `Poly3DCollection`。
- 邻接及时间合并按研究定义计算。扫描帧沿同一投影格保留体素状态，爆炸日期层只增加展示空隙。在共同格和日期下取每个事件的切片，按确定的代表点连轨迹（地理质心可据格实际面积加权）。无数据、未发生及新事件用可查的间隔与 ID，跨日补线须有明示定义。
- 顶图的强度、算法帧的扫描状态和侧窗的事件 ID 分别用本语义键。由 Python 导出日层、外轮廓、代表点和对齐键，SVG 补画注释和图例。抽查日片和轨点的日期及参与像元，保留二维剖切供读数。

### 带三面共基点的轴测示意

- 在 SVG／TikZ 以 `p = O + x·ex + y·ey + z·ez` 投影共用顶点。两墙和地面取基向量对子，形体从同坐标生成面轮廓、物件接触点、弧线与端口。按面可见性与深度叠放，保持左右提示共基线。渐变裁在自身平面，箭尖和水平文字由印刷坐标另定位。示意图标明概念尺度，真实数据给物理轴和单位。

## HTML/SVG、TikZ 与混合画布

- CSS Grid 定模块、输出带、卡内净距和回路槽。单文件矢量以 `<g>`、`<text>`、`<tspan>`、`<path>` 输出，角色图标用 `<symbol viewBox="0 0 24 24">` 与 `<use href="#role">` 统一。由端口位置求曲线控制点，类别箭尖显式同色，圆线帽与圆线接统一。
- `<defs>` 同时记录局部裁框、渐变和箭标。下面是嵌在主 SVG 中的局部例，用实寸换算该例的线宽与箭尖，渐变限在非定量形体内。轮廓绘在剪切组之外保持细边。

```svg
<defs>
  <clipPath id="face"><polygon points="20,31 82,17 82,58 20,73"/></clipPath>
  <linearGradient id="tone" gradientUnits="userSpaceOnUse" x1="20" y1="31" x2="82" y2="58">
    <stop stop-color="#EAF4EE"/><stop offset="1" stop-color="#F6FAF8"/>
  </linearGradient>
  <marker id="tip" viewBox="0 0 8 6" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0 0 L8 3 L0 6 Z" fill="#3B608E"/>
  </marker>
</defs>
<rect x="20" y="17" width="62" height="56" fill="url(#tone)" clip-path="url(#face)"/>
<polygon points="20,31 82,17 82,58 20,73" fill="none" stroke="#8C96A0"/>
<path d="M88 42 C103 42 109 31 124 31" fill="none" stroke="#3B608E" stroke-linecap="round" marker-end="url(#tip)"/>
```

1. **主画布** · 先声明实际槽位、纸底和 ROI／行轨／切片锚点。Python 各源按槽位的最终宽度建图，导出保留原 `viewBox` 和页幅。
2. **导出锚点** · `fig.canvas.draw()` 后检查布局并冻结位置。`ax.transData.transform((x,y))` 得像素，按完整画布转 `(px/w,1-py/h)`，再乘 SVG 源框和目标槽。三维点先用 `proj3d.proj_transform(x,y,z,ax.get_proj())` 得投影二维分量，再转像素。换镜头重算，旋转 ROI 核四角。
3. **嵌套矢量** · 用 `<svg x="…" y="…" width="…" height="…" viewBox="…">` 保持源纵横比。将所有 `id`、`url(#…)`、`href` 和 CSS ID 选择器加本层前缀。若留等比信箱边，锚点加上 `preserveAspectRatio` 对齐偏移。主画布单层管理外标及连线。
4. **叠合验证** · 数据边界、裁框和外标共用源键，优先内嵌本地依赖。浏览器导出等 `document.fonts.ready` 和图像加载，锁印刷宽及 `deviceScaleFactor`。核色尺、剪切、公式字族与终导。剪切、渐变或箭标异常时用 Chromium／Inkscape 复导，或用 librsvg 预览。

### 导出与无字素材

- **成稿导出** · 同目录导出同名 PNG（嵌入实宽 `300–600 DPI`，供审片、预览及 Word）与矢量图。Python／混合用 `.pdf`，HTML/SVG 留 `.svg` 或出矢量 `.pdf`。Matplotlib 超密散点层设 `rasterized=True`，密集像元与体素可单层栅格化，照片用位图，文字、轴及可读轮廓用矢量。SVG 转曲另存，保留带字源。核印刷边距、背景及 PDF 的 MediaBox 和嵌字。LaTeX 插入矢量 PDF（SVG 可先转），核美赛整篇 PDF `≤20 MB`。
- **TikZ** · 探测 `pdflatex`／`xelatex`／`tectonic`，用 `standalone` 编译。深色方程焦条留给主耦合，白节点用 `rounded corners=4pt, line width=.8pt`，正交端口可用 `|-` 和 `-|`。也可在 SVG 合并核字后的矢量公式。
- **AI 无字＋精排** · 先定形体关系、视角、尺度和标注槽。形态或材质确需生成时，指定哑光局部材质、干净背景、留外标净空、无字无轴无箭头。校订形体后以 `<image>` 或 `imshow` 裁在本槽，SVG／TikZ 补真实标注。观测、标本、模拟结果和量尺来自对应的证据源。
