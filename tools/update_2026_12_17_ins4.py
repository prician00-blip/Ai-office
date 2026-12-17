#!/usr/bin/env python3
"""12/17 밤 내보험사용법 4일차 3편(EP.10~12) 공개 완료 반영 → v1.2.20.

- 12/17 공개 합계 40편 (골프카트 34 + 내보험 6) · 내보험 누적 12/40편
- 내보험사용법 4일차 3편 = EP.10 인플레이션(20:32)·EP.11 인생의 목돈(20:41)·EP.12 경상수지(20:51)
- 이슈 #113 종료(설윤 검증 댓글)
- 목요일 「남산 뷰 글래스하우스 윈터 라운지 & 홀리데이 테라스」 씬·골프카트 누적 519편은 그대로 유지
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data" / "live-status.json"
d = json.loads(P.read_text(encoding="utf-8"))

d["version"] = "1.2.20"
d["generated_at"] = "2026-12-17T21:05:00+09:00"

GC_LAST = "https://youtube.com/shorts/q-UljXWVeDw"     # EP.484 (골프카트 48차 마지막)
INS_LAST = "https://youtube.com/shorts/66omYpRMpLk"    # EP.12 경상수지 (내보험 4일차 마지막)
ISSUE = "https://github.com/prician00-blip/Ai-office/issues/113"

# ── 요약 카드 ────────────────────────────────────────────────
for s in d["summary"]:
    if s["id"] == "today":
        s["label"] = "12/17 공개"
        s["value"] = "40편"
        s["sub"] = ("골프카트 34편(EP.451~454 4편 00:03~00:07 + 48차 EP.455~484 30편 16:05~20:24) "
                    "+ 내보험사용법 6편(3일차 EP.7~9 12:56~13:05 + 4일차 EP.10~12 20:32~20:51)")
        s["tone"] = "green"
    elif s["id"] == "total":
        s["label"] = "골프카트 누적"
        s["value"] = "519편"
        s["sub"] = "채널 페이지 동영상 519개 · 구독자 59명 · 48차 30편 신규 공개"
        s["tone"] = "blue"
    elif s["id"] == "exceptions":
        s["value"] = "33/33"
        s["sub"] = ("playabilityStatus OK · 재생 불가 0편 · 골프카트 30편 + 내보험사용법 3편"
                    "(EP.10~12) 공개 페이지 검증")
        s["tone"] = "green"

# ── 규칙: 소재 기준 (변경 없음 · 구현 배치만 유지) ─────────────
for r in d["rules"]:
    if r["id"] == "women-pro":
        r["desc"] = r["desc"].replace(
            "EP.305~484 각 배치 30편",
            "EP.305~484 각 배치 30편")

E = {e["id"]: e for e in d["entities"]}

# ── 대표 ─────────────────────────────────────────────────────
boss = E["boss"]
boss["status"] = "12/17 골프카트 34편 + 내보험 6편 공개 · 채널 누적 519편"
boss["status_tone"] = "green"
boss["stats"] = [
    {"label": "12/17 공개", "value": "40편"},
    {"label": "채널 누적", "value": "519편"},
    {"label": "내보험 누적", "value": "12/40편"},
    {"label": "예외 확인", "value": "0건"},
]
boss["items"] = [
    {
        "title": "내보험사용법 4일차 3편 공개·검증 완료 (EP.10~12)",
        "meta": "12/17 20:32~20:51 KST · oEmbed 200 3/3 · 채널 귀속 · playabilityStatus OK 3/3 · 249개국 · 0:58~0:59 · 이슈 #113 종료 · 누적 12/40편",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 EP.455~484 30편 공개·검증 완료",
        "meta": "12/17 16:05~20:24 KST · oEmbed 30건 200 · 채널 귀속 · playabilityStatus OK 30/30 · 0:08~0:10 · 채널 동영상 519개",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "12/17 남산 글래스하우스 윈터 라운지 씬 유지",
        "meta": "08:30 의상·배경 교체(c30d7ff · v1.2.17) 그대로 · v1.2.20은 현황만 갱신",
        "badge": "유지",
        "tone": "blue",
    },
]
boss["actions"][1]["value"] = (
    "대표님, 12-17 21:05 기준입니다.\n"
    "· 내보험사용법 4일차 3편(EP.10~12) 공개 완료 (20:32·20:41·20:51 · oEmbed 200·재생 OK 3/3 · 누적 12/40편 · 이슈 #113 종료)\n"
    "· 골프카트 12/17 공개 34편 (EP.451~454 4편 + 48차 EP.455~484 30편 · 채널 누적 519편)\n"
    "· 12/17 총 공개 40편(골프 34 + 내보험 6) · 재생 불가 0편 · 업로드 대기 0편\n"
    "· 내보험 5일차 EP.13~15는 12/18 제작·공개 예정"
)

# ── 설윤 ────────────────────────────────────────────────────
apex = E["apex"]
apex["status"] = "내보험 4일차 검증·이슈 #113 종료"
apex["status_tone"] = "green"
apex["stats"] = [
    {"label": "업로드 대기", "value": "0편"},
    {"label": "내보험 4일차", "value": "검증 완료"},
    {"label": "이슈 #113", "value": "종료"},
    {"label": "데이터 기준", "value": "21:05"},
]
apex["items"] = [
    {
        "title": "내보험 4일차 EP.10~12 공개 검증",
        "meta": "oEmbed 3건 200·채널 귀속·제목 3/3 일치·playabilityStatus OK 3/3·249개국·쇼츠 탭 상단 3편 노출·설명란 v2 정본 줄 차이 0건 · verify_ep10_12.json",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "이슈 #113 검증 댓글 후 종료",
        "meta": "설윤 명의 검증 댓글(issuecomment-7805107360) · CLOSED 2026-12-17 20:55 · 누적 12/40편",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 48차 30편 검증 유지",
        "meta": "EP.455~484 oEmbed 30건 200·재생 OK 30/30·채널 동영상 519개 · upload_data.md 48차 기록",
        "badge": "유지",
        "tone": "blue",
    },
]
apex["actions"][1]["value"] = (
    "[설윤] 12-17 21:05 기준\n"
    "· 내보험사용법 4일차 EP.10~12(20:32·20:41·20:51) 공개 확인 · oEmbed 200·playabilityStatus OK·설명란 v2 정본 일치 · 누적 12/40편\n"
    "· 채널 표시 동영상 33개·구독자 7명 · 이슈 #113 CLOSED\n"
    "· 골프카트 48차 EP.455~484 30편 유지 (채널 누적 519편·구독자 59명)\n"
    "· 12/17 총 공개 40편 · 업로드 대기 0편 · 재생 불가 0편"
)

# ── 카리나 ──────────────────────────────────────────────────
karina = E["karina"]
karina["status"] = "차기 소재 검색 대기 · 다음 12/18 09:00"
karina["stats"][3]["value"] = "12/18 09:00"

# ── 윈터 ────────────────────────────────────────────────────
tulong = E["tulong"]
tulong["status"] = "12/17 골프카트 34편 + 내보험 6편 공개"
tulong["stats"] = [
    {"label": "12/17 공개", "value": "40편"},
    {"label": "채널 누적", "value": "519편"},
    {"label": "내보험 누적", "value": "12/40편"},
    {"label": "업로드 대기", "value": "0편"},
]
tulong["items"] = [
    {
        "title": "내보험사용법 4일차 3편 공개 (EP.10~12)",
        "meta": "12/17 20:32·20:41·20:51 · 0:59·0:59·0:58 · 재생 OK 3/3 · 누적 12/40편 · 이슈 #113 종료",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "골프카트 EP.455~484 30편 공개",
        "meta": "스튜디오 직접 게시 12/17 16:05~20:24 · 0:08~0:10 · oEmbed 200·재생 OK 30/30 · 채널 동영상 519개",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "골프카트 EP.451~454 4편 공개 유지",
        "meta": "12/17 00:03~00:07 · 47차 마무리 4편 · 채널 동영상 489개에서 이어짐",
        "badge": "유지",
        "tone": "blue",
    },
]
tulong["actions"][1]["value"] = (
    "윈터, 내보험 4일차 3편(EP.10~12) 공개 확인했습니다.\n"
    "· EP.10 인플레이션이란? https://youtube.com/shorts/oLquLllallM (20:32)\n"
    "· EP.11 인생에 준비해야 하는 목돈 https://youtube.com/shorts/90U_QiXNv3I (20:41)\n"
    "· EP.12 경상수지란? https://youtube.com/shorts/66omYpRMpLk (20:51)\n"
    "oEmbed 200·채널 귀속·제목 일치·playabilityStatus OK 3/3·설명란 v2 정본 일치 확인, 누적 12/40편. 이슈 #113을 닫았습니다.\n"
    "다음 5일차 EP.13~15 올리면 URL 보내 주세요. 설명란 첫 줄 정본 제목 줄은 기존처럼 빼고 올려도 됩니다."
)

# ── 골프카트 부스 (유지) ─────────────────────────────────────
gc = E["golfcart"]
gc["status"] = "48차 30편 공개 · 누적 519편"
gc["status_tone"] = "green"
gc["stats"] = [
    {"label": "채널 누적", "value": "519편"},
    {"label": "12/17 공개", "value": "34편"},
    {"label": "포맷", "value": "풀스크린 9:16"},
    {"label": "검수", "value": "안유진"},
]
gc["actions"][0]["value"] = GC_LAST

# ── 내보험사용법 부스 ────────────────────────────────────────
ins = E["insurance"]
ins["status"] = "12/17 6편 공개 · 누적 12/40편"
ins["status_tone"] = "green"
ins["tag"] = (
    "보상·보험과 경제용어의 핵심을 정리하는 9:16 쇼츠 채널입니다. 노란 후드·우산 마스코트(안경 기준)를 사용하고, "
    "2026-12-15부터 경제용어 40편을 매일 3편씩 순차 제작·공개합니다. 12/17에는 3일차 3편(EP.7~9)과 "
    "4일차 3편(EP.10~12)까지 12편이 공개됐습니다."
)
ins["stats"] = [
    {"label": "12/17 공개", "value": "6편"},
    {"label": "누적", "value": "12/40편"},
    {"label": "채널 동영상", "value": "33개"},
    {"label": "구독자", "value": "7명"},
]
ins["items"] = [
    {
        "title": "경상수지란? 상품과 서비스, 소득을 합친 대외거래 성적표입니다 (EP.12)",
        "meta": "12/17 20:51 공개 · 0:58 · oEmbed 200·재생 OK · 조회 65 · https://youtube.com/shorts/66omYpRMpLk",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "인생에 준비해야 하는 목돈, 주거와 교육 그리고 노후를 숫자로 봅니다 (EP.11)",
        "meta": "12/17 20:41 공개 · 0:59 · 재생 OK · 조회 159 · https://youtube.com/shorts/90U_QiXNv3I",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "인플레이션이란? 전반적인 물가가 지속해서 오르는 현상입니다 (EP.10)",
        "meta": "12/17 20:32 공개 · 0:59 · 재생 OK · 조회 314 · https://youtube.com/shorts/oLquLllallM",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "완화정책이란? (EP.7) · 신용스프레드란? (EP.8) · GDP가 뭔가요? (EP.9)",
        "meta": "12/17 12:56·13:01·13:05 공개 · 0:58~0:59 · 재생 OK 3/3 · 이슈 #112 종료 · 3일차 3편",
        "badge": "공개",
        "tone": "green",
    },
]
ins["actions"][0]["label"] = "EP.10~EP.12 공개 링크 복사"
ins["actions"][0]["value"] = (
    "내보험사용법 4일차 3편 공개 완료 (2026-12-17)\n"
    "· EP.10 인플레이션이란? 전반적인 물가가 지속해서 오르는 현상입니다 https://youtube.com/shorts/oLquLllallM\n"
    "· EP.11 인생에 준비해야 하는 목돈, 주거와 교육 그리고 노후를 숫자로 봅니다 https://youtube.com/shorts/90U_QiXNv3I\n"
    "· EP.12 경상수지란? 상품과 서비스, 소득을 합친 대외거래 성적표입니다 https://youtube.com/shorts/66omYpRMpLk\n"
    "누적 12/40편 · 이슈 #113 종료 · 채널 동영상 33개·구독자 7명"
)
ins["actions"][1]["label"] = "EP.12 최신 영상 열기"
ins["actions"][1]["value"] = INS_LAST

# ── 안유진 ──────────────────────────────────────────────────
inst = E["instinct"]
inst["status"] = "검수 완료 · 업로드 예외 0건"
inst["stats"][1]["value"] = "#89~#113"
inst["items"] = [
    {
        "title": "내보험사용법 4일차 3편 공개 검증 확인",
        "meta": "12/17 · 이슈 #113 CLOSED · EP.10~12 설명란 v2 정본 일치 · 누적 12/40편",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 EP.455~484 30편 재생 확인",
        "meta": "12/17 · playabilityStatus OK 30/30 · 0:08~0:10 · 예외 0편",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "보류 권고 시에만 확인 요청",
        "meta": "저작권·정책 위험 또는 보류 권고 편만 대표님 확인",
        "badge": "가동",
        "tone": "blue",
    },
]

# ── 제작 큐 ─────────────────────────────────────────────────
# 4일차 항목을 완료로 갱신하고 1순위로 올린다.
day4 = next((q for q in d["queue"] if q["id"] == "insurance-day4"), None)
for q in d["queue"]:
    q["priority"] += 1
if day4 is None:
    day4 = {"id": "insurance-day4"}
    d["queue"].insert(0, day4)
else:
    d["queue"].remove(day4)
    d["queue"].insert(0, day4)

day4.update({
    "priority": 1,
    "title": "내보험사용법 경제용어 4일차 3편 공개 완료 (EP.10~12 · 이슈 #113)",
    "kind": "쇼츠 · 경제용어",
    "channel": "내보험사용법",
    "stage": "공개 완료 · 이슈 종료",
    "stage_key": "published",
    "progress": 100,
    "due": "2026-12-17T20:51:30+09:00",
    "due_label": "12/17 20:32~20:51 공개 · 누적 12/40편 · 채널 동영상 33개",
    "note": (
        "경제용어 #10~#12 · EP.10 인플레이션 20:32:25, EP.11 인생의 목돈 20:41:59, EP.12 경상수지 20:51:30 · "
        "oEmbed 3건 200 · 채널 귀속(UCAYjPtRaz0WbFZKdq490V9A) · 제목 3/3 일치 · playabilityStatus OK 3/3 · "
        "isFamilySafe true·249개국 · 길이 0:59·0:59·0:58 · 설명란 v2 정본 줄 차이 0건 · "
        "검증 댓글(issuecomment-7805107360) 후 CLOSED · 채널 구독자 7명"
    ),
    "owner": "윈터",
    "action_label": "공개 링크 문구 복사",
    "action_text": (
        "윈터, 내보험사용법 4일차 3편 공개 확인했습니다.\n"
        "· EP.10 인플레이션이란? 전반적인 물가가 지속해서 오르는 현상입니다 https://youtube.com/shorts/oLquLllallM\n"
        "· EP.11 인생에 준비해야 하는 목돈, 주거와 교육 그리고 노후를 숫자로 봅니다 https://youtube.com/shorts/90U_QiXNv3I\n"
        "· EP.12 경상수지란? 상품과 서비스, 소득을 합친 대외거래 성적표입니다 https://youtube.com/shorts/66omYpRMpLk\n"
        "oEmbed 200·채널 귀속·제목 일치·playabilityStatus OK·설명란 v2 정본 반영 확인, 누적 12/40편입니다. 이슈 #113은 종료했습니다.\n"
        "다음 5일차 EP.13~15 올리면 URL 보내 주세요."
    ),
})

# 5일차 항목을 2순위로 추가(대기)
d["queue"].insert(1, {
    "id": "insurance-day5",
    "priority": 2,
    "title": "내보험사용법 경제용어 5일차 3편 (EP.13~15)",
    "kind": "쇼츠 · 경제용어",
    "channel": "내보험사용법",
    "stage": "제작 대기",
    "stage_key": "queued",
    "progress": 0,
    "due": "2026-12-18T12:00:00+09:00",
    "due_label": "12/18 제작·공개 예정 · 누적 12/40편에서 시작",
    "note": "4일차 3편 공개 완료(누적 12/40편) 후 다음 순번 · 매일 3편 순차 루틴 유지",
    "owner": "윈터",
    "action_label": "대기 링크 문구 복사",
    "action_text": (
        "윈터, 내보험 4일차 3편까지 누적 12/40편 확인했습니다.\n"
        "5일차 EP.13~15 올리면 URL 보내 주세요."
    ),
})

# 우선순위 재정리(중복 제거)
for i, q in enumerate(d["queue"], start=1):
    q["priority"] = i

# ── 업로드 현황 ─────────────────────────────────────────────
d["upload_plan"] = {
    "title": "12/17 업로드 현황",
    "channel": "골프카트 34편(EP.451~454 4 + EP.455~484 30) + 내보험사용법 6편",
    "steps": [
        {"time": "골프카트 47차", "label": "EP.451~454 4편 공개 (12/17 00:03~00:07)"},
        {"time": "내보험 3일차", "label": "경제용어 EP.7~9 3편 공개 (12/17 12:56~13:05)"},
        {"time": "골프카트 48차", "label": "EP.455~484 30편 공개 (12/17 16:05~20:24)"},
        {"time": "내보험 4일차", "label": "EP.10~12 3편 공개 (12/17 20:32~20:51) · 누적 12/40편"},
        {"time": "검증", "label": "골프 oEmbed 30건 200 · 재생 OK 30/30 · 내보험 3편 OK 3/3 · 이슈 #112·#113 종료"},
        {"time": "합계", "label": "12/17 공개 40편(골프 34 + 내보험 6) · 골프카트 누적 519편 · 내보험 12/40편 · 대기 0편"},
    ],
    "note": (
        "골프카트 EP.455~484 30편 oEmbed 200·채널 귀속·제목 30/30 일치·playabilityStatus OK 30/30 확인 · "
        "채널 페이지 동영상 519개·구독자 59명·조회수 188,227회 · 내보험사용법 EP.10~12 oEmbed 200·재생 OK 3/3·"
        "설명란 v2 정본 일치, 채널 동영상 33개·구독자 7명·누적 12/40편 · 재생 불가·처리 정체 0편"
    ),
}

# ── 바로가기 ────────────────────────────────────────────────
for s in d["shortcuts"]:
    if s["label"] == "골프카트":
        s["sub"] = "누적 519편 (12/17 공개 34편)"
        s["href"] = GC_LAST
    elif s["label"] == "내보험사용법":
        s["sub"] = "12/17 공개 6편 · 누적 12/40편"
        s["href"] = INS_LAST

# ── 출처 메모 ───────────────────────────────────────────────
d["notes"]["source"] = (
    "2026-12-17 20:55~21:00 KST 확인(내보험사용법 4일차 EP.10~12 20:32:25·20:41:59·20:51:30 공개, "
    "oEmbed 200 3/3·채널 귀속 UCAYjPtRaz0WbFZKdq490V9A·제목 3/3 일치·playabilityStatus OK 3/3·"
    "isFamilySafe true·249개국·0:59·0:59·0:58·설명란 v2 정본 줄 차이 0건, 채널 동영상 33개·구독자 7명·누적 12/40편, "
    "이슈 #113 CLOSED) · 골프카트 EP.455~484 30편·채널 누적 519편·구독자 59명·조회수 188,227회는 v1.2.19 값 유지 · "
    "12/17 남산 글래스하우스 윈터 라운지 씬(v1.2.17) 유지"
)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("version", d["version"], "entities", len(d["entities"]), "queue", len(d["queue"]))
