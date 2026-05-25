import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体（防止乱码）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# ========== 1. 读取数据 ==========
print("=" * 50)
print("步骤1：读取CSV数据")
print("=" * 50)

df = pd.read_csv('soil_data.csv')

print(f"数据形状：{df.shape}")
print(f"列名：{df.columns[:5].tolist()} ... {df.columns[-3:].tolist()}")
print(f"\n前5行预览：")
print(df.head())

# ========== 2. 分离特征和标签 ==========
print("\n" + "=" * 50)
print("步骤2：分离特征和标签")
print("=" * 50)

# 第一列是样本ID，中间是光谱，最后一列是有机质含量
sample_ids = df.iloc[:, 0].values          # 样本ID
X = df.iloc[:, 1:-1].values                 # 光谱数据（100个样本 x 1050个波段）
y = df.iloc[:, -1].values                   # 有机质含量

print(f"样本ID：{sample_ids[:5]}")
print(f"光谱数据形状：{X.shape}")
print(f"有机质含量形状：{y.shape}")
print(f"有机质含量范围：{y.min():.2f}% - {y.max():.2f}%")

# ========== 3. 简单可视化 ==========
print("\n" + "=" * 50)
print("步骤3：可视化光谱曲线")
print("=" * 50)

# 生成波长轴（400-2500nm）
wavelengths = np.linspace(400, 2500, X.shape[1])

# 画前3个样本的光谱曲线
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 图1：原始光谱曲线
ax1 = axes[0, 0]
for i in range(3):
    ax1.plot(wavelengths, X[i], label=f'样本{sample_ids[i]}', alpha=0.7)
ax1.set_xlabel('波长 (nm)')
ax1.set_ylabel('反射率')
ax1.set_title('原始光谱曲线（前3个样本）')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 图2：有机质含量分布直方图
ax2 = axes[0, 1]
ax2.hist(y, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
ax2.set_xlabel('有机质含量 (%)')
ax2.set_ylabel('样本数')
ax2.set_title('有机质含量分布')
ax2.axvline(y.mean(), color='red', linestyle='--', label=f'平均值: {y.mean():.2f}%')
ax2.legend()

# 图3：1400nm附近波段 vs 有机质含量（验证相关性）
ax3 = axes[1, 0]
band_1400 = X[:, 525]  # 1400nm附近的波段
ax3.scatter(band_1400, y, alpha=0.6, color='green')
ax3.set_xlabel('1400nm附近反射率')
ax3.set_ylabel('有机质含量 (%)')
ax3.set_title('光谱特征与有机质的相关性')
# 计算相关系数
correlation = np.corrcoef(band_1400, y)[0, 1]
ax3.text(0.05, 0.95, f'相关系数: {correlation:.3f}',
         transform=ax3.transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# 图4：1900nm附近波段 vs 有机质含量
ax4 = axes[1, 1]
band_1900 = X[:, 775]  # 1900nm附近的波段
ax4.scatter(band_1900, y, alpha=0.6, color='orange')
ax4.set_xlabel('1900nm附近反射率')
ax4.set_ylabel('有机质含量 (%)')
ax4.set_title('光谱特征与有机质的相关性')
correlation2 = np.corrcoef(band_1900, y)[0, 1]
ax4.text(0.05, 0.95, f'相关系数: {correlation2:.3f}',
         transform=ax4.transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('soil_visualization.png', dpi=150, bbox_inches='tight')
print("\n✓ 可视化完成！图片保存为：soil_visualization.png")

# ========== 4. 数据质量检查 ==========
print("\n" + "=" * 50)
print("步骤4：数据质量检查")
print("=" * 50)

print(f"缺失值数量：{df.isnull().sum().sum()}")
print(f"光谱数据范围：{X.min():.3f} - {X.max():.3f}")
print(f"有机质含量统计：")
print(f"  平均值：{y.mean():.2f}%")
print(f"  标准差：{y.std():.2f}%")
print(f"  最小值：{y.min():.2f}%")
print(f"  最大值：{y.max():.2f}%")

print("\n" + "=" * 50)
print("步骤1完成！数据读取和可视化成功。")
print("=" * 50)