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
from common_function import process_invest_advice_file


data = pd.DataFrame()
current_datetime = datetime.now()
# 提取日期部分
current_date = current_datetime.strftime('%Y.%m.%d')
#format_selected_date = current_date.strftime('%Y.%m.%d')
format_selected_date =current_date

#current_datetime = datetime.now()
# 提取日期部分
#current_date = current_datetime.strftime('%Y.%m.%d %H:%M:%S')
#format_selected_date = selected_date.strftime('%Y.%m.%d')
#format_selected_date =current_date


process_invest_advice_file('美联社','美联社',format_selected_date)