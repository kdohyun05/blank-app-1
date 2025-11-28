import streamlit as st
import pandas as pd
import altair as alt

st.title("⚾ 야구 통계 계산기 — A vs B")
st.write("각 학생(A, B)의 타석/안타/볼넷을 입력하면 타율, 출루율, 장타율, OPS를 계산하고 비교합니다.")

st.header("입력: A 학생 / B 학생")
col_a, col_b = st.columns(2)
st.info("계산 안내: AB(타수) = PA(타석) - BB(볼넷) - HBP(몸에 맞는 공) - SF(희생타).\n출루율(OBP) = (안타(H) + BB + HBP) / PA. HBP와 SF는 입력에 반영됩니다.")

with col_a:
    st.subheader("A 학생")
    pa_a = st.number_input("A: 타석 (PA)", min_value=0, value=0, step=1, key="pa_a")
    s_a = st.number_input("A: 1루타 (Singles)", min_value=0, value=0, step=1, key="s_a")
    d_a = st.number_input("A: 2루타 (Doubles)", min_value=0, value=0, step=1, key="d_a")
    t_a = st.number_input("A: 3루타 (Triples)", min_value=0, value=0, step=1, key="t_a")
    hr_a = st.number_input("A: 홈런 (Home Runs)", min_value=0, value=0, step=1, key="hr_a")
    bb_a = st.number_input("A: 볼넷 (Walks)", min_value=0, value=0, step=1, key="bb_a")
    hbp_a = st.number_input("A: 몸에 맞는 공 (HBP)", min_value=0, value=0, step=1, key="hbp_a")
    sf_a = st.number_input("A: 희생타 (Sacrifice Flies)", min_value=0, value=0, step=1, key="sf_a")

with col_b:
    st.subheader("B 학생")
    pa_b = st.number_input("B: 타석 (PA)", min_value=0, value=0, step=1, key="pa_b")
    s_b = st.number_input("B: 1루타 (Singles)", min_value=0, value=0, step=1, key="s_b")
    d_b = st.number_input("B: 2루타 (Doubles)", min_value=0, value=0, step=1, key="d_b")
    t_b = st.number_input("B: 3루타 (Triples)", min_value=0, value=0, step=1, key="t_b")
    hr_b = st.number_input("B: 홈런 (Home Runs)", min_value=0, value=0, step=1, key="hr_b")
    bb_b = st.number_input("B: 볼넷 (Walks)", min_value=0, value=0, step=1, key="bb_b")
    hbp_b = st.number_input("B: 몸에 맞는 공 (HBP)", min_value=0, value=0, step=1, key="hbp_b")
    sf_b = st.number_input("B: 희생타 (Sacrifice Flies)", min_value=0, value=0, step=1, key="sf_b")

st.markdown("---")

def compute_stats(pa, singles, doubles, triples, hrs, walks, hbp=0, sf=0):
    pa = int(pa)
    singles = int(singles)
    doubles = int(doubles)
    triples = int(triples)
    hrs = int(hrs)
    walks = int(walks)
    hbp = int(hbp)
    sf = int(sf)

    hits = singles + doubles + triples + hrs
    # 타수(AB) = 타석(PA) - 볼넷(BB) - 몸에 맞는공(HBP) - 희생타(SF)
    ab = pa - walks - hbp - sf
    if ab < 0:
        # 음수 방지: 입력이 잘못된 경우 AB를 0으로 설정
        ab = 0
    total_bases = singles * 1 + doubles * 2 + triples * 3 + hrs * 4

    def safe_div(n, d):
        return n / d if d and d > 0 else None

    ba = safe_div(hits, ab)
    ba_frac = f"{hits}/{ab}" if ab and ab > 0 else "N/A"
    ba_pct = ba * 100 if ba is not None else None

    # 출루율 OBP = (H + BB + HBP) / PA
    obp = safe_div(hits + walks + hbp, pa)
    slg = safe_div(total_bases, ab)
    ops = (obp + slg) if (obp is not None and slg is not None) else None

    return {
        "hits": hits,
        "AB": ab,
        "BA": ba,
        "BA_frac": ba_frac,
        "BA_pct": ba_pct,
        "OBP": obp,
        "SLG": slg,
        "OPS": ops,
    }

stats_a = compute_stats(pa_a, s_a, d_a, t_a, hr_a, bb_a, hbp_a, sf_a)
stats_b = compute_stats(pa_b, s_b, d_b, t_b, hr_b, bb_b, hbp_b, sf_b)

st.header("결과: A 학생 / B 학생")
res_col_a, res_col_b = st.columns(2)
with res_col_a:
    st.subheader("A 학생")
    st.write("안타(H):", stats_a["hits"])
    st.write("타수(AB):", stats_a["AB"])
    st.write("타율(분수):", stats_a["BA_frac"])
    if stats_a["BA"] is not None:
        st.write(f"타율(소수): {stats_a['BA']:.3f} ({stats_a['BA_pct']:.3f}%)")
    else:
        st.write("타율: 계산 불가 (타수 0)")
    if stats_a["OBP"] is not None:
        st.write(f"출루율(OBP): {stats_a['OBP']:.3f} ({stats_a['OBP']*100:.3f}%)")
    else:
        st.write("출루율: 계산 불가 (타석 0)")
    if stats_a["SLG"] is not None:
        st.write(f"장타율(SLG): {stats_a['SLG']:.3f}")
    else:
        st.write("장타율: 계산 불가 (타수 0)")
    if stats_a["OPS"] is not None:
        st.write(f"OPS: {stats_a['OPS']:.3f}")
    else:
        st.write("OPS: 계산 불가 (출루율 또는 장타율 누락)")

