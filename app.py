import pandas as pd
import streamlit as st

# ---------------------------------------------------------
# 1. 시작 : 사용자가 앱에 접속함 (페이지 기본 설정 및 화면 구성)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Palette-Path | 미술 진로 맞춤형 가이드",
    page_icon="🎨",
    layout="centered",
)

st.title("🎨 미술 분야 진로 맞춤형 역량 분석")
st.write("희망하는 진로와 현재 미술 경험 수준을 입력하면 맞춤형 분석 결과를 보여드립니다.")
st.divider()

# ---------------------------------------------------------
# 2. 리스트 선언 : 미술 분야별 필요 역량 및 준비 방법 데이터 리스트 정의
# ---------------------------------------------------------
career_options = ["웹툰작가", "일러스트레이터", "시각디자이너", "순수미술가"]

webtoon_skills = ["드로잉", "색채활용", "디지털 작업", "스토리 구성"]
illust_skills = ["드로잉", "색채활용", "디지털 작업", "스토리 구성"]
design_skills = ["드로잉", "색채활용", "디지털 작업", "스토리 구성"]
fineart_skills = ["드로잉", "색채활용", "디지털 작업", "스토리 구성"]

webtoon_importance = ["상", "중", "상", "상"]
illust_importance = ["상", "상", "상", "하"]
design_importance = ["중", "상", "상", "중"]
fineart_importance = ["상", "상", "하", "중"]

prep_methods = ["인체연습", "색채공부", "드로잉 프로그램 연습", "콘티제작"]


# ---------------------------------------------------------
# 4 ~ 6단계 처리 함수 : check_career(field, level)
# ---------------------------------------------------------
def check_career(field, level):
    # [5. 조건 판단 - 관심 분야에 따른 데이터 및 핵심 문구 분기]
    if field == "웹툰작가":
        skills = webtoon_skills
        importance = webtoon_importance
        highlight_msg = "웹툰작가를 희망한다면 **인체 드로잉**과 **스토리 구성** 능력이 중요합니다."
    elif field == "일러스트레이터":
        skills = illust_skills
        importance = illust_importance
        highlight_msg = "일러스트레이터를 희망한다면 **색채 활용**과 **디지털 작업** 능력이 중요합니다."
    elif field == "시각디자이너":
        skills = design_skills
        importance = design_importance
        highlight_msg = "시각디자이너를 희망한다면 **디지털 작업**과 **색채 활용** 능력이 중요합니다."
    else:
        skills = fineart_skills
        importance = fineart_importance
        highlight_msg = "순수미술가를 희망한다면 **드로잉**과 **색채 활용** 능력이 중요합니다."

    # [6. 반복 출력 준비 - for문을 이용하여 선택한 분야의 필요 역량 리스트를 표 형태로 구성]
    table_rows = []
    for i in range(len(skills)):
        table_rows.append({
            "역량": skills[i],
            "중요도": importance[i],
            "준비방법": prep_methods[i],
        })

    skills_df = pd.DataFrame(table_rows)

    # 진로 준비도 점수 계산 (1 ~ 100점)
    readiness_score = max(1, min(100, level))

    return highlight_msg, skills_df, readiness_score


# ---------------------------------------------------------
# 3. 입력 받기 : selectbox로 관심분야 선택, slider로 미술 경험 수준 입력 받음
# ---------------------------------------------------------
selected_career = st.selectbox(
    "관심 있는 진로 분야를 선택하세요:",
    options=career_options,
)

experience_level = st.slider(
    "현재 본인의 미술 경험 수준을 선택하세요 (1 ~ 100):",
    min_value=1,
    max_value=100,
    value=50,
)

# ---------------------------------------------------------
# 4. 버튼 클릭 시 : check_career() 함수 실행 및 결과 출력
# ---------------------------------------------------------
if st.button("🔍 분석하기", type="primary", use_container_width=True):
    st.divider()

    # 함수 실행
    highlight_msg, skills_df, readiness_score = check_career(selected_career, experience_level)

    # 핵심 안내 문구 출력
    st.info(f"💡 {highlight_msg}")

    # [6. 반복 출력 - 표 형태로 화면에 출력]
    st.subheader("📋 필요한 역량 및 준비사항")
    st.dataframe(skills_df, hide_index=True, use_container_width=True)

    st.write("")

    # 진로 준비도 점수 강조수치(metric) 출력
    st.subheader("📊 나의 진로 준비도 점수")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric(label=f"{selected_career} 준비도", value=f"{readiness_score}점")
    with col2:
        st.write("**목표 달성률 (100점 만점 기준)**")
        st.progress(readiness_score / 100)

    # [5. 조건 판단 - 점수 구간별 안내 메시지 출력]
    if readiness_score >= 70:
        st.success("🎉 준비도가 높은 편입니다! 이제 나만의 포트폴리오를 완성하고 공모전이나 연재에 도전해 보세요.")
    elif readiness_score >= 40:
        st.warning("💪 기본기를 더 연습하세요! 부족한 역량을 보완하고 작은 작업물부터 꾸준히 완성해 나가는 것이 좋습니다.")
    else:
        st.error("✏️ 기초 드로잉부터 시작하세요! 선 긋기, 도형 연습, 크로키 등 탄탄한 기초를 다지는 단계입니다.")
