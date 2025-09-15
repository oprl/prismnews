# -*- coding: utf-8 -*-
import dolphindb as ddb
import pandas as pd
import jieba
from datetime import datetime
import time
import os
from pathlib import Path
from openai import OpenAI
import json
from common_function import generate_ai_article

from common_function import process_jianxun_analysis
from common_function import process_invest_advice


data = pd.DataFrame()
# data1 = pd.DataFrame()
#current_date = datetime.now().strftime('%Y-%m-%d')  # 获取当前日期并格式化
# if request.method == 'POST':
# 用户提交了表单
# selected_date = request.form.get('datepicker')
#    if not selected_date:
#selected_date = current_date
# keyword = request.form.get('keyword')
#selected_date = datetime.strptime(selected_date, '%Y-%m-%d')

current_datetime = datetime.now()
# 提取日期部分
#current_date = current_datetime.strftime('%Y.%m.%d %H:%M:%S')
current_date = current_datetime.strftime('%Y.%m.%d')
#format_selected_date = selected_date.strftime('%Y.%m.%d')
format_selected_date =current_date

process_invest_advice('BBC','BBC',format_selected_date)