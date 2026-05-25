import pandas as pd
import numpy as np
from scipy.signal import savgol_filter
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split, cross_val_score
import joblib

# 1. 读取数据
print("读取数据...")
df = pd.read_csv('soil_data.csv')
X = df.iloc[:, 1:-1].values  # 光谱数据
y = df.iloc[:, -1].values     # 有机质含量

print(f"数据形状：{X.shape}")

# 2. 光谱预处理（Savitzky-Golay）
print("光谱预处理...")
X_smooth = savgol_filter(X, window_length=11, polyorder=3, axis=1)
X_deriv = savgol_filter(X_smooth, window_length=11, polyorder=3, deriv=1, axis=1)

# 3. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X_deriv, y, test_size=0.2, random_state=42)

# 4. 训练XGBoost模型
print("训练模型...")
model = XGBRegressor(
    n_estimators=100,
    max_depth=6,
    learning_rate=0.1,
    random_state=42
)
model.fit(X_train, y_train)

# 5. 评估
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)
cv_scores = cross_val_score(model, X_train, y_train, cv=5)

print(f"\n训练集R²: {train_score:.3f}")
print(f"测试集R²: {test_score:.3f}")
print(f"交叉验证R²: {cv_scores.mean():.3f} ± {cv_scores.std():.3f}")

# 6. 保存模型
joblib.dump(model, 'soil_model.pkl')
print("\n模型已保存：soil_model.pkl")