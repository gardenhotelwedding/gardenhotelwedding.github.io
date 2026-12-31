# Thank You — Jaehoon & Jeongwon

2026.03.28 서울가든호텔 본식스냅 감사 갤러리.

- 사진 추가: 원본을 한 폴더에 모은 뒤 `python3 tools/build_photos.py <폴더>` → `photos/` 갱신
- 챕터 지정: `tools/build_photos.py`의 `CHAPTERS`
- 원본(`photos/full`)은 재압축 없이 위치정보 등 메타데이터만 제거해 올린다.
- 단체 사진(IMG_4887)은 `tools/blur_guests.py`로 하객을 흐린 뒤 넣는다. 원본은 비공개 저장소에만 둔다.
- 조회수: GoatCounter `mobile-thanks` (화면엔 표시 안 함). 숫자는 `curl -s "https://mobile-thanks.goatcounter.com/api/v0/stats/total?start=2026-12-30T00:00:00Z&end=<오늘>T23:59:59Z" -H "Content-Type: application/json"` 의 `total` — API 키는 세션 환경의 네트워크 비밀값으로만 둔다
- 날짜별 구분(처음 본 사람·다시 본 횟수·내 접속): `python3 tools/goatcounter_views.py`. 내 기기 표시는 사이트 주소 끝에 `#me`를 붙여 한 번 열면 그 브라우저에 기억된다(`#notme`로 해제)
