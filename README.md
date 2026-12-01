# 个人作品集网页（GitHub Pages 静态版）

纯静态 HTML / CSS / JS，无框架、无构建步骤、无外部字体或 CDN，国内网络与微信内置浏览器可直接打开。

## 文件结构

```
portfolio-site/
├── index.html            # 页面内容（全部文案都在这里）
├── style.css             # 样式
├── script.js             # 平滑锚点、轻微淡入、一键复制邮箱
├── .nojekyll             # 让 GitHub Pages 按原样发布（不要删）
├── README.md
├── assets/
│   └── images/
│       ├── 01-prop-1.jpg   01-prop-2.jpg    # 01 道具与手工
│       ├── 02-space-1.jpg  02-space-2.jpg   # 02 空间落地
│       ├── 03-film-1.jpg   03-film-2.jpg    # 03 影视场景
│       └── *.svg                            # 同名 SVG 占位备份，可删
└── tools/
    └── gen_placeholders.py  # 重新生成占位图的脚本，可删
```

## 替换图片

1. 准备横版图片，建议 16:10（如 1600×1000），JPG，单张尽量 < 500KB（微信里打开更快）。
2. 用**完全相同的文件名**覆盖 `assets/images/` 里对应的 `.jpg`，例如真实照片改名为 `01-prop-1.jpg` 后替换。
3. 文件名区分大小写，后缀必须是小写 `.jpg`。
4. 图片会按 16:10 裁切居中显示；比例不同也不会变形。

## 需要补充的内容（在 index.html 里搜索「待补」）

- 软件能力层级（能力层级待补）
- 周庄影城项目的面积/工期（面积/工期待补）
- 院校名称与年份（具体院校名称与年份待补）
- 邮箱 / 微信 / 电话：邮箱要改两处——`data-email="..."` 和标签里显示的文字，复制按钮复制的是 `data-email` 的值。

## 部署到 GitHub Pages

### 方式一：网页上传（不用命令行）

1. 登录 GitHub，右上角 **+ → New repository**，填仓库名（如 `portfolio`），选 **Public**，点 **Create repository**。
2. 在新仓库页面点 **uploading an existing file**，把 `portfolio-site` 文件夹**里面的**所有文件和文件夹拖进去（`index.html` 要在仓库根目录），点 **Commit changes**。
   - 注意：`.nojekyll` 是隐藏文件，macOS 访达里按 `Cmd + Shift + .` 显示后再一起拖入；漏掉通常也能正常显示。
3. 进入 **Settings → Pages**，Source 选 **Deploy from a branch**，Branch 选 **main**，文件夹选 **/ (root)**，点 **Save**。
4. 等 1–3 分钟，页面顶部会出现网址。

### 方式二：git 命令行

先在 GitHub 上建好空仓库（不要勾选添加 README），然后在本文件夹里执行：

```bash
cd portfolio-site
git init
git add .
git commit -m "init portfolio"
git branch -M main
git remote add origin https://github.com/你的用户名/仓库名.git
git push -u origin main
```

然后同上第 3 步：**Settings → Pages → Deploy from a branch → main / (root) → Save**。

以后更新：改完文件后执行 `git add . && git commit -m "update" && git push`，1–3 分钟后自动生效。

### 访问地址

- 普通仓库：`https://你的用户名.github.io/仓库名/`
- 如果仓库名就是 `你的用户名.github.io`：`https://你的用户名.github.io/`

页面全部使用相对路径，两种地址都能正常显示。更新后如看不到变化，在微信里刷新或在链接后加 `?v=2`。
