import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats

st.set_page_config(page_title="因果推論シミュレーター", layout="wide")
st.title("📊 第7章：売り上げを伸ばす方法（RCTシミュレーター）")

# サイドバーでパラメータ設定
st.sidebar.header("実験パラメーターの設定")
price_old = st.sidebar.slider("旧サイトの平均購入額 (Y[0])", 4000, 6000, 5000)
price_new = st.sidebar.slider("新サイトの平均購入額 (Y[1])", 4000, 6000, 5100)
sample_size = st.sidebar.number_input("各グループの人数 (n)", value=1000)

# 1. 平均処置効果の計算
st.header("1. 平均処置効果 (ATE) の推定")
ate = price_new - price_old
st.write(f"新デザインへの変更による1人あたりの増分: **{ate} 円**")

# 2. ビジネスインパクトの試算 (画像177頁)
st.header("2. 年間売上インパクトの試算")
weekly_impact = ate * (sample_size * 2)
yearly_impact = weekly_impact * 4 * 12
st.success(f"年間期待増分売上: **{yearly_impact / 10000:.1f} 万円**")

# 3. 統計的検定 (画像181頁)
st.header("3. 統計的有意性の確認")
# 仮想データの生成（標準偏差500と仮定）
data0 = np.random.normal(price_old, 500, sample_size)
data1 = np.random.normal(price_new, 500, sample_size)
t_stat, p_value = stats.ttest_ind(data1, data0)

st.write(f"有意確率 (p値): **{p_value:.4f}**")
if p_value < 0.05:
    st.balloons()
    st.write("✅ **結果：統計的に有意な差があります！** (偶然ではありません)")
else:
    st.warning("⚠️ **結果：有意な差は認められません。** (偶然の可能性があります)")