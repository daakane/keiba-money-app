import streamlit as st
import sqlite3
import pandas as pd

st.title("📊 分析")

# ==========================
# DB読込
# ==========================

conn = sqlite3.connect("keiba.db")

df = pd.read_sql(
    """
    SELECT *
    FROM bets
    ORDER BY id DESC
    """,
    conn
)

conn.close()

if len(df) == 0:

    st.warning("データがありません")
    st.stop()

df["race_class"] = (
    df["race_class"]
    .fillna("未設定")
)
df["surface"] = (
    df["surface"]
    .fillna("未設定")
)

df["race_name"] = (
    df["race_name"]
    .fillna("")
)
# ==========================
# フィルタ
# ==========================

st.subheader("フィルタ")

col1, col2, col3 = st.columns(3)

with col1:

    place_filter = st.multiselect(
        "競馬場",
        options=sorted(df["race_place"].unique()),
        default=sorted(df["race_place"].unique())
    )

with col2:

    bet_filter = st.multiselect(
        "券種",
        options=sorted(df["bet_type"].unique()),
        default=sorted(df["bet_type"].unique())
    )

with col3:

    class_filter = st.multiselect(
        "クラス",
        options=sorted(df["race_class"].dropna().unique()),
        default=sorted(df["race_class"].unique())
    )

# ==========================
# フィルタ適用
# ==========================

filtered_df = df[
    (df["race_place"].isin(place_filter))
    &
    (df["bet_type"].isin(bet_filter))
    &
    (df["race_class"].isin(class_filter))
].copy()

# ==========================
# 集計
# ==========================

if len(filtered_df) == 0:

    st.warning("条件に一致するデータがありません")
    st.stop()

filtered_df["profit"] = (
    filtered_df["return_amount"]
    - filtered_df["amount"]
)

total_bet = filtered_df["amount"].sum()

total_return = filtered_df["return_amount"].sum()

total_profit = total_return - total_bet

recovery_rate = (
    total_return
    / total_bet
    * 100
)

st.divider()

st.subheader("全体成績")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "総投資額",
        f"{total_bet:,}円"
    )

with col2:
    st.metric(
        "総払戻額",
        f"{total_return:,}円"
    )

with col3:
    st.metric(
        "利益",
        f"{total_profit:,}円"
    )

with col4:
    st.metric(
        "回収率",
        f"{recovery_rate:.1f}%"
    )

st.divider()

# ==========================
# 券種別回収率
# ==========================

st.subheader("券種別回収率")

bet_summary = (
    filtered_df
    .groupby("bet_type")
    .agg({
        "amount":"sum",
        "return_amount":"sum"
    })
)

bet_summary["回収率"] = (
    bet_summary["return_amount"]
    /
    bet_summary["amount"]
    * 100
)

st.dataframe(
    bet_summary.round(1)
)

st.divider()

# ==========================
# 競馬場別回収率
# ==========================

st.subheader("競馬場別回収率")

place_summary = (
    filtered_df
    .groupby("race_place")
    .agg({
        "amount":"sum",
        "return_amount":"sum"
    })
)

place_summary["回収率"] = (
    place_summary["return_amount"]
    /
    place_summary["amount"]
    * 100
)

st.dataframe(
    place_summary.round(1)
)

st.divider()

# ==========================
# 登録履歴
# ==========================

st.subheader("登録履歴")

st.dataframe(
    filtered_df,
    use_container_width=True
)