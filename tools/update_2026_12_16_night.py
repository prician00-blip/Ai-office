#!/usr/bin/env python3
"""2026-12-16 21:55 KST 갱신: 내보험사용법 2일차 3편(경제용어 #4~#6) 공개·검증 반영 (v1.2.15).

- 삼청동 모던 한옥 티 라운지 & 윈터 코트야드 씬(v1.2.14)과 골프카트 누적 429편은 그대로 유지.
- 내보험사용법 부스·일일/누적 현황에 2일차 3편(누적 6/40편, 12/16 공개 3편, EP.4~EP.6 URL) 반영.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "live-status.json"

EP4_URL = "https://youtube.com/shorts/DfhwgEWKnQE"
EP5_URL = "https://youtube.com/shorts/meucyLZ7NVw"
EP6_URL = "https://youtube.com/shorts/qq-tdNv3Vo4"

data = json.loads(SOURCE.read_text(encoding="utf-8"))

data["version"] = "1.2.15"
data["generated_at"] = "2026-12-16T21:55:00+09:00"

# ---------- summary (4 cards) ----------
data["summary"] = [
    {
        "id": "today",
        "label": "12/16 공개",
        "value": "3편",
        "sub": "내보험사용법 2일차 3편(경제용어 #4~#6) · 누적 6/40편 · 골프카트 신규 0편",
        "target": "queue",
        "tone": "green",
    },
    {
        "id": "total",
        "label": "골프카트 누적",
        "value": "429편",
        "sub": "채널 페이지 동영상 429개 · 구독자 56명 · 12/16 신규 0편(변동 없음)",
        "target": "queue",
        "tone": "blue",
    },
    {
        "id": "issues",
        "label": "활성 이슈",
        "value": "—",
        "sub": "GitHub 이슈를 불러오는 중",
        "target": "queue",
        "tone": "gold",
    },
    {
        "id": "exceptions",
        "label": "재생 검증",
        "value": "3/3",
        "sub": "playabilityStatus OK · 재생 불가 0편 · 내보험사용법 2일차 3편 실제 재생",
        "target": "decisions",
        "tone": "green",
    },
]

# ---------- entities ----------
by_id = {e["id"]: e for e in data["entities"]}

boss = by_id["boss"]
boss["status"] = "12/16 내보험사용법 2일차 3편 공개 · 누적 6/40편"
boss["stats"] = [
    {"label": "12/16 공개", "value": "3편"},
    {"label": "채널 누적", "value": "429편"},
    {"label": "내보험 누적", "value": "6/40편"},
    {"label": "예외 확인", "value": "0건"},
]
boss["items"] = [
    {
        "title": "내보험사용법 2일차 3편 공개·검증 완료",
        "meta": "경제용어 #4~#6 · 20:59~21:43 KST · oEmbed 3건 200 · 채널 귀속 · playabilityStatus OK 3/3 · 0:58~0:59 실제 재생",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "이슈 #109 2차 검수 PASS → 공개 → 종료",
        "meta": "안유진 2차 PASS(12/16 01:33) · 윈터 수정본 v2 반영 · 공개 URL 3건·재생 검증 댓글 등록 후 CLOSED",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "12/16 삼청동 한옥 티 라운지 씬 유지",
        "meta": "08:30 의상·배경 교체(268f6f6) 그대로 · 골프카트 누적 429편 유지",
        "badge": "유지",
        "tone": "blue",
    },
]
boss["actions"][1]["value"] = (
    "대표님, 12-16 21:55 기준입니다.\n"
    "· 내보험사용법 12/16 공개 3편 (경제용어 #4~#6 · 20:59~21:43 · 누적 6/40편)\n"
    "· oEmbed 3건 200 · 채널 귀속 · playabilityStatus OK 3/3 · 제목·설명란 정본 일치\n"
    "· 골프카트 누적 429편 (12/16 신규 업로드 0편 · 채널 페이지 동영상 429개 · 구독자 56명)\n"
    "· 이슈 #109 검증 댓글 등록 후 종료 · 재생 불가 0편\n"
    "· 다음은 12/17 08:30 오피스 의상 교체, 09:00 카리나 소재 검색, 3일차(경제용어 #7~#9) 3편"
)

apex = by_id["apex"]
apex["status"] = "이슈·업로드 실시간 연동 · 내보험 2일차 기록"
apex["stats"] = [
    {"label": "업로드 대기", "value": "0편"},
    {"label": "이슈 #109", "value": "종료"},
    {"label": "내보험 2일차", "value": "기록 완료"},
    {"label": "데이터 기준", "value": "21:55"},
]
apex["items"] = [
    {
        "title": "이슈 #109 검증 댓글·종료 처리",
        "meta": "설윤 명의 댓글(공개 URL 3건·oEmbed 200·playabilityStatus OK·제목·설명란 일치) 등록 후 CLOSED · 12/16 21:48",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "내보험사용법 2일차 3편 공개 검증",
        "meta": "공개 페이지에서 3편 직접 확인 · 제한·연령 제한 없음 · 249개국 · 채널 Shorts 탭 노출",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 429편·삼청동 씬 유지",
        "meta": "12/16 신규 업로드 0편 · v1.2.14 씬 그대로 두고 현황만 갱신",
        "badge": "유지",
        "tone": "blue",
    },
]
apex["actions"][1]["value"] = (
    "[설윤] 12-16 21:55 기준\n"
    "· 내보험사용법 12/16 공개 3편 (경제용어 #4~#6 · oEmbed 200·playabilityStatus OK 3/3 · 0:58~0:59 실제 재생) · 누적 6/40편\n"
    "· 골프카트 누적 429편 (12/16 신규 0편)\n"
    "· 이슈 #109: 검증 댓글 등록 후 CLOSED\n"
    "· 업로드 대기 0편 · 제작 중 0편 · 재생 불가 0편"
)

karina = by_id["karina"]
karina["status"] = "차기 소재 검색 대기 · 다음 12/17 09:00"
karina["stats"] = [
    {"label": "검색 주기", "value": "매일 09:00"},
    {"label": "최근 이슈", "value": "#96"},
    {"label": "소재 발주", "value": "#96"},
    {"label": "다음 검색", "value": "12/17 09:00"},
]

tulong = by_id["tulong"]
tulong["status"] = "12/16 내보험사용법 2일차 3편 공개"
tulong["stats"] = [
    {"label": "12/16 공개", "value": "3편"},
    {"label": "내보험 누적", "value": "6/40편"},
    {"label": "업로드 대기", "value": "0편"},
    {"label": "채널 누적", "value": "429편"},
]
tulong["items"] = [
    {
        "title": "내보험사용법 경제용어 2일차 3편 공개",
        "meta": "스튜디오 직접 게시 20:59~21:43 · 0:58~0:59 · oEmbed 200·playabilityStatus OK 3/3",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "1일차 3편 공개 유지",
        "meta": "12/15 21:22~21:28 · 기준금리·단리복리·실질금리 · 조회 1.1천~1.2천",
        "badge": "유지",
        "tone": "blue",
    },
    {
        "title": "골프카트 429편 유지",
        "meta": "45차까지 공개 유지 · 12/16 신규 업로드 0편",
        "badge": "유지",
        "tone": "blue",
    },
]
tulong["actions"][1]["value"] = (
    "윈터, 12/16 내보험사용법 2일차 3편 공개 확인했습니다. oEmbed 3건 200·채널 귀속·제목 일치·"
    "playabilityStatus OK 3/3·실제 재생·길이 0:58~0:59 확인, 이슈 #109에 공개 URL과 검증 기록 남긴 뒤 종료했습니다. "
    "대시보드도 12/16 공개 3편·누적 6/40편(v1.2.15)으로 반영했습니다. "
    "다음 3일차(경제용어 #7~#9) 3편 올리면 URL 보내 주세요."
)

golfcart = by_id["golfcart"]
golfcart["status"] = "12/16 신규 0편 · 누적 429편 유지"
golfcart["stats"] = [
    {"label": "채널 누적", "value": "429편"},
    {"label": "12/16 공개", "value": "0편"},
    {"label": "포맷", "value": "풀스크린 9:16"},
    {"label": "검수", "value": "안유진"},
]

insurance = by_id["insurance"]
insurance["status"] = "12/16 2일차 3편 공개 · 누적 6/40편"
insurance["status_tone"] = "green"
insurance["tag"] = (
    "보상·보험과 경제용어의 핵심을 정리하는 9:16 쇼츠 채널입니다. 노란 후드·우산 마스코트(안경 기준)를 사용하고, "
    "2026-12-15부터 경제용어 40편을 매일 3편씩 순차 제작·공개합니다. 12/16 2일차 3편까지 6편이 공개됐습니다."
)
insurance["stats"] = [
    {"label": "12/16 공개", "value": "3편"},
    {"label": "누적", "value": "6/40편"},
    {"label": "채널 동영상", "value": "27개"},
    {"label": "구독자", "value": "6명"},
]
insurance["items"] = [
    {
        "title": "명목금리와 실질금리, 뭐가 다를까? (EP.4)",
        "meta": "12/16 20:59 공개 · 0:59 · oEmbed 200·재생 OK · 조회 206 · " + EP4_URL,
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "장단기 금리차가 역전되면 왜 경계할까? (EP.5)",
        "meta": "12/16 21:03 공개 · 0:58 · oEmbed 200·재생 OK · 조회 445 · " + EP5_URL,
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "긴축재정이란? 지출이 늘어도 긴축일 수 있습니다 (EP.6)",
        "meta": "12/16 21:43 공개 · 0:58 · oEmbed 200·재생 OK · 조회 97 · " + EP6_URL,
        "badge": "공개",
        "tone": "green",
    },
]
insurance["actions"] = [
    {
        "label": "EP.4~EP.6 공개 링크 복사",
        "type": "copy",
        "value": (
            "내보험사용법 경제용어 2일차 3편 (2026-12-16 공개)\n"
            "· EP.4 명목금리와 실질금리, 뭐가 다를까? " + EP4_URL + "\n"
            "· EP.5 장단기 금리차가 역전되면 왜 경계할까? " + EP5_URL + "\n"
            "· EP.6 긴축재정이란? 지출이 늘어도 긴축일 수 있습니다 " + EP6_URL + "\n"
            "누적 6/40편 · oEmbed 200 · playabilityStatus OK 3/3"
        ),
    },
    {
        "label": "EP.6 최신 영상 열기",
        "type": "link",
        "value": EP6_URL,
    },
    {
        "label": "채널 규칙 복사",
        "type": "copy",
        "value": (
            "내보험사용법 규칙\n· 9:16 쇼츠 · 보상·보험 핵심 정리\n"
            "· 노란 후드·우산 마스코트는 안경 쓴 3-ref_glasses.png 기준\n"
            "· 이메일 주소·안내 문구, 타사 로고, 개인 연락처·배지 문구 금지\n· 설명란에 스크립트 전문"
        ),
    },
]

instinct = by_id["instinct"]
instinct["stats"] = [
    {"label": "역할", "value": "에디터"},
    {"label": "검수 완료", "value": "#89~#109"},
    {"label": "업로드 예외", "value": "0건"},
    {"label": "기준", "value": "풀스크린 9:16"},
]
instinct["items"] = [
    {
        "title": "내보험사용법 경제용어 2일차 3편 2차 검수 PASS",
        "meta": "12/16 · 이슈 #109 · EP.6 훅=제목 통일·EP.5·EP.6 공식 출처 보완 반영 확인 · 외부 저작물 미사용",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "내보험사용법 1일차 3편 2차 검수 PASS",
        "meta": "12/15 · 대본·자막·설명란·출처 기준 · 공개 후 재생 이상 없음",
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

# ---------- queue ----------
existing = {q["id"]: q for q in data["queue"]}
for i, qid in enumerate(["insurance-day1-3", "golf-45-user5", "ep365-394", "ep335-364", "ep305-334", "ep245-304", "ep215-244", "ep185-214"]):
    if qid in existing:
        existing[qid]["priority"] = i + 2

data["queue"] = [
    {
        "id": "insurance-day2-3",
        "priority": 1,
        "title": "내보험사용법 경제용어 2일차 3편 공개 완료 (이슈 #109)",
        "kind": "쇼츠 · 경제용어",
        "channel": "내보험사용법",
        "stage": "공개 완료",
        "stage_key": "published",
        "progress": 100,
        "due": "2026-12-16T21:43:20+09:00",
        "due_label": "12/16 20:59~21:43 공개 · 재생 OK 3/3 · 누적 6/40편 · 채널 동영상 27개",
        "note": (
            "경제용어 #4~#6 · EP.4 명목금리·실질금리 20:59:51, EP.5 장단기 금리차 21:03:02, EP.6 긴축재정 21:43:20 · "
            "oEmbed 3건 200 · 채널 귀속(UCAYjPtRaz0WbFZKdq490V9A) · 제목·설명란 정본 일치 · playabilityStatus OK 3/3 · "
            "isFamilySafe·249개국·재생 제한 없음 · 길이 0:58~0:59 · 21:50 조회 206·445·97 · "
            "이슈 #109 2차 PASS 후 공개 → 검증 댓글 → CLOSED · 3일차(#7~#9)는 12/17"
        ),
        "owner": "윈터",
        "action_label": "공개 링크 문구 복사",
        "action_text": (
            "윈터, 내보험사용법 2일차 3편 공개 확인했습니다.\n"
            "· EP.4 명목금리·실질금리 " + EP4_URL + "\n"
            "· EP.5 장단기 금리차 " + EP5_URL + "\n"
            "· EP.6 긴축재정 " + EP6_URL + "\n"
            "oEmbed 200·채널 귀속·제목·설명란 일치·playabilityStatus OK·실제 재생 확인, 누적 6/40편. 이슈 #109에 기록하고 종료했습니다."
        ),
    },
] + [existing[qid] for qid in ["insurance-day1-3", "golf-45-user5", "ep365-394", "ep335-364", "ep305-334", "ep245-304", "ep215-244", "ep185-214"] if qid in existing]

if "insurance-day1-3" in existing:
    existing["insurance-day1-3"]["due_label"] = "12/15 21:22~21:28 공개 · 재생 OK 3/3 · 누적 6편 중 3편"

# ---------- upload plan ----------
data["upload_plan"] = {
    "title": "12/16 업로드 현황",
    "channel": "내보험사용법 (골프카트 신규 0편)",
    "steps": [
        {"time": "내보험 2일차", "label": "경제용어 #4~#6 3편 공개 (20:59~21:43)"},
        {"time": "골프카트", "label": "12/16 신규 업로드 0편 · 45차까지 누적 429편 유지"},
        {"time": "검증", "label": "oEmbed 3건 200 · 채널 귀속 · playabilityStatus OK 3/3 · 실제 재생"},
        {"time": "합계", "label": "12/16 공개 3편 · 내보험 누적 6/40편 · 골프카트 누적 429편 · 대기 0편"},
    ],
    "note": (
        "내보험사용법 2일차 3편 oEmbed 200·채널 귀속·제목 일치·playabilityStatus OK 3/3 확인 · "
        "채널 페이지 동영상 27개·구독자 6명 · 골프카트 채널 페이지 동영상 429개·구독자 56명(12/16 변동 없음) · "
        "재생 불가·처리 정체 0편"
    ),
}

# ---------- shortcuts ----------
for sc in data["shortcuts"]:
    if sc["label"] == "골프카트":
        sc["sub"] = "누적 429편 (12/16 신규 0편)"
    elif sc["label"] == "내보험사용법":
        sc["sub"] = "12/16 공개 3편 · 누적 6/40편"
        sc["href"] = EP6_URL

data["notes"]["source"] = (
    "2026-12-16 21:55 KST 확인(내보험사용법 경제용어 #4~#6 20:59~21:43 공개, oEmbed 3건 200·채널 귀속·제목 일치, "
    "공개 페이지 playabilityStatus OK·실제 재생·lengthSeconds 58~59초·isFamilySafe·249개국 확인, "
    "내보험사용법 채널 동영상 27개·구독자 6명 · 골프카트 429편·구독자 56명은 12/15 21:35 기준 유지) 및 GitHub 이슈 #109 기준"
)

SOURCE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated", SOURCE, "version", data["version"], "entities", len(data["entities"]), "queue", len(data["queue"]))
