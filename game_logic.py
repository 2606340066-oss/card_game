import streamlit as st
import time

def handle_click(index):
    """카드를 클릭했을 때의 논리를 처리합니다."""
    # 만약 시간 초과로 실패했거나 이미 게임이 끝났다면 클릭 무시
    if st.session_state.get('game_failed', False) or st.session_state.get('game_over', False):
        return
        
    # 클릭한 순간 시간이 지나버렸는지 검사
    if st.session_state.get('start_time'):
        if time.time() - st.session_state.start_time > 60:
            st.session_state.game_failed = True
            return

    # 이미 뒤집혀있거나 맞춘 카드는 무시
    if st.session_state.flipped[index] or st.session_state.matched[index]:
        return

    # 조커(🃏)를 찾은 경우 바로 맞춘 것으로 처리
    if st.session_state.cards[index] == '🃏':
        st.session_state.flipped[index] = True
        st.session_state.matched[index] = True
    else:
        # 이전에 두 장의 카드가 선택되어 다르게 판정난 상태라면 먼저 닫습니다.
        if len(st.session_state.selected) == 2:
            idx1, idx2 = st.session_state.selected
            st.session_state.flipped[idx1] = False
            st.session_state.flipped[idx2] = False
            st.session_state.selected.clear()
    
        # 현재 클릭한 카드를 뒤집고 선택 목록에 추가합니다.
        st.session_state.flipped[index] = True
        st.session_state.selected.append(index)
    
        # 방금 클릭으로 인해 두 장이 선택되었다면, 일치하는지 확인합니다.
        if len(st.session_state.selected) == 2:
            idx1, idx2 = st.session_state.selected
            # 카드가 같다면
            if st.session_state.cards[idx1] == st.session_state.cards[idx2]:
                st.session_state.matched[idx1] = True
                st.session_state.matched[idx2] = True
                st.session_state.selected.clear()
            
    # 모든 카드를 맞췄는지 확인하고 게임 종료 상태를 업데이트합니다.
    if all(st.session_state.matched):
        if not st.session_state.game_over:
            st.session_state.game_over = True
            # 기록 저장 로직
            elapsed = time.time() - st.session_state.start_time
            st.session_state.clear_time = round(elapsed, 2)
            st.session_state.records.append(st.session_state.clear_time)
            st.session_state.records.sort() # 최단 시간 순으로 정렬
