# 산업 영상 이상탐지 / CycleVAD 종합설계

개인 활동 정리를 위한 2026-12-28 코드 스냅샷입니다. 팀 프로젝트는 기존 출처 및 기여를 그대로 존중합니다.

[프로젝트 목적·개발 흐름·기술 선택·평가 근거](PROJECT_HISTORY.md)

## 원본 소스 및 기준 커밋

- `team-baseline/` — [PigeonLabs/KNU_Capstone1_CycleVAD](https://github.com/PigeonLabs/KNU_Capstone1_CycleVAD), `7aa58ce89318` (2026-10-12)
- `ipad-normal/` — [b-jongwon/ipad-normal-video-ad](https://github.com/b-jongwon/ipad-normal-video-ad), `e2b6ffc84ab4` (2026-10-06)
- `ipad-vlm/` — [b-jongwon/ipad-vlm-process-ad](https://github.com/b-jongwon/ipad-vlm-process-ad), `cb6352401bc3` (2026-10-06)
- `adaptive-stall/` — [b-jongwon/cyclevad-adaptive-stall-ad](https://github.com/b-jongwon/cyclevad-adaptive-stall-ad), `b4ed29e4c70a` (2026-10-12)
- `controlled-ablation/` — [b-jongwon/cyclevad-controlled-ablation](https://github.com/b-jongwon/cyclevad-controlled-ablation), `ae3b94a03db9` (2026-10-16)

## 이어서 작업하기

- 각 하위 폴더의 기존 README 및 소스/테스트를 먼저 확인합니다. `SOURCES.json`에 기준 저장소와 커밋이 있습니다.
- 원본 저장소 이력, 인증정보, 실제 사용자/건강 데이터, 데이터셋·모델 가중치, 오디오/영상, 빌드 캐시를 복제하지 않았습니다. 필요한 자료는 원래 사용 권한을 확인한 후 별도로 확보합니다.
- 기존 자동 배포 워크플로는 `archived-ci/`에 보관했습니다. 새 저장소 생성이나 push로 팀 서비스에 배포되지 않도록 했습니다.
- Jupyter 실행 출력·첨부 이미지는 제거하고 코드/마크다운 셀을 보존했습니다.
- 실제 구동 테스트는 이 아카이브 생성 시 새로 수행하지 않았습니다. 기존 문서에 있는 평가 결과와 검증 상태를 확인하세요.
- 새 PC에서 발견한 파일은 원래 출처 ID와 커밋을 대조하고 변경분을 별도 커밋으로 기록하세요.

## 사본 준비 결과

- adaptive-stall: excluded / research image/visual material excluded; use original source reference — 24개
- adaptive-stall: included / snapshot — 3068개
- controlled-ablation: excluded / binary, audio/video, dataset, credentials or build output — 480개
- controlled-ablation: excluded / large artifact; refer to original repository — 1개
- controlled-ablation: included / snapshot — 2418개
- ipad-normal: excluded / binary, audio/video, dataset, credentials or build output — 4개
- ipad-normal: excluded / research image/visual material excluded; use original source reference — 55개
- ipad-normal: included / snapshot — 327개
- ipad-vlm: excluded / research image/visual material excluded; use original source reference — 1개
- ipad-vlm: included / snapshot — 156개
- team-baseline: excluded / research image/visual material excluded; use original source reference — 28개
- team-baseline: included / snapshot — 3669개


## 2026-12-29 · 개발 기록 보완
[검증 결과와 보관 범위](DESKTOP.md) · [출처](DESKTOP_SOURCES.json)


## 검증에서 남긴 세 가지 질문

왜 영상 66개 중 63개를 집계했는가? 실시간 AP와 처리량을 한 조건으로 말할 수 있는가? 오경보를 줄이면 탐지 사건도 줄었는가? [원본 실험 문서와 집계표](DESKTOP.md)에서 확인할 수 있다.


[재검증 명령과 출력](desktop/README-check.md)
