# -*- coding: utf-8 -*-
import os

# 配置
software_name = "智壤速析"
version = "V1.0"
full_header = f"{software_name}—基于光谱智能的土壤健康快检系统 {version}"
author = "李孔明"
language = "Python 3.11"
description = "本软件通过可见近红外光谱与XGBoost算法，实现土壤有机质含量的快速预测，提供Web端SaaS服务。"

# 需要合并的 Python 文件（按顺序）
files = ['app.py', 'train.py', 'make_data.py', 'step1_visualize.py', 'predict.py']

# 读取所有代码，压缩连续空行
all_lines = []
for f in files:
    if not os.path.exists(f):
        print(f"警告：{f} 不存在，已跳过")
        continue
    with open(f, 'r', encoding='utf-8') as file:
        all_lines.append(f"# ========== 文件：{f} ==========")
        lines = file.readlines()
        lines = [line.rstrip('\n') for line in lines]
        # 压缩连续空行（保留单个空行）
        cleaned = []
        prev_empty = False
        for line in lines:
            if line.strip() == "":
                if not prev_empty:
                    cleaned.append("")
                    prev_empty = True
            else:
                cleaned.append(line)
                prev_empty = False
        all_lines.extend(cleaned)

# 添加首尾标识和软件信息
all_lines.insert(0, "# 【源代码开始】")
all_lines.insert(1, f"# 软件名称：{software_name} {version}")
all_lines.insert(2, f"# 著作权人：{author}")
all_lines.insert(3, f"# 编程语言：{language}")
all_lines.insert(4, f"# 功能说明：{description}")
all_lines.append("# 【源代码结束】")

# 每页固定行数
lines_per_page = 50
total_lines = len(all_lines)
total_pages = (total_lines + lines_per_page - 1) // lines_per_page

# 生成 HTML
html_content = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>{full_header} 源代码</title>
<style>
    @page {{
        size: A4;
        margin: 2cm 1.5cm;
        @top-center {{
            content: "{full_header}";
            font-size: 10pt;
        }}
        @top-right {{
            content: "第 " counter(page) " 页 / 共 {total_pages} 页";
            font-size: 9pt;
        }}
    }}
    body {{
        font-family: Consolas, "Courier New", monospace;
        font-size: 9pt;
        line-height: 1.2;
        margin: 0;
        padding: 0;
    }}
    .page {{
        page-break-after: always;
    }}
    .page:last-child {{
        page-break-after: auto;
    }}
    pre {{
        margin: 0;
        padding: 0;
        white-space: pre-wrap;
        word-wrap: break-word;
        font-family: Consolas, "Courier New", monospace;
        font-size: 9pt;
        line-height: 1.2;
    }}
</style>
</head>
<body>
'''

# 按每页 50 行切分
for page_num in range(total_pages):
    start = page_num * lines_per_page
    end = min(start + lines_per_page, total_lines)
    page_lines = all_lines[start:end]
    code = "\n".join(page_lines)
    html_content += f'<div class="page"><pre>{code}</pre></div>\n'

html_content += '''
</body>
</html>
'''

# 写入文件
with open("source_code.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"已生成 source_code.html，总代码行数：{total_lines}，共 {total_pages} 页（每页 {lines_per_page} 行）")
print("请用浏览器打开该文件，然后按 Ctrl+P 打印，选择“另存为 PDF”即可。")
print("生成的 PDF 将包含正确的页眉（含版本号）、页码（右上角）、每页 50 行代码。")