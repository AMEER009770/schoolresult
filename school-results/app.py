#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, pandas as pd, glob, os, urllib.parse

# مسار ملفات البيانات
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
files = glob.glob(os.path.join(DATA_DIR, "*.xlsm"))
all_data = pd.DataFrame()

for f in files:
    try:
        df = pd.read_excel(f)
        all_data = pd.concat([all_data, df], ignore_index=True)
    except Exception as e:
        pass

# قراءة الـ Query String من بيئة WASI
query = os.environ.get('QUERY_STRING', '')
params = urllib.parse.parse_qs(query)
name = params.get('name', [''])[0]

# طباعة الهيدر
print("Content-Type: text/html; charset=utf-8\n")

# HTML
print("<html lang='ar' dir='rtl'><head><meta charset='UTF-8'>")
print("<title>نتيجة مدرسه الانبا شنوده</title>")
print("<style>body{font-family:Tahoma;text-align:center;background:#f7f7f7;}</style>")
print("</head><body>")
print("<h2>نتيجة مدرسه الانبا شنوده</h2>")
print("<form>")
print("<input type='text' name='name' placeholder='اكتب اسم الطالب' value='" + name + "'>")
print("<input type='submit' value='بحث'></form><hr>")

if name:
    if 'الاسم' not in all_data.columns:
        print("<p>لم يتم العثور على عمود الاسم في الملفات.</p>")
    else:
        results = all_data[all_data['الاسم'].str.contains(name, case=False, na=False)]
        if results.empty:
            print("<p>لا توجد نتائج لهذا الاسم.</p>")
        else:
            print(results.to_html(index=False, justify='center'))

print("</body></html>")
