
import openai
import os
from datetime import date
import yaml
import httpx
import requests
from bs4 import BeautifulSoup
import openai

import re
import httpx
from openai import OpenAI, BadRequestError
from datetime import datetime
import json
import time
import dolphindb as ddb
import pandas as pd
import jieba
from datetime import datetime
import time
import os
from pathlib import Path
from openai import OpenAI
import json
import os
import glob
from datetime import date
from markdown import markdown
from weasyprint import HTML
from datetime import datetime
# 文件夹路径设置
input_dir = r"C:\DolphineDB\pythonProject\version_ai\daily_reports"
output_dir = os.path.join(input_dir, "pdf_output")
os.makedirs(output_dir, exist_ok=True)

# 基础 CSS 样式：PDF 美化
style = """
    <style>
        @page {
            size: A4;
            margin: 2cm;
        }
        body {
                font-family: "Arial", sans-serif;
                line-height: 1.6;
                margin: 0;
                padding: 0;
                background-color: #f4f4f4;
            }
            
            .container {
                width: 90%;
                max-width: 1200px;
                margin: 20px auto;
                background-color: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
            }
            
            .header {
                text-align: center;
                background-color: #007B55;
                color: white;
                padding: 10px 0;
            }
            
            .header h1 {
                margin: 0;
                font-size: 36px;
            }
            
            .header .date {
                margin: 5px 0;
                font-size: 18px;
            }
            
            .content h2 {
                color: #333;
                font-size: 24px;
                border-bottom: 2px solid #007B55;
                padding-bottom: 5px;
                margin-top: 20px;
            }
            
            .content h3 {
                color: #555;
                font-size: 20px;
                margin-top: 10px;
            }
            
            .content p {
                font-size: 16px;
                color: #333;
                margin: 10px 0;
                text-indent: 2em;
            }
    </style>
"""

#current_datetime = datetime.now()
# 提取日期部分
#current_date = current_datetime.strftime('%Y%m%d')
# 遍历所有 Markdown 文件
md_files = glob.glob(os.path.join(input_dir, f"*_{date.today()}.md"))

for md_file in md_files:
    # 提取文件名（行业名）
    industry = os.path.splitext(os.path.basename(md_file))[0]

    # 读取 Markdown 内容
    with open(md_file, "r", encoding="utf-8") as f:
        md_content = f.read()

    # 转为 HTML
    body_html = markdown(md_content, output_format='html5')

    # 合成完整 HTML：抬头 + 日期 + 内容
    full_html = f"""
    <html>
    <head>{style}</head>
    <body>
        <div class="header">棱视资讯 · {industry.upper()} 行业简报</div>
        <div class="date">发布日期：{date.today()}</div>
        <div class="content">{body_html}</div>
    </body>
    </html>
    """

    # 生成 PDF 路径
    pdf_path = os.path.join(output_dir, f"{industry}.pdf")

    # 渲染为 PDF
    HTML(string=full_html).write_pdf(pdf_path)
    print(f"已生成 PDF：{pdf_path}")