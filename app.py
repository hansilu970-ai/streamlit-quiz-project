import streamlit as st
import json

USER_ID = "student"
USER_PW = "1234"

@st.cache_data
def load_quiz_data():
    with open("data/quiz_data.json", "r", encoding="utf-8") as file:
        return json.load(file)

if "login" not in st.session_state:
    st.session_state.login = False

st.title("마이크로프로세서 개념 퀴즈")

st.markdown("### 제출자 정보")
st.write("학번: 2024742001")
st.write("이름: 유정용")

st.markdown("---")

if not st.session_state.login:
    st.subheader("로그인")

    user_id = st.text_input("아이디")
    user_pw = st.text_input("비밀번호", type="password")

    st.caption("테스트용 아이디: student / 비밀번호: 1234")

    if st.button("로그인"):
        if user_id == USER_ID and user_pw == USER_PW:
            st.session_state.login = True
            st.success("로그인 성공!")
            st.rerun()
        else:
            st.error("로그인 실패: 아이디 또는 비밀번호가 올바르지 않습니다.")

else:
    st.success("로그인에 성공했습니다.")
    st.write("아래 문제들은 마이크로프로세서와 ATmega128의 핵심 개념을 확인하기 위한 퀴즈입니다.")

    quiz_data = load_quiz_data()
    score = 0
    unanswered = 0

    st.markdown("---")
    st.subheader("마이크로프로세서 개념 퀴즈")

    for i, quiz in enumerate(quiz_data):
        st.markdown(f"### 문제 {i + 1}")
        st.write(quiz["question"])

        user_answer = st.radio(
            "정답을 선택하세요.",
            quiz["options"],
            index=None,
            key=f"question_{i}"
        )

        if user_answer is None:
            unanswered += 1
        elif user_answer == quiz["answer"]:
            score += 1

        st.markdown("---")

    if st.button("최종 결과 확인"):
        total = len(quiz_data)

        if unanswered > 0:
            st.warning(f"아직 선택하지 않은 문제가 {unanswered}개 있습니다. 모든 문제를 풀고 결과를 확인하세요.")
        else:
            percent = score / total * 100

            st.subheader("퀴즈 결과")
            st.write(f"총 문제 수: {total}")
            st.write(f"맞힌 문제 수: {score}")
            st.write(f"점수: {percent:.1f}점")

            if score >= 8:
                st.success("마이크로프로세서 핵심 개념을 매우 잘 이해하고 있습니다.")
            elif score >= 4:
                st.info("기본 개념은 이해했지만, 일부 내용은 추가 복습이 필요합니다.")
            else:
                st.warning("마이크로프로세서의 기본 개념부터 다시 복습하는 것이 좋습니다.")

    if st.button("로그아웃"):
        st.session_state.login = False
        st.rerun()