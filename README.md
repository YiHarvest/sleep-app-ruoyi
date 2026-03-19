## 开发

```bash
# 克隆项目
git clone https://gitee.com/y_project/RuoYi-Vue

# 进入项目目录
cd ruoyi-ui

# 安装依赖
npm install

# 建议不要直接使用 cnpm 安装依赖，会有各种诡异的 bug。可以通过如下操作解决 npm 下载速度慢的问题
npm install --registry=https://registry.npmmirror.com

# 启动服务
npm run dev
```

浏览器访问 http://localhost:80

## 发布

```bash
# 构建测试环境
npm run build:stage

# 构建生产环境
npm run build:prod
```

## 预览

```bash
# 本地预览构建产物（使用内置预览脚本）
npm run preview
# 或将 dist/ 目录部署到任意静态服务器（如 nginx、GitHub Pages）
```

## GitHub Actions 与 Pages

- 已配置工作流：
  - CI 构建：.github/workflows/ci.yml（push/PR 到 main 自动构建）
  - Pages 部署：.github/workflows/deploy-pages.yml（push 到 main 自动部署到 GitHub Pages）
- 启用 GitHub Pages：
  1. 打开仓库 Settings → Pages
  2. 在 “Build and deployment” 中选择 “Source: GitHub Actions”
  3. 推送到 main 后，Actions 会自动生成并发布页面
- 访问地址（启用后）：https://YiHarvest.github.io/sleep-app-ruoyi/

CI 状态：
[![CI](https://github.com/YiHarvest/sleep-app-ruoyi/actions/workflows/ci.yml/badge.svg)](https://github.com/YiHarvest/sleep-app-ruoyi/actions/workflows/ci.yml)
[![Deploy Pages](https://github.com/YiHarvest/sleep-app-ruoyi/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/YiHarvest/sleep-app-ruoyi/actions/workflows/deploy-pages.yml)
