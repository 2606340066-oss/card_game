import streamlit as st
import random

def init_state():
    """게임 초기 상태를 설정합니다."""
    # 랭킹 기록은 초기화하지 않고 유지
    if 'records' not in st.session_state:
        st.session_state.records = []

    if 'cards' not in st.session_state:
        # 12쌍의 이모지 카드 생성 후 섞기 (총 24장) + 조커 1장 = 25장
        emojis = ['🍎', '🍌', '🍇', '🍉', '🍓', '🍒', '🥭', '🍍', '🥝', '🍅', '🥥', '🥑'] * 2
        emojis.append('🃏') # 짝짓기 없이 바로 맞춰지는 조커 카드
        random.shuffle(emojis)
        
        st.session_state.cards = emojis
        st.session_state.flipped = [False] * 25  # 5x5 = 25개
        st.session_state.matched = [False] * 25
        st.session_state.selected = []
        st.session_state.game_over = False
        st.session_state.game_started = False
        st.session_state.start_time = None
        st.session_state.game_failed = False
        st.session_state.clear_time = None       # 클리어 기록

def reset_game():
    """상태를 비우고 다시 초기화하되, 기록은 유지합니다."""
    records = st.session_state.get('records', [])
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.records = records
    init_state()
