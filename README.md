# 인테리어더스 · 홈페이지 시안 (interiorthus-sample)

- 배포 주소: https://kopajbw-max.github.io/interiorthus-sample/
- 대외 표기: 으노 스튜디오 (실명 없음)
- 대상: 서울 송파·성동·동대문 · 아파트 리모델링

## 업체 확인 정보 (공개 출처)

| 항목 | 내용 |
|---|---|
| 카카오톡 채널 | https://pf.kakao.com/_hSvxdK (공식 채널, 친구 844 · 카테고리 인테리어/건축) |
| 블로그 | https://blog.naver.com/interiorthus (이웃 2,153 · 홈페이지 없음, 채널 '웹사이트' = 블로그) |
| 연락처·기타 | 전화 010-4823-4857 · 이메일 interiorthus@naver.com · 주소 서울특별시 송파구 동남로11길 9 1층 · 대표 이소장(홍대 미대 출신) |
| 최근 활동 | 블로그 최신 2026.11.25 「행당한진타운 인테리어, 성동구 32평 구축 아파트 이렇게 바뀜」 · 채널 공지 「2027년 2월 공사일정 마감안내」(3월 공사분부터 상담 가능), 「12월, 1월 공사일정 마감안내」 |

## 시안 구성

- 첫 화면(Above the fold): 라벨 1개 + 2줄 제목 + 1~2줄 설명 + CTA 버튼 2개(견적 요청서 쓰기 / 카카오톡 상담) + 기울기 0° 실사 사진 1장 (데스크톱 1280×900 · 모바일 390×844 모두 스크롤 없이)
- 본문: 시공 사례 4건 + 진행 방식 5단계
- 견적 요청서: 칩 선택·입력 → 실시간 미리보기 → [견적 요청서 정리하기] → 모달 [카카오톡 채널 열기] [문자로 보내기 sms:…] [내용 복사] [전화로 문의]
- 모든 전화번호는 휴대폰(010)이라 문자 앱으로 바로 전달됩니다. (유선번호만 있는 경우 안내 문구를 넣는 규칙은 해당 없음)

## 디자인 토큰

- 색: 흰색 #FFFFFF · 웜 그레이 #F4F2EE · 잉크 #1E2226 · 보조 #55595E · 선 #E4E0D8/#CFC8BC · 포인트 브론즈 #7A5230 (진함 #5E3E22 · 옅은 면 #F3ECE3)
- 글자: 제목 Gowun Batang 700(바탕체) / 본문 Pretendard 400·500·700 · 로컬 woff2 서브셋, 외부 요청 0
- 사진: 인테리어더스 네이버 블로그 원문 사진(실사, 기울기 0°, 자체 워터마크 유지). 행당한진타운 32평 · 거여쌍용2차 38평 · 가락한신 30평 · 답십리 래미안위브
- 사례: 행당한진타운 32평(성동구, 2026.11 마감) / 거여쌍용2차 38평(송파구, 2006년 준공, 5주) / 가락한신 30평(송파구, 1993년 준공, 5주) / 답십리 래미안위브 33평
- 금지 규칙 준수: 장식·손글씨 폰트 없음, 모눈종이·기울어진 사진·테이프·점선 스티커·일러스트 없음, 그림자 없음, 반경 2~3등급.

## 검수 결과 (로컬 http 서버 + Playwright)

- `scrollWidth == innerWidth`: 320 / 360 / 390 / 430 / 768 / 900 / 1024 / 1280px 모두 OK
- above-the-fold (모바일 390×844 · 데스크톱 1280×900): h1 2줄, 라벨·설명·CTA 2개·사진 모두 화면 안 OK
- 외부 요청 0건, 콘솔 오류 0건
- 로컬 woff2 로드 확인
- 빈 제출 시 필수 항목 오류 메시지 표시, 정상 입력 시 미리보기·모달·sms 링크·복사 동작 확인
- 스크린샷: `screens/mobile-top.png`, `screens/mobile-full.png`, `screens/desktop-top.png`, `screens/desktop-full.png`, `screens/mobile-modal.png`, `screens/live-desktop-top.png`, `screens/live-mobile-top.png`

## 파일

- `index.html` (단일 페이지, CSS·JS 인라인)
- `img/` 실사 사진 + `img/og.jpg` (1200×630)
- `fonts/` 서브셋 woff2
- `.build/ttf/` 원본 폰트, `.build/build_fonts.py` 폰트 서브셋, `.build/make_og.py` OG 생성
- `screenshot.py` Playwright 검수·캡처
- `outreach-dm.md` 발송용 멘트 시안 A·B·C (수정 전 상태)

## 다시 빌드

```bash
python3 .build/build_fonts.py   # index.html 문자 기준 woff2 서브셋
python3 .build/make_og.py       # img/og.jpg
python3 screenshot.py           # overflow·fold·폼·모달 검사 + screens/ 캡처
```
