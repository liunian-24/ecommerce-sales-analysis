import pandas as pd
import matplotlib.pyplot as plt

#解决中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv("sales_data.csv")

# 查看前5行
print("原始数据前5行：")
print(df.head())

# 新增销售额列
df["sales_amount"] = df["quantity"] * df["unit_price"]

print("\n新增销售额后的数据：")
print(df.head())

# 1. 总销售额
total_sales = df["sales_amount"].sum()
print(f"\n总销售额：{total_sales}")

# 2. 各品类销售额
category_sales = df.groupby("category")["sales_amount"].sum().sort_values(ascending=False)
print("\n各品类销售额：")
print(category_sales)

# 3. 各地区销售额
region_sales = df.groupby("region")["sales_amount"].sum().sort_values(ascending=False)
print("\n各地区销售额：")
print(region_sales)

# 4. 月度销售趋势
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("month")["sales_amount"].sum()

# 输出分析结论
print("\n分析结论：")
print(f"总销售额为：{total_sales}")
print(f"销售额最高的品类是：{category_sales.idxmax()}，销售额为：{category_sales.max()}")
print(f"销售额最高的地区是：{region_sales.idxmax()}，销售额为：{region_sales.max()}")
print(f"销售额最高的月份是：{monthly_sales.idxmax()}，销售额为：{monthly_sales.max()}")

print("\n月度销售趋势：")
print(monthly_sales)

# =========================
# 可视化 1：各品类销售额柱状图
# =========================
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()

# =========================
# 可视化 2：月度销售趋势折线图
# =========================
plt.figure(figsize=(8, 5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.ylabel("Sales Amount")
plt.xlabel("Month")
plt.tight_layout()
plt.show()