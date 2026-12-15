#!/usr/bin/env python3
"""2026-12-15 21:35 KST 갱신: 골프카트 45차(대표님 첨부 5편) + 내보험사용법 1일차 3편 공개·검증 반영."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "live-status.json"

data = json.loads(SOURCE.read_text(encoding="utf-8"))

data["version"] = "1.2.13"
data["generated_at"] = "2026-12-15T21:35:00+09:00"

# ---------- summary (4 cards) ----------
data["summary"] = [
    {
        "id": "today",
        "label": "12/15 공개",
        "value": "38편",
        "sub": "골프카트 35편(44차 30 + 첨부 5) · 내보험사용법 3편",
        "target": "queue",
        "tone": "green",
    },
    {
        "id": "total",
        "label": "골프카트 누적",
        "value": "429편",
        "sub": "채널 페이지 동영상 429개 · 구독자 56명 · 스튜디오 Shorts 약 431개",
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
        "value": "38/38",
        "sub": "playabilityStatus OK · 재생 불가 0편 · 내보험사용법 3편 720×1280 실제 재생",
        "target": "decisions",
        "tone": "green",
    },
]

# ---------- entities ----------
by_id = {e["id"]: e for e in data["entities"]}

boss = by_id["boss"]
boss["status"] = "12/15 골프카트 35편 · 내보험사용법 3편 공개"
boss["stats"] = [
    {"label": "12/15 공개", "value": "35편"},
    {"label": "채널 누적", "value": "429편"},
    {"label": "내보험사용법", "value": "3편"},
    {"label": "예외 확인", "value": "0건"},
]
boss["items"] = [
    {
        "title": "내보험사용법 1일차 3편 공개·검증 완료",
        "meta": "경제용어 #1~#3 · 21:22~21:28 KST · oEmbed 3건 200 · 채널 귀속 · playabilityStatus OK 3/3 · 720×1280 실제 재생",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 대표님 첨부 5편 공개",
        "meta": "45차 EP-U1~U5 · 20:35~20:44 KST · oEmbed 5건 200 · playabilityStatus OK 5/5",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "12/15 쇼츠 30편 공개 유지",
        "meta": "44차 EP.365~394 · 13:52~17:23 · 9:16 풀스크린 정면 위주 여자 스윙 7차",
        "badge": "유지",
        "tone": "blue",
    },
]
boss["actions"][1]["value"] = (
    "대표님, 12-15 21:35 기준입니다.\n"
    "· 골프카트 12/15 공개 35편 (44차 EP.365~394 30편 + 대표님 첨부 5편)\n"
    "· 내보험사용법 12/15 공개 3편 (경제용어 #1~#3 · 21:22~21:28)\n"
    "· 골프카트 누적 429편 (채널 페이지 동영상 429개 · 구독자 56명)\n"
    "· 재생 검증 38편 전부 OK · 재생 불가 0편 · 저작권 위험 알림 없음\n"
    "· 다음은 12/16 08:30 오피스 의상 교체, 09:00 카리나 소재 검색, 09:30 내보험사용법 2일차 3편"
)

apex = by_id["apex"]
apex["status"] = "이슈·업로드 실시간 연동 · 45차·내보험 1일차 기록"
apex["stats"] = [
    {"label": "업로드 대기", "value": "0편"},
    {"label": "45차 배치", "value": "기록 완료"},
    {"label": "내보험 1일차", "value": "기록 완료"},
    {"label": "데이터 기준", "value": "21:35"},
]
apex["items"] = [
    {
        "title": "내보험사용법 1일차 3편 공개 기록",
        "meta": "이슈 #106 · 공개 URL 3건·재생 검증 결과 댓글 등록 · oEmbed 200·playabilityStatus OK·publishDate 21:22~21:28",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "골프카트 45차 5편 공개 기록",
        "meta": "upload_data.md 45차 · EP-U1~U5 · 대표님 직접 첨부분 · 채널 페이지 동영상 429개·구독자 56명",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "12/15 EP.365~394 30편 공개 유지",
        "meta": "44차 배치 · 13:52~17:23 KST · oEmbed 30건 200·채널 귀속·재생 OK 30/30",
        "badge": "유지",
        "tone": "blue",
    },
]
apex["actions"][1]["value"] = (
    "[설윤] 12-15 21:35 기준\n"
    "· 골프카트 12/15 공개 35편 (44차 EP.365~394 30편 + 대표님 첨부 5편) · 채널 누적 429편\n"
    "· 내보험사용법 12/15 공개 3편 (경제용어 #1~#3 · oEmbed 200·playabilityStatus OK·720×1280 재생 확인)\n"
    "· 업로드 대기 0편 · 제작 중 0편 · 재생 불가 0편\n"
    "· 기록: upload_data.md 45차, Ai-office 이슈 #106 공개 URL·검증 댓글"
)

karina = by_id["karina"]
karina["status"] = "차기 소재 검색 대기 · 다음 12/16 09:00"

tulong = by_id["tulong"]
tulong["status"] = "12/15 골프카트 35편 · 내보험사용법 3편"
tulong["stats"] = [
    {"label": "12/15 공개", "value": "35편"},
    {"label": "내보험사용법", "value": "3편"},
    {"label": "업로드 대기", "value": "0편"},
    {"label": "채널 누적", "value": "429편"},
]
tulong["items"] = [
    {
        "title": "내보험사용법 경제용어 1일차 3편 공개",
        "meta": "스튜디오 직접 순차 게시 21:22~21:28 · 0:58 3편 · 재생 검증 OK 3/3",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "골프카트 45차 5편 공개",
        "meta": "대표님 첨부분 · 산악 코스 생존법 ①②③ + 골퍼 3대 거짓말 + 맞바람 · 20:35~20:44",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "EP.365~394 30편 공개 유지",
        "meta": "44차 · 9:16 풀스크린 원포인트 7차 · 0:10~0:12 · 13:52~17:23",
        "badge": "유지",
        "tone": "blue",
    },
]
tulong["actions"][1]["value"] = (
    "윈터, 12/15 내보험사용법 1일차 3편(기준금리·단리복리·실질금리) 공개 확인했습니다. "
    "oEmbed 3건 200·채널 귀속·제목 일치·playabilityStatus OK 3/3·720×1280 실제 재생·길이 0:58 확인, "
    "이슈 #106에 공개 URL과 검증 기록 남겼습니다. 골프카트는 45차 5편 포함 12/15 35편·누적 429편으로 대시보드에 반영했습니다. "
    "내일 2일차(경제용어 #4~#6) 09:30 배치 URL 보내 주세요."
)

golfcart = by_id["golfcart"]
golfcart["status"] = "12/15 35편 공개 · 누적 429편"
golfcart["stats"] = [
    {"label": "채널 누적", "value": "429편"},
    {"label": "12/15 공개", "value": "35편"},
    {"label": "포맷", "value": "풀스크린 9:16"},
    {"label": "검수", "value": "안유진"},
]
golfcart["items"] = [
    {
        "title": "대표님 첨부 5편 공개 (45차)",
        "meta": "12/15 20:35~20:44 · 산악 코스 생존법 ①②③ + 골퍼 3대 거짓말 + 맞바람 · 0:14~0:26 · 원본 406×720 3편·720×1280 2편",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "EP.365~394 30편 공개",
        "meta": "12/15 13:52~17:23 · 정면 위주 여자 스윙 7차 원포인트 30편 · 0:10~0:12",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "EP.335~364 30편 공개 유지",
        "meta": "12/14 21:22~22:04 · 여자 스윙 6차 원포인트 30편 · 0:10~0:12",
        "badge": "유지",
        "tone": "blue",
    },
]
golfcart["actions"][0]["value"] = "https://youtube.com/shorts/DcROLIGmAVo"

insurance = by_id["insurance"]
insurance["status"] = "12/15 1일차 3편 공개 · 재생 OK"
insurance["status_tone"] = "green"
insurance["tag"] = (
    "보상·보험의 핵심을 정리하는 9:16 쇼츠 채널입니다. 노란 후드·우산 마스코트(안경 기준)를 사용하고, "
    "2026-12-15부터 경제용어 1일차 3편(기준금리·단리복리·실질금리)을 시작으로 40편을 매일 3편씩 순차 제작·공개합니다."
)
insurance["stats"] = [
    {"label": "12/15 공개", "value": "3편"},
    {"label": "채널 동영상", "value": "24개"},
    {"label": "형식", "value": "9:16"},
    {"label": "마스코트", "value": "안경 3-ref"},
]
insurance["items"] = [
    {
        "title": "기준금리가 오르면 내 대출 이자는 어떻게 달라질까?",
        "meta": "12/15 21:22 공개 · 0:58 · 720×1280 · 조회 192",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "단리·복리 30년 차이… 1,500만 vs 3,322만 원",
        "meta": "12/15 21:26 공개 · 0:58 · 720×1280 · 조회 163",
        "badge": "공개",
        "tone": "green",
    },
    {
        "title": "예금 3%인데 물가 3.5%… 실질금리는 마이너스",
        "meta": "12/15 21:28 공개 · 0:58 · 720×1280 · 조회 68",
        "badge": "공개",
        "tone": "green",
    },
]
insurance["actions"][0]["value"] = "https://youtube.com/shorts/4u4s8xlsgj8"

instinct = by_id["instinct"]
instinct["stats"] = [
    {"label": "역할", "value": "에디터"},
    {"label": "검수 완료", "value": "#89~#106"},
    {"label": "업로드 예외", "value": "0건"},
    {"label": "기준", "value": "풀스크린 9:16"},
]
instinct["items"] = [
    {
        "title": "내보험사용법 경제용어 1일차 3편 2차 검수 PASS",
        "meta": "12/15 · 대본·자막·설명란·출처 기준 · 외부 저작물 미사용 · 공개 후 재생 이상 없음",
        "badge": "완료",
        "tone": "green",
    },
    {
        "title": "EP.365~394 30편 검수·공개",
        "meta": "12/15 · 0:10~0:12 · playabilityStatus OK 30건 · 예외 0건",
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
for i, qid in enumerate(["ep365-394", "ep335-364", "ep305-334", "ep245-304", "ep215-244", "ep185-214"]):
    if qid in existing:
        existing[qid]["priority"] = i + 3

data["queue"] = [
    {
        "id": "insurance-day1-3",
        "priority": 1,
        "title": "내보험사용법 경제용어 1일차 3편 공개 완료 (이슈 #106)",
        "kind": "쇼츠 · 경제용어",
        "channel": "내보험사용법",
        "stage": "공개 완료",
        "stage_key": "published",
        "progress": 100,
        "due": "2026-12-15T21:28:39+09:00",
        "due_label": "12/15 21:22~21:28 공개 · 재생 OK 3/3 · 채널 동영상 24개",
        "note": (
            "경제용어 #1~#3 · oEmbed 3건 200 · 채널 귀속(UCAYjPtRaz0WbFZKdq490V9A) · 제목 일치 · "
            "playabilityStatus OK 3/3 · 720×1280 실제 재생 · 길이 0:58 · 21:31 기준 조회 192·163·68 · "
            "저작권 제한 문구 없음 · 2일차(#4~#6)는 12/16 09:30"
        ),
        "owner": "윈터",
        "action_label": "공개 링크 문구 복사",
        "action_text": (
            "윈터, 내보험사용법 1일차 3편 공개 확인했습니다.\n"
            "· EP.1 기준금리 https://youtube.com/shorts/6Gm_IW6zeDk\n"
            "· EP.2 단리·복리 https://youtube.com/shorts/zpD3vgoivpo\n"
            "· EP.3 실질금리 https://youtube.com/shorts/4u4s8xlsgj8\n"
            "oEmbed 200·채널 귀속·제목 일치·playabilityStatus OK·실제 재생 확인, 이슈 #106에 기록했습니다."
        ),
    },
    {
        "id": "golf-45-user5",
        "priority": 2,
        "title": "골프카트 대표님 첨부 5편 공개 완료 (45차)",
        "kind": "쇼츠 · 산악 코스 생존법·바람 읽기",
        "channel": "골프카트",
        "stage": "공개 완료",
        "stage_key": "published",
        "progress": 100,
        "due": "2026-12-15T20:44:00+09:00",
        "due_label": "12/15 20:35~20:44 게시 · 채널 동영상 429개",
        "note": (
            "EP-U1~U5 · 산악 코스 생존법 ①②③ + 골퍼 3대 거짓말 + 맞바람 · oEmbed 5건 200 · "
            "playabilityStatus OK 5/5 · 원본 406×720 3편·720×1280 2편 · 스튜디오 알림 없음(저작권 문제 없음)"
        ),
        "owner": "윈터",
        "action_label": "공개 링크 문구 복사",
        "action_text": "윈터, 12/15 대표님 첨부 5편 공개 링크 목록 다시 보내 주세요.",
    },
] + [existing[qid] for qid in ["ep365-394", "ep335-364", "ep305-334", "ep245-304", "ep215-244", "ep185-214"] if qid in existing]

# ---------- upload plan ----------
data["upload_plan"] = {
    "title": "12/15 업로드 현황",
    "channel": "골프카트 + 내보험사용법",
    "steps": [
        {"time": "44차", "label": "골프카트 EP.365~394 30편 공개 (13:52~17:23)"},
        {"time": "45차", "label": "골프카트 대표님 첨부 5편 공개 (20:35~20:44)"},
        {"time": "내보험 1일차", "label": "경제용어 #1~#3 3편 공개 (21:22~21:28)"},
        {"time": "합계", "label": "12/15 공개 38편 (골프카트 35 + 내보험사용법 3) · 골프카트 누적 429편 · 대기 0편"},
    ],
    "note": (
        "골프카트 35편·내보험사용법 3편 oEmbed 200·채널 귀속·제목 일치·playabilityStatus OK 38/38 확인 · "
        "골프카트 채널 페이지 동영상 429개·구독자 56명(스튜디오 Shorts 약 431개) · 내보험사용법 채널 동영상 24개 · "
        "재생 불가·처리 정체 0편"
    ),
}

# ---------- shortcuts ----------
for sc in data["shortcuts"]:
    if sc["label"] == "골프카트":
        sc["sub"] = "최근 공개 (45차 첨부 5편)"
        sc["href"] = "https://youtube.com/shorts/DcROLIGmAVo"
    elif sc["label"] == "내보험사용법":
        sc["sub"] = "12/15 공개 3편"
        sc["href"] = "https://youtube.com/shorts/4u4s8xlsgj8"

data["notes"]["source"] = (
    "2026-12-15 21:35 KST 확인(골프카트 44차 EP.365~394 30편 13:52~17:23 + 대표님 첨부 5편 EP-U1~U5 20:35~20:44, "
    "채널 페이지 동영상 429개·구독자 56명·스튜디오 Shorts 약 431개 · 내보험사용법 경제용어 #1~#3 21:22~21:28, "
    "oEmbed 6건 200·채널 귀속·제목 일치, 공개 페이지 playabilityStatus OK·실제 재생·720×1280·lengthSeconds 58~59초 확인, "
    "내보험사용법 채널 동영상 24개·구독자 5명) 및 GitHub 이슈 #106 기준"
)

SOURCE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated", SOURCE, "version", data["version"], "entities", len(data["entities"]), "queue", len(data["queue"]))
