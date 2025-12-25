# Mom生日页面GitHub Pages部署指南

## 部署步骤

### 方法1：手动上传（最简单）
1. 访问 https://github.com 并登录
2. 创建新仓库，名称建议：`mom-birthday-page`
3. 上传 `Mom.html` 文件，并将其重命名为 `index.html`
4. 在仓库设置中启用 GitHub Pages
5. 访问您的页面：`https://[您的用户名].github.io/mom-birthday-page`

### 方法2：一键部署脚本（需配置Git后使用）
```bash
# 请先确保Git已正确安装并配置
git init
git add .
git commit -m "发布妈妈生日页面"
git branch -M main
git remote add origin https://github.com/[您的用户名]/mom-birthday-page.git
git push -u origin main
```

### GitHub Pages配置说明
- 分支：main
- 根目录：/(root)
- 自定义域名：可选
- HTTPS：自动启用

## 页面功能
- 精美的生日祝福界面
- 祝福留言系统
- 相册展示
- 动态特效

## 技术支持
如需帮助，请检查：
1. Git是否正确安装并添加到PATH
2. GitHub账号权限
3. 网络连接状况