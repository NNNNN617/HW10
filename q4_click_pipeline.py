# q4_click_pipeline.py

def select_clicks(raw_clicks, min_clicks=10):
    # 1. 去掉每筆文字的頭尾空白
    stripped = map(lambda x: x.strip(), raw_clicks)
    # 2. 刪掉空字串（"0" 為非空字串，會被保留）
    non_empty = filter(None, stripped)
    # 3. 轉整數並保存為 list
    numbers = list(map(int, non_empty))
    # 4. 篩選大於或等於 min_clicks 的項目
    qualified = list(filter(lambda x: x >= min_clicks, numbers))
    return (numbers, qualified)


# 共同設定：讀取學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# 建立個人測試資料
raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ",
              "   ", str(15 + c), str(5 + b)]
min_clicks = 5 + b

numbers, qualified = select_clicks(raw_clicks, min_clicks=min_clicks)

print(f"學號：{student_id}")
print(f"點擊門檻：{min_clicks}")
print(f"清理結果：{numbers}")
print(f"合格結果：{qualified}")
print(f"合格筆數：{len(qualified)}")
print(f"合格合計：{sum(qualified)}")

# 由大到小排序並印出排名
ranked = sorted(qualified, reverse=True)
for rank, count in enumerate(ranked, start=1):
    print(f"第{rank}名：{count}次")

# 門檻 100 測試
_, qualified_100 = select_clicks(raw_clicks, min_clicks=100)
print(f"門檻100合格結果：{qualified_100}")
print(f"門檻100合格筆數：{len(qualified_100)}")
print(f"門檻100合格合計：{sum(qualified_100)}")
if not qualified_100:
    print("無符合門檻的素材")
    