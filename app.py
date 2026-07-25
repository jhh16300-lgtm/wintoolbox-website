"""
官网 Flask项目
模板分离架构：templates存放所有网页，base.html公共母版
访问 / → 跳loading；直接访问 /home 跳过动画
新增接口：/api/get_tool/<tool_name> 供Windows工具箱客户端下载工具源码
"""
import os
from flask import Flask, send_from_directory, redirect, url_for, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_FOLDER = os.path.join(BASE_DIR, "static")
TEMPLATE_FOLDER = os.path.join(BASE_DIR, "templates")
# 存放所有工具源码的目录（你手动新建这个文件夹，放入全部xxx.py工具）
TOOL_SOURCE_FOLDER = os.path.join(BASE_DIR, "tool_source")
os.makedirs(TOOL_SOURCE_FOLDER, exist_ok=True)

app = Flask(
    __name__,
    static_folder=STATIC_FOLDER,
    template_folder=TEMPLATE_FOLDER
)

DOWNLOAD_FOLDER = os.path.join(BASE_DIR, 'downloads')
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
INSTALLER_FILENAME = 'WinToolBox_Setup_v1.0.exe'

def get_installer_info():
    file_path = os.path.join(DOWNLOAD_FOLDER, INSTALLER_FILENAME)
    exists = os.path.exists(file_path)
    size_text = "约 45 MB"
    if exists:
        size_bytes = os.path.getsize(file_path)
        mb = size_bytes / 1024 / 1024
        size_text = f"{mb:.1f} MB"
    return {
        "exists": exists,
        "version": "V1.0",
        "size": size_text,
        "system": "Windows 10 / 11"
    }

# 根路径跳转loading动画页
@app.route('/')
def root_redirect():
    return redirect(url_for('loading_page'))

# 开场加载动画页面
@app.route('/loading')
def loading_page():
    return render_template("loading.html")

# 首页
@app.route('/home')
def index():
    info = get_installer_info()
    return render_template("index.html", info=info)

# 产品介绍
@app.route('/intro')
def intro():
    return render_template("intro.html")

# 更多版本
@app.route('/version')
def version():
    return render_template("version.html")

# 更新日志
@app.route('/changelog')
def changelog():
    return render_template("changelog.html")

# 联系我们
@app.route('/contact')
def contact():
    return render_template("contact.html")

# 功能按键页面
@app.route('/tools')
def tools():
    return render_template("tools.html")

# =========【新增】工具箱客户端下载工具源码接口 =========
@app.route("/api/get_tool/<tool_name>")
def api_get_tool(tool_name):
    # 安全过滤，防止路径穿越
    safe_filename = os.path.basename(tool_name)
    target_file = os.path.join(TOOL_SOURCE_FOLDER, safe_filename)
    if not os.path.isfile(target_file):
        return "工具文件不存在", 404
    return send_from_directory(TOOL_SOURCE_FOLDER, safe_filename, as_attachment=True)

# 安装包下载
@app.route('/download')
def download():
    file_path = os.path.join(DOWNLOAD_FOLDER, INSTALLER_FILENAME)
    if not os.path.exists(file_path):
        return "安装包不存在，请先运行 build.bat 打包生成", 404
    return send_from_directory(DOWNLOAD_FOLDER, INSTALLER_FILENAME, as_attachment=True)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)