with res_col_b:
    st.subheader("B 학생")
    st.write("안타(H):", stats_b["hits"])
    st.write("타수(AB):", stats_b["AB"])
    st.write("타율(분수):", stats_b["BA_frac"])
    if stats_b["BA"] is not None:
        st.write(f"타율(소수): {stats_b['BA']:.3f} ({stats_b['BA_pct']:.3f}%)")
    else:
        st.write("타율: 계산 불가 (타수 0)")
    if stats_b["OBP"] is not None:
        st.write(f"출루율(OBP): {stats_b['OBP']:.3f} ({stats_b['OBP']*100:.3f}%)")
    else:
        st.write("출루율: 계산 불가 (타석 0)")
    if stats_b["SLG"] is not None:
        st.write(f"장타율(SLG): {stats_b['SLG']:.3f}")
    else:
        st.write("장타율: 계산 불가 (타수 0)")
    if stats_b["OPS"] is not None:
        st.write(f"OPS: {stats_b['OPS']:.3f}")
    else:
        st.write("OPS: 계산 불가 (출루율 또는 장타율 누락)")

st.markdown("---")

st.header("A vs B 비교 그래프")
# 그래프 옵션: 차트 타입 선택
chart_type = st.selectbox("그래프 유형 선택", ["세로 막대 (Vertical Bars)", "가로 막대 (Horizontal Bars)", "라인 차트 (Line Chart)"])

metrics = ["타율", "출루율", "장타율", "OPS"]
vals_a = [stats_a["BA"] or 0, stats_a["OBP"] or 0, stats_a["SLG"] or 0, stats_a["OPS"] or 0]
vals_b = [stats_b["BA"] or 0, stats_b["OBP"] or 0, stats_b["SLG"] or 0, stats_b["OPS"] or 0]

df = pd.DataFrame({
    "metric": metrics * 2,
    "player": ["A"] * len(metrics) + ["B"] * len(metrics),
    "value": vals_a + vals_b,
})

 # 툴팁 포맷: 소수 3자리
tooltip = ['player', 'metric', alt.Tooltip('value:Q', format='.3f')]

if chart_type == "세로 막대 (Vertical Bars)":
    base = alt.Chart(df).mark_bar().encode(
        x=alt.X('metric:N', title='지표', sort=["타율", "출루율", "장타율", "OPS"]),
        xOffset='player:N',
        y=alt.Y('value:Q', title='값 (소수)'),
        color=alt.Color('player:N', scale=alt.Scale(range=['#1f77b4', '#ff7f0e'])),
        tooltip=tooltip
    ).properties(width=600, height=350)

    labels = alt.Chart(df).mark_text(dy=-7, size=11).encode(
        x=alt.X('metric:N', sort=["타율", "출루율", "장타율", "OPS"]),
        xOffset='player:N',
        y=alt.Y('value:Q'),
        text=alt.Text('value:Q', format='.3f'),
        color=alt.value('black')
    )

    chart = (base + labels)

elif chart_type == "가로 막대 (Horizontal Bars)":
    base = alt.Chart(df).mark_bar().encode(
        y=alt.Y('metric:N', title='지표', sort=["타율", "출루율", "장타율", "OPS"]),
        x=alt.X('value:Q', title='값 (소수)'),
        xOffset='player:N',
        color=alt.Color('player:N', scale=alt.Scale(range=['#1f77b4', '#ff7f0e'])),
        tooltip=tooltip
    ).properties(width=700, height=300)

    labels = alt.Chart(df).mark_text(dx=5, size=11, align='left').encode(
        y=alt.Y('metric:N', sort=["타율", "출루율", "장타율", "OPS"]),
        x=alt.X('value:Q'),
        xOffset='player:N',
        text=alt.Text('value:Q', format='.3f'),
        color=alt.value('black')
    )

    chart = (base + labels)

else:  # Line Chart
    # 선 그래프는 player별로 선을 그리고 포인트와 라벨 표시
    chart = alt.Chart(df).mark_line(point=True).encode(
        x=alt.X('metric:N', title='지표', sort=["타율", "출루율", "장타율", "OPS"]),
        y=alt.Y('value:Q', title='값 (소수)'),
        color=alt.Color('player:N', scale=alt.Scale(range=['#1f77b4', '#ff7f0e'])),
        strokeWidth=alt.value(2),
        tooltip=tooltip
    ).properties(width=700, height=350)

    labels = alt.Chart(df).mark_text(dy=-12, size=11).encode(
        x=alt.X('metric:N', sort=["타율", "출루율", "장타율", "OPS"]),
        y=alt.Y('value:Q'),
        color=alt.Color('player:N', scale=alt.Scale(range=['#1f77b4', '#ff7f0e'])),
        text=alt.Text('value:Q', format='.3f')
    )

    chart = (chart + labels)

st.altair_chart(chart, use_container_width=True)

st.caption("참고: 그래프의 값은 소수(예: 0.333) 기준입니다. 타율/출루율/장타율/OPS는 소수로 표시됩니다.")
