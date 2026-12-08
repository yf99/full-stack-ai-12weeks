# week1/expence_calc.py - 单笔消费预算评估器

print("=== 每日消费预算评估器 ===")

budget = float(input("请输入今日剩余预算（元）："))
item = input("请输入消费项目名称：")
cost = float(input("请输入消费金额（元）："))
discount = float(input("请输入折扣率（范围为0-1.0）："))

remaining = budget - cost * discount
ratio = (cost * discount / budget) * 100

print(f"\n项目：{item} | 花费：{cost * discount:.2f} 元 | 占预算：{ratio:.1f}%")

if remaining < 0:
    print(f"警告：已超支{abs(remaining):.2f} 元！")
elif ratio >= 50:
    print(f"提醒：单笔花掉了一半以上预算，剩余{remaining:.2f} 元。")
else:
    print(f"状态良好，今日还剩{remaining:.2f}元可用。")