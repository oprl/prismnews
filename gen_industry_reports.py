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
# 设置你的 OpenAI API Key（可通过环境变量或明文配置）
#openai.api_key = os.getenv("OPENAI_API_KEY") or "your-api-key-here"


# 生成函数

def generate_industry_report(industry, prompt, template,filename,format_selected_date):
    # source='同花顺'
    # data = query_dolphindb_source(format_selected_date)
    #print(source, type, format_selected_date)
    #data = query_dolphindb_source(source, format_selected_date)
    #extract_data1 = extract_data(data)

    #extract_txt_filename = save_to_txt_extract(data)
    client = OpenAI(
        api_key='sk-f8442153448746fcae261ec07fabed20',
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )

    file_object = client.files.create(file=Path(f"{filename}"), purpose="file-extract")
    print(file_object.id)

    file_id = file_object.id  # 请替换为实际的文件ID

    while True:
        # 检索文件详细信息
        file_details = client.files.retrieve(file_id=file_id)
        print("特定文件详情：")
        print(file_details.model_dump_json())

        # 解析 JSON 数据
        data = json.loads(file_details.model_dump_json())

        # 提取 status 值
        status_value = data['status']

        print(f"当前状态: {status_value}")  # 打印当前状态值

        # 判断 status_value 是否为 "processed"
        if status_value == "processed":
            print("文件已处理，退出循环。")
            break  # 退出循环

        # 如果未处理，可以选择等待一段时间后重试
        print("文件尚未处理，等待一段时间后重试...")
        time.sleep(5)  # 等待 5 秒后再次检查

    time.sleep(15)  # 等待 5 秒后再次检查
    #file_object_id=file_object.id
    ai_invest_advice=generate_ai_invest_advice_qwen_file(file_id,industry, prompt, template)
    file_object=client.files.delete(f"{file_id}")
    if ai_invest_advice is None:
        ai_invest_advice = ''

    else:
        ai_invest_advice = ai_invest_advice.replace('"', "'")


    # content_values=data['content']
    # ai_invest_advice_input=extract_data1.to_string(index=False)
    # print(ai_invest_advice_input)
    # ai_invest_advice=generate_jianxun__analysis_qwen(ai_invest_advice_input)
    # ype='同花顺'
    s = ddb.session()
    s.connect("47.237.99.53", 8902, "user1", "Mmzzmm1")

    create_table = f'''
                    create table tb2(
                        datetime DATE,
                        advice  STRING,
                        type     STRING
                        )
                    go
                        '''
    s.run(create_table)

    # 将双引号替换为单引号
    ai_invest_advice = ai_invest_advice.replace('"', "'")

    if ai_invest_advice is not None:
        insert_sql = f'''
                                     insert into tb2 values({format_selected_date},"{ai_invest_advice}","{industry}")
                                              '''
    s.run(insert_sql)
    s.run(
        f'''delete from loadTable('dfs://tushare2', 'invest_advice') where  date(datetime)={format_selected_date} and type="{industry}"''')
    s.run('''append!(loadTable("dfs://tushare2","invest_advice"),tb2)''')
    return ai_invest_advice

def generate_ai_invest_advice_qwen_file(file_id,industry, prompt, template):
    today = date.today().strftime("%Y-%m-%d")
    client = OpenAI(
        api_key='sk-f8442153448746fcae261ec07fabed20',
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )

    try:
        completion = client.chat.completions.create(
            model="qwen-long",
            messages=[
                {'role': 'system', 'content': '你是一名金融分析师，生成简洁、专业、结构化的行业资讯日报。'},
                {'role': 'system', 'content': f'fileid://{file_id}'},
                {'role': 'user', 'content': prompt}
            ],
            stream=True

        )

        # 假设 completion 是从模型获取的响应
        all_contents = []  # 用于存储所有 content

        for chunk in completion:
            data = chunk.model_dump()

            if 'choices' in data and len(data['choices']) > 0:
                content = data['choices'][0]['delta']['content']
                all_contents.append(content)  # 将 content 添加到列表中

        # 合并所有内容
        merged_content = ''.join(all_contents)  # 使用空字符串连接所有内容

        # 打印合并后的内容
        print(merged_content)

        result = merged_content

    except BadRequestError as err:
        print(f"Error code: {err.response.status_code}")
        print(f"Error message: {err.response.text}")
        result = None
    except openai.APIStatusError as e:
        # 捕获到 API 状态错误异常
        if e.status_code == 413:
            print("Error code: 413 - Request Entity Too Large")
            # 可以在这里添加更多的错误处理逻辑
            result = None
        else:
            print(f"Received an APIStatusError with status code: {e.status_code}")
            # 处理其他状态码的错误
            result = None

    except openai.OpenAIError as e:
        # 捕获到其他 OpenAI 相关的错误
        print(f"An OpenAI error occurred: {e}")
        result = None

    except Exception as e:
        # 捕获所有其他类型的异常
        print(f"An unexpected error occurred: {e}")
        result = None
    except TypeError as err:
        if "NoneType" in str(err):
            print("发生 TypeError: 可能是空值导致的问题，请检查字符串操作。")
            result = None
        else:
            print(f"捕获 TypeError: {err}")
            result = None
    #markdown_output = template.replace("{{date}}", today).replace("重点新闻1：",
    #                                                              result.splitlines()[0] if result else "暂无内容")

    return result
    #return ai_invest_advice




# 主逻辑
# 加载行业配置
with open("行业资讯系统配置.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

# 设置输出目录
output_dir = "daily_reports"
os.makedirs(output_dir, exist_ok=True)
data = pd.DataFrame()
current_datetime = datetime.now()
# 提取日期部分
current_date = current_datetime.strftime('%Y.%m.%d')
#format_selected_date = current_date.strftime('%Y.%m.%d')
format_selected_date =current_date
current_date_file = datetime.now().strftime("%Y%m%d")
filename=f'C:\\DolphineDB\\pythonProject\\upload_to_alisg\\backup\data\\news_table_{current_date_file}.txt'
for industry, data in config.items():
    prompt = data["prompt"]
    template = data["markdown_template"]
    ai_invest_advice=generate_industry_report(industry, prompt, template,filename,format_selected_date)
    with open(f"{output_dir}/{industry}_{date.today()}.md", "w", encoding="utf-8") as f:
        f.write(ai_invest_advice)

print("所有行业日报已生成完成！")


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