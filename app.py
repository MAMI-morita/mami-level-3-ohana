import streamlit as st

st.title("🌷 お花畑ゲーム 🌸")

st.write("お花をクリックして育ててね！")

if "ohana_count" not in st.session_state:
    st.session_state.ohana_count = 0

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🌱 たね"):
        st.session_state.ohana_count += 1
        st.write("たねをうえたよ！")

with col2:
    if st.button("🌷 お花"):
        st.session_state.ohana_count += 5
        st.write("お花がさいた！")

with col3:
    if st.button("🌻 大きいお花"):
        st.session_state.ohana_count += 10
        st.write("大きなお花！キレイ！")

st.write(f"### 🌸 お花畑のポイント: {st.session_state.ohana_count}")

if st.session_state.ohana_count >= 50:
    st.success("🎉 お花畑がいっぱいになったよ！")
    st.balloons()

if st.button("リセット"):
    st.session_state.ohana_count = 0
    st.write("新しいお花畑をつくろう！")
