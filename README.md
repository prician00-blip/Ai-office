# APEX AI OFFICE

대표님의 팀 대시보드 — 대표 · 설윤 · 윈터의 제작/업로드 현황을 한 화면에 보여 주는 정적 웹앱입니다. GitHub Pages에 그대로 올릴 수 있습니다.

## 미리보기

```bash
cd ai-office
python3 -m http.server 8000
# http://localhost:8000
```

`index.html`을 파일로 바로 열어도 내장 스냅샷(`assets/js/fallback.js`)으로 화면이 뜹니다.

## 구성

```
ai-office/
├─ index.html                  화면 뼈대
├─ assets/
│  ├─ css/style.css            다크/라이트 테마, 반응형
│  ├─ js/app.js                렌더링·카운트다운·복사 동작
│  ├─ js/fallback.js           live-status.json에서 생성한 내장 스냅샷
│  └─ img/                     골프장 배경, 캐릭터, OG 이미지
├─ data/live-status.json       화면의 모든 데이터 (단일 소스)
├─ tools/build_fallback.py     JSON → fallback.js 변환
└─ .nojekyll                   GitHub Pages에서 assets 경로 그대로 서빙
```

## 실시간 GitHub 이슈 연동

`assets/js/app.js`는 페이지를 열 때, 상단 새로고침 버튼을 누를 때, 그리고 탭이 보이는 동안 3분마다
`api.github.com/repos/prician00-blip/Ai-office/issues?state=open`을 읽어 옵니다.

- 요약 카드의 **활성 이슈**(최근 24시간 갱신), 상태 알약의 **불러온 열린 이슈 검수·소재·공유** 수를 다시 계산합니다.
- 제작·업로드 큐 맨 위에 최근 갱신 이슈 8건을 `[검수요청]`·`[소재]`·`[공유]`·`[공지]`로 구분해 보여 주고, 카드를 누르면 해당 GitHub 이슈가 새 창에서 열립니다.
- 공개 API는 인증 없이 시간당 60회까지라 `ETag` 조건부 요청으로 호출 수를 줄였습니다.
- 403(요청 한도)·네트워크 오류가 나도 페이지는 그대로 뜨고, 저장된 스냅샷과 안내 문구로 대체합니다(3분 뒤 자동 재시도).

이슈는 닫지 않고 쌓는 운영이라 "불러온 열린 이슈" 수에는 지난 이슈도 포함됩니다(최신순 50건). 현재 진행 상황은 **최근 24시간 갱신** 값으로 봅니다.

## 데이터 갱신

1. `data/live-status.json`의 값(요약·제작 큐·결정·일정·`generated_at`)을 고칩니다.
2. `python3 ai-office/tools/build_fallback.py`를 실행합니다.
3. 커밋·푸시하면 페이지가 새 데이터를 읽습니다.

`generated_at`은 KST ISO 문자열(`2026-12-04T13:01:00+09:00`)로 적습니다. 일정은 두 종류를 지원합니다.

- 반복: `"type": "weekly"`, `"days": [1,2,3,4,5]` (1=월 … 5=금), `"time": "15:00"`
- 한 번: `"type": "once"`, `"at": "2026-12-04T17:05:00+09:00"`

한 번 일정이 지나면 카드에 **지난 일정 · 확인 필요**로 표시됩니다. 카운트다운과 시계는 모두 `Asia/Seoul` 기준으로 계산합니다.

## GitHub Pages 배포

```bash
cd ai-office
git init -b main
git add .
git commit -m "APEX AI OFFICE dashboard"
git remote add origin https://github.com/<사용자>/ai-office.git
git push -u origin main
```

GitHub 저장소 → **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main / (root)** 를 고르면
`https://<사용자>.github.io/ai-office/` 에서 열립니다.

`gh` CLI로 한 번에 하려면:

```bash
cd ai-office
git init -b main && git add . && git commit -m "APEX AI OFFICE dashboard"
gh repo create ai-office --public --source=. --remote=origin --push
gh api -X POST repos/{owner}/ai-office/pages -f "source[branch]=main" -f "source[path]=/"
```

> 무료 계정은 공개 저장소에서 Pages를 쓸 수 있습니다. 저장소가 공개되므로 아래 공개 원칙을 지켜 주세요.

## 검색 노출

`index.html`의 `<meta name="robots" content="noindex, nofollow" />` 때문에 검색엔진에는 잡히지 않고, 주소를 아는 사람만 열 수 있습니다. 공개 쇼케이스로 쓰려면 이 줄을 지우세요.

## 공개 원칙

이 페이지에는 공개 브랜드·채널·작업 상태만 담습니다. 전화번호, 이메일 원문, 주소, 계좌, 가족·개인 일정, 토큰·API 키는 넣지 않습니다. `data/live-status.json`도 배포되는 파일이므로 같은 기준을 적용합니다.

## 참고

- 캐릭터·배경 이미지는 `images` 명령으로 생성해 `assets/img/`에 저장했습니다.
- 버튼의 승인/결정 동작은 **문구 복사**까지입니다. 실제 전송은 Pickle 채팅에서 합니다. 정적 Pages만으로는 메시지를 보낼 수 없습니다.
- GitHub 이슈 목록은 공개 API에서 읽기만 하며, 이 페이지에서 이슈를 쓰거나 바꾸지 않습니다.
- 안유진(`instinct`)는 협업 파트너 슬롯입니다. Pickle 계정 연결인지 외부 AI 연동인지 정해지면 `entities`에 캐릭터와 대화 창을 추가합니다.
- 미연(`miyeon`)은 인턴 슬롯입니다. 리서치 정리·초안 보조를 맡고, 교육을 마치면 실제 작업을 받습니다. 캐릭터 이미지는 `assets/img/char-miyeon.webp`입니다.
