import streamlit as st
import time
from state import init_state, reset_game
from game_logic import handle_click

st.set_page_config(page_title="카드 게임", layout="centered")

st.title("🎴 카드 뒤집기 기억력 게임")

# 상태 초기화
init_state()

# 10초 미리보기 화면
if not st.session_state.game_started:
    st.info("시작 전 10초 동안 전체 카드가 공개됩니다. 카드의 위치를 기억하세요!")
    
    # 미리보기용 5x5 보드 출력
    cols = st.columns(5)
    for i in range(25):
        with cols[i % 5]:
            st.button(
                st.session_state.cards[i], 
                key=f"preview_{i}", 
                disabled=True, 
                use_container_width=True
            )
            
    # 10초 카운트다운
    timer_placeholder = st.empty()
    for sec in range(10, 0, -1):
        timer_placeholder.success(f"⏳ **{sec}초 후 카드가 뒤집힙니다!**")
        time.sleep(1)
        
    # 시간이 다 되면 게임 시작 상태로 변경 및 타이머 시작
    st.session_state.game_started = True
    st.session_state.start_time = time.time()
    st.rerun()

st.write("---")

# 본 게임 진행 상황 및 1분 타이머 검사
if st.session_state.game_started and not st.session_state.game_over and not st.session_state.game_failed:
    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, 60 - int(elapsed))
    
    st.write(f"⏳ 남은 시간: **{remaining}초** (같은 그림의 카드를 찾아보세요!)")
    
    if remaining == 0:
        st.session_state.game_failed = True

# 시간 초과 실패 메시지
if st.session_state.game_failed:
    st.error("⏰ 1분 시간 초과! 아쉽지만 실패했습니다.")

# 5x5 보드 출력
cols = st.columns(5)
for i in range(25):
    col = cols[i % 5]
    with col:
        # 이미 맞췄거나 뒤집힌 경우 앞면(이모지) 표시
        if st.session_state.flipped[i] or st.session_state.matched[i]:
            st.button(
                st.session_state.cards[i], 
                key=f"card_{i}", 
                disabled=True, 
                use_container_width=True
            )
        else:
            # 뒷면 표시 (게임 종료/실패 시 클릭 비활성화)
            is_disabled = st.session_state.game_failed or st.session_state.game_over
            st.button(
                "❓", 
                key=f"card_{i}", 
                on_click=handle_click, 
                args=(i,), 
                disabled=is_disabled,
                use_container_width=True
            )

st.write("---")

# 게임 성공 메시지 및 명예의 전당
if st.session_state.game_over:
    st.success(f"🎉 축하합니다! {st.session_state.clear_time}초 만에 모든 카드를 맞혔습니다!")
    
    st.write("### 🏆 명예의 전당 (최단 기록 Top 5)")
    for i, rec in enumerate(st.session_state.records[:5]):
        st.write(f"**{i+1}등**: {rec}초")

# 새 게임 시작 버튼
if st.button("새 게임 시작"):
    reset_game()
    st.rerun()
