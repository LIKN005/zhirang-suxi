import numpy as np
import pandas as pd

# 设置随机种子，保证每次生成数据一致
np.random.seed(42)

# 参数设置
n_samples = 100      # 100个土壤样本
n_wavelengths = 1050  # 400-2500nm，每2nm一个波段，共1050个波段

print("正在生成模拟土壤光谱数据...")

# 生成基础光谱（随机噪声模拟真实光谱的波动）
X = np.random.rand(n_samples, n_wavelengths) * 0.3 + 0.1

# 添加有机质的特征吸收峰（在1400nm和1900nm附近）
# 这些波段对应有机质中C-H、O-H键的吸收
for i in range(n_samples):
    # 1400nm附近（对应第500-550个波段）
    X[i, 500:550] += np.random.rand() * 0.2
    # 1900nm附近（对应第750-800个波段）
    X[i, 750:800] += np.random.rand() * 0.15

# 生成有机质含量标签（与光谱特征相关）
# 基础值1.5% + 光谱特征贡献 + 随机噪声
y = 1.5 + X[:, 500:550].mean(axis=1) * 5 + np.random.normal(0, 0.3, n_samples)
y = np.clip(y, 0.5, 5.0)  # 限制在0.5%-5.0%的合理范围

# 创建波长标签（400nm, 402nm, ..., 2500nm）
wavelengths = np.linspace(400, 2500, n_wavelengths)
column_names = [f'{w:.0f}nm' for w in wavelengths]

# 组装DataFrame
df = pd.DataFrame(X, columns=column_names)
df.insert(0, '样本ID', [f'S{i:03d}' for i in range(n_samples)])  # S001, S002...
df['有机质含量'] = y

# 保存为CSV
df.to_csv('soil_data.csv', index=False)

print(f"  数据生成成功！")
print(f"  样本数：{n_samples}")
print(f"  波段数：{n_wavelengths}（400-2500nm）")
print(f"  有机质含量范围：{y.min():.2f}% - {y.max():.2f}%")
print(f"  文件已保存：soil_data.csv")