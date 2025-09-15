
# -*- coding: utf-8 -*-
import dolphindb as ddb
import pandas as pd
import jieba
from datetime import datetime

from common_function import generate_ai_article
from common_function import process_invest_advivce




data = pd.DataFrame()
# data1 = pd.DataFrame()
current_date = datetime.now().strftime('%Y-%m-%d')  # 获取当前日期并格式化
# if request.method == 'POST':
# 用户提交了表单
# selected_date = request.form.get('datepicker')
#    if not selected_date:
selected_date = current_date
# keyword = request.form.get('keyword')
selected_date = datetime.strptime(selected_date, '%Y-%m-%d')
format_selected_date = selected_date.strftime('%Y.%m.%d')


process_invest_advivce('重要简讯','重要简讯',format_selected_date)
process_invest_advivce('同花顺','同花顺',format_selected_date)
#process_invest_advivce('英为财情','英为财情',format_selected_date)
process_invest_advivce('财联社','财联社',format_selected_date)
process_invest_advivce('大智慧','大智慧',format_selected_date)

process_invest_advivce('中国政府','中国政府',format_selected_date)
process_invest_advivce('发改委','发改委',format_selected_date)
process_invest_advivce('人民银行','人民银行',format_selected_date)
process_invest_advivce('证监会','证监会',format_selected_date)

