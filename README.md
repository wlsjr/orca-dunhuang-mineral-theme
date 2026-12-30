# 敦煌岩彩 · Orca 主题

以敦煌矿物颜料与岩层纹理为灵感的暖色深色主题。当前版本 **1.0.7**，本机实测 Orca **1.4.324**；清单要求 Orca >= 1.4.246。

## 功能

- 「敦煌岩彩 · 暖岩褐」应用主题、代码语法配色和静态层理壁纸。
- 「敦煌岩彩 · ANSI」终端配色。
- 文件图标：通用文件、文件夹、Markdown、TypeScript/JavaScript、JSON。
- 右侧「岩彩图鉴」：插画与石青、石绿、赭石、土黄色样。

原创层理壁纸与已批准图像的纯画裁取插画均内置，无联网、外部资源、主进程或额外能力。能力列表为空；图鉴使用隔离 HTML 面板，首次安装需按 Orca 提示批准运行。

## 安装和启用

1. 克隆仓库，或通过 GitHub Code → Download ZIP 下载并解压。私有仓库需要登录有读取权限的账号。
2. 在 Orca「设置 → 插件 → 从文件夹安装」中选择直接包含 `orca-plugin.json` 的文件夹，按提示批准隔离面板运行。
3. 在设置中分别选择应用主题「敦煌岩彩 · 暖岩褐」、终端主题「敦煌岩彩 · ANSI」、图标「敦煌岩彩 · 文件图标」。安装不会自动切换主题。
4. 终端 **Background Opacity 设为 60%（0.60）**，这是本机实测配置；低于 100% 才能透出壁纸，可按可读性调整。独立 Agent 聊天背景不透明度可从 0.78 起调，与终端设置相互独立。
5. 点击右侧边栏层叠图标打开「岩彩图鉴」。本地安装可运行 `orca plugin open local.dunhuang-mineral-theme --panel atlas --json`；其他安装来源的插件键以 `orca plugin list --json` 为准。

岩彩图鉴仅显示在右侧插件面板内。原生文件标签由 Orca 在打开文件的编辑器区域显示；本插件提供配色和文件图标，不会在终端或 Agent 聊天中额外生成文件标签。全窗双视图需选择主题后自行确认布局。

## 校验与打包

源码可直接从文件夹安装，无需编译。使用 Python 3 标准库打包，无需图像处理库或本机素材路径：

```powershell
orca plugin validate . --json
python build.py
```

生成 `dist/dunhuang-mineral-theme-1.0.7.zip`，解压到新文件夹后按上述步骤安装。压缩包只包含清单、面板、README、LICENSE 和主题资源。

## 内置画作预览

![岩彩图鉴插画](assets/atlas.png)

此图为插件内置画作资源，实际显示范围随 Orca 面板宽度调整。

## 许可

整个插件采用 [MIT License](LICENSE)，授权范围包括全部代码、主题配置、文件图标、文档，以及 assets/ 下的壁纸和插画（含 atlas.png、strata.webp）。允许使用、复制、修改、分发及商业使用，须保留版权声明和许可文本。

## 社区市场

[市场详情与索引状态](https://www.onorca.dev/plugins/wlsjr/orca-dunhuang-mineral-theme)。发布标签为 v1.0.7；标签提交固定后不会移动。市场自动索引前，可在 Orca 从 Git URL 安装 https://github.com/wlsjr/orca-dunhuang-mineral-theme/releases/tag/v1.0.7，或运行：

```powershell
orca plugin install wlsjr/orca-dunhuang-mineral-theme@v1.0.7 --json
```

安装身份为 wlsjr.dunhuang-mineral-theme。按当前官方清单参考，publisher 已弃用，由仓库所有者 wlsjr 推导，因此不在清单中填写；engines.orca 保持 >=1.4.246，满足省略 publisher 和 HTML 面板 ui 字段的最低版本要求。repository 指向公开源仓库。

压缩包同时包含 LICENSE；dist、.orca、node_modules 和缓存不提交到发布标签，市场从标签提交读取资源。

## 1.0.5 资源精简

删除被 WebP 替代的旧 strata.png（2,627,535 字节），同时移除其被覆盖的 CSS 引用。壁纸、图鉴背景和色样继续使用原有 strata.webp（1672×941），图鉴插画保持 atlas.png，不改变显示尺寸或引入联网资源。旧版本资源同样保留其 MIT 授权。

社区目录对 1.0.3 记录 under-review / size，表示该版本未收录；资源精简不代表审核已经通过。官方公开上架规则允许 PNG/WebP 图片，但未公开 size 审核数值门槛。若新版仍待审核，需等待维护者处理，以市场页和公开目录状态为准。

## 市场效果预览

![真实操作区：清单、终端输出与主题文件树](assets/preview.webp)

![真实终端命令、输出与岩彩图鉴](assets/terminal-preview.webp)

两张预览均为 Orca 1.4.324 中真实启用岩彩主题后的工作区实拍，展示公开仓库清单、实际执行的 PowerShell 命令和真实输出。主图带文件树，第二张带岩彩图鉴；终端背景不透明度保持实机设置。截图时使用简短的 PS demo> 提示符，隐藏私人侧栏，裁去标签栏与状态栏，没有绘制界面或叠加代码文字。画面记录拍摄时公开版本 1.0.6 的内容，主题、壁纸和图鉴渲染资源与本版一致。

截图采集为原生 1616×860 JPEG，再无缩放裁为 1560×800；提供 PNG 审阅图，市场包使用同尺寸 WebP 以控制下载大小。全部预览同样采用 MIT License。

## 搜索图标

清单 icon 使用 assets/icon.webp：由现有 MIT 岩彩插画裁成 256×256 方形，供市场搜索列表和名称旁的小图使用。封面和图库仍使用原实机预览图，图标不替代应用效果截图。
