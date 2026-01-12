import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('a09f9fe816c21675bef59d89c6f0edab.csv')

df['TIME'] = pd.to_datetime(df['TIME'])

cols_to_fix = ['SS-RSRP', 'SS-RSRQ', 'SS-SINR', 'NR-PCI']
for col in cols_to_fix:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df_clean = df.dropna(subset=['SS-RSRP'])

print("--- 5G 信号质量统计摘要 ---")
print(df_clean[['SS-RSRP', 'SS-SINR']].describe())

# 可视化分析
plt.figure(figsize=(14, 8))

# 子图 1: SS-RSRP 随时间的变化 (信号强度)
# RSRP 越接近 0 信号越强，通常 -80 以上为极好，-110 以下为较差
plt.subplot(2, 1, 1)
plt.plot(df_clean['TIME'], df_clean['SS-RSRP'], color='tab:blue', label='SS-RSRP (dBm)')
plt.axhline(y=-80, color='g', linestyle='--', label='Excellent Threshold')
plt.axhline(y=-105, color='r', linestyle='--', label='Poor Threshold')
plt.title('5G Signal Strength (SS-RSRP) over Time')
plt.ylabel('RSRP (dBm)')
plt.legend()

# 子图 2: SS-SINR 随时间的变化 (信号质量/干扰)
# SINR 越高表示干扰越小
plt.subplot(2, 1, 2)
plt.plot(df_clean['TIME'], df_clean['SS-SINR'], color='tab:orange', label='SS-SINR (dB)')
plt.title('5G Signal Quality (SS-SINR) over Time')
plt.ylabel('SINR (dB)')
plt.xlabel('Time')
plt.legend()

plt.tight_layout()
plt.show()

# 5. PCI 分布分析（看是否发生了频繁的小区切换）
plt.figure(figsize=(8, 5))
sns.countplot(data=df_clean, x='NR-PCI')
plt.title('Distribution of Physical Cell ID (PCI)')
plt.xlabel('PCI')
plt.ylabel('Measurement Count')
plt.show()