import streamlit as st
import random

st.set_page_config(
    page_title="今日のごはん診断アプリ",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ 今日のごはん診断アプリ")
st.write("今の状態を入力して、おすすめのごはんを診断してみよう！")

hungry = st.slider(
    "1. 今のお腹の空き具合は？",
    0, 100, 50
)

budget = st.slider(
    "2. 今日の予算は？",
    500, 2000, 1000
)

mood = st.selectbox(
    "3. 今の気分は？",
    ["さっぱり", "がっつり", "辛いもの", "なんでも"]
)

if st.button("🍴 ごはんを診断する"):

    if mood == "がっつり":
        food = random.choice([
            "🍜 ラーメン",
            "🍖 焼肉",
            "🍔 ハンバーグ"
        ])

    elif mood == "さっぱり":
        food = random.choice([
            "🍣 寿司",
            "🍜 うどん",
            "🥗 サラダ"
        ])

    elif mood == "辛いもの":
        food = random.choice([
            "🌶️ 麻婆豆腐",
            "🍛 カレー",
            "🔥 担々麺"
        ])

    else:
        food = random.choice([
            "🍕 ピザ",
            "🍜 ラーメン",
            "🍣 寿司",
            "🍝 パスタ"
        ])

    st.markdown("## 🎉 診断結果")

    st.success(f"今日のおすすめは {food} です！")

    if hungry >= 80:
        st.info("かなりお腹が空いているので、ボリュームのある食事がおすすめ！")

    elif hungry >= 50:
        st.info("ちょうど良い量のごはんがおすすめ！")

    else:
        st.info("軽めの食事でも満足できそうです！")



