import pandas as pd
import joblib
from scipy.signal import savgol_filter

# 1. 加载模型
model = joblib.load('soil_model.pkl')

# 2. 读取数据
df = pd.read_csv('soil_data.csv')

# 3. 提取特征和目标（最后一列是有机质含量）
X_raw = df.iloc[:, 1:-1].values   # 去掉第一列(样本ID)和最后一列(目标)，剩下的是光谱
y_true = df.iloc[:, -1].values    # 最后一列是有机质含量

print(f"特征形状: {X_raw.shape}")   # 应该是 (100, 1050)

# 4. 对特征做相同的预处理（平滑+一阶导）
X_smooth = savgol_filter(X_raw, window_length=11, polyorder=3, axis=1)
X_deriv = savgol_filter(X_smooth, window_length=11, polyorder=3, deriv=1, axis=1)

# 5. 取最后5个样本作为“新数据”
new_X = X_deriv[-5:]
true_y = y_true[-5:]

# 6. 预测
preds = model.predict(new_X)

print("\n有机质含量 真实值 vs 预测值：")
for i, (true, pred) in enumerate(zip(true_y, preds)):
    print(f"样本{i+1}: 真实={true:.3f}, 预测={pred:.3f}")