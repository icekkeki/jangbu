import streamlit as st

st.title("🍎 우리 사장님 전용 장부")

name = st.text_input("무엇을 파셨나요? (예: 사과)")
price = st.number_input("단가는 얼마인가요?", value=0)
qty = st.number_input("몇 박스인가요?", value=0)

if st.button("장부에 기록하기"):
    st.success(f"{name} {qty}박스, {price*qty}원이 기록되었습니다!")
