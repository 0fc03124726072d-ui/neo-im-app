import streamlit as st
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

# ページの設定
st.set_page_config(page_title="ネオアイム信頼区間", layout="centered")
st.title("🎰 ネオアイムジャグラーEX 信頼区間アプリ")
st.write("ゲーム数とREG回数を入力すると、グラフ上に現在のデータが「光る点」として表示されます。")

# データの入力
st.sidebar.header("📊 データの入力")
input_games = st.sidebar.slider("総ゲーム数 (G)", min_value=1000, max_value=25000, value=7000, step=100)
input_reg = st.sidebar.number_input("REG回数", min_value=0, max_value=150, value=25, step=1)

# ネオアイムジャグラーEXのREG確率 (設定1〜6)
reg_probabilities = [1/439.8, 1/399.6, 1/331.0, 1/315.1, 1/255.0, 1/255.0]
setting_labels = ['設定1', '設定2', '設定3', '設定4', '設定5', '設定6']
colors = ['#3498db', '#f1c40f', '#2ecc71', '#e67e22', '#9b59b6', '#e74c3c']

# グラフ描画
fig, ax = plt.subplots(figsize=(10, 6))

# X軸（REG回数）の範囲を自動調整
min_x = max(0, int(input_games * (1/460) - 10))
max_x = int(input_games * (1/210) + 10)
x = np.arange(min_x, max_x)

# 各設定の確率密度関数をプロット
for p, label, color in zip(reg_probabilities, setting_labels, colors):
    mu = input_games * p
    sigma = np.sqrt(input_games * p * (1 - p))
    y = stats.norm.pdf(x, mu, sigma)
    
    ax.plot(x, y, label=label, color=color, linewidth=2.5)
    ax.fill_between(x, y, alpha=0.1, color=color)

# 入力データをプロット（GOGO!ランプ風のネオンの光）
y_max = ax.get_ylim()[1]
plot_y = y_max * 0.5 

ax.scatter(input_reg, plot_y, color='#00ffff', s=450, alpha=0.2, zorder=4)
ax.scatter(input_reg, plot_y, color='#ff00ff', s=250, alpha=0.4, zorder=5)
ax.scatter(input_reg, plot_y, color='#ffffff', s=80, zorder=6, edgecolors='#ff00ff', linewidths=2)

# グラフ装飾
ax.set_title(f"現在のステータス: {input_games:,} G / REG {input_reg} 回", fontsize=14, fontweight='bold')
ax.set_xlabel("REG 回数", fontsize=12)
ax.set_ylabel("確率密度", fontsize=12)
ax.grid(True, linestyle='--', alpha=0.5)
ax.legend(loc='upper left', fontsize=11)

st.pyplot(fig)

# 簡易的な判定表示
z_scores = []
for p in reg_probabilities:
    mu = input_games * p
    sigma = np.sqrt(input_games * p * (1 - p))
    z_scores.append(abs(input_reg - mu) / sigma)

min_idx = np.argmin(z_scores)
if min_idx == 4 or min_idx == 5:
    likely_setting = "設定5 or 6"
else:
    likely_setting = setting_labels[min_idx]

st.success(f"💡 現在のデータは **【{likely_setting}】** の分布の山に最も近いです。")
