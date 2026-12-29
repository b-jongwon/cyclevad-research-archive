# CycleVAD — 산업 영상 이상탐지 종합설계·보잉코리아 산학협력

- 활동 ID: ACT-010
- 분류: 종합설계·산학협력 연구
- 기간: 2026-09-05 ~ 2026-12-18 (대화·공개 실험 기록)
- 상태: 개인/팀 연구 코드와 비교 평가·발표 준비 근거 확인
- 본인 역할·공동 작업: 팀원 원본 CycleVAD의 DINOv2/cycle tracker/조건부 외형 A/C/P는 팀 기반 연구. 본인 저장소 4개에서 초기 정상-only 비교, VLM 개선, 적응형 경보·정지 점수 비교 및 controlled ablation을 수행한 기록 확인. 발표 대본에 본인 참여 명시. 팀원별 기여 세부와 최종 제출 여부는 별도 확인.
- 기술 스택: Python, PyTorch, TorchVision, R3D-18 탐색, DINOv2/CLIP, PCA, DAE, GRU, VLM, IPAD, 정상-only FIT/TUNE/CAL/TEST, cycle θ, AUROC/AP/FPR/event 지표

## 문제와 프로젝트 목적

정상 반복 공정 영상으로 정상 기준을 학습해 외형·진행 흐름·정지 이상을 실시간 후보로 찾아내는 영상 이상탐지 연구. 이상 사례를 사전에 충분히 확보하기 어렵다는 조건.

## 의사결정과 작업 흐름

1. 09/05 R3D-18의 16프레임 특징과 정상 중심 거리 기준 검토. 09/10 IPAD 합성/실사 16공정 분할 및 신규 공정 정상 데이터 적응 계획 검토. 당시 수치는 예시였으며 실험 결과로 사용하지 않음.
2. 초기 정상-only 프로젝트에서 DINO global PCA, denoising AE, GRU/상태/EMA를 비교. 16장면 3seed 고도화 232개 head·628평가 행. 동일 고도화 조건의 평균 AUROC 64.91→73.09%(DAE+GRU+상태+EMA). 객체 경로는 실사 R4 78.39% vs 화면 78.24%지만 AP/recall 등 상충. 객체 모듈을 무조건 추가할 이유가 없음.
3. 10/06 직접 VLM 경로에서는 멘토 Full 65.06%, 시각 기준 69.59%. 이후 정상 자료 확대·DINO 패치 정상공간·재구성/예측·보수 phase·VLM 기존 관측 재사용. R01/R04 동일 관측 3seed 평균 개선 Full 80.88%, 객체+VLM process 81.70%, process 제거 81.67%, DINO 패치+재구성+예측+평활 82.63%. VLM의 독립적 기여는 입증되지 않아 제거 비교를 보존.
4. 팀 원본 CycleVAD로 이동한 배경: 리프트 중간 높이 프레임만으로 통과와 정지를 구분하기 어렵고, 단계 경계와 경과시간만으로 속도 차이를 설명하기 어려움. 연속 진행 위치 θ와 그 시점의 정상 외형 조건부 기준을 결합. 일반 외형 A, 조건부 외형 C, 진행 불일치 P로 효과를 분리.
5. 로컬 adaptive/stall 탐색: 영상마다 기본 score 수준 차이에 따른 오경보와 운동 부족 정지를 보완. 전체 16장면 동일 규칙에서 AUC 67.28→73.41%, AP 41.37→54.73%, FPR 10.12→8.58%, event coverage 43.24→84.21% 기록. 일부 장면 하락, 테스트 후 후보 선택 및 시작부 미래 참조가 있어 완전 온라인·독립 검증 주장 불가. AE/GRU 추가가 이 실험에서는 더 낫지 않아 제외.
6. 10/16 Controlled Ablation: 팀 원본 고정 commit과 R01~R04 동일 분할·특징/모델·보정/평가 규칙을 맞추고 3 seed×5 folds×4 scenes×3 experiments=180실험 단위, 추가 6구성 비교. baseline 지표 15,808건과 causal prefix/해시 검증. 적응형 임계값·정지 경보·정지 연속 score가 각기 어떤 지표에 영향을 주는지 분리.
7. 12/18 발표 자료 검토에서 실사 4공정 63개 영상, AP 일반 외형 68.34→조건부 72.46→진행 결합 73.44%(+5.10%p). 별도 경보 비교에서 정상 프레임 FPR 12.31→4.57%, 이벤트 35→32로 감소. 경보 기준의 절충을 함께 설명. 수치의 원 발표 파일과 실험 ID는 추가 대조 필요.

## 결과와 증빙 범위

정상-only 비교, 직접 VLM 실패/개선, 팀 원본과 본인 확장, 16장면 탐색·실사 4장면 통제 실험, 발표 스크립트까지 확보. AUROC/AP는 분류 정확도가 아니며 서로 다른 분할·조건끼리 퍼센트를 직접 합치지 않음.

## 노트북 정리 당시의 확인 과제

최종 PPT·논문·데모·제출/수상 증빙, 팀원별 구현 확인. 독립 새 공정/카메라 평가, 실시간 통제 검증 및 오경보 임계치 재현. 데스크톱 D:의 종합설계 폴더와 원자료 확인 필요.

## 코드·원본 기록

- 새 아카이브: [cyclevad-research-archive](https://github.com/b-jongwon/cyclevad-research-archive)
- [PigeonLabs/KNU_Capstone1_CycleVAD](https://github.com/PigeonLabs/KNU_Capstone1_CycleVAD) → `team-baseline/`, 기준 커밋 `7aa58ce893181599c4b5bd6f779fa2461ce3f103` (2026-10-12)
- [b-jongwon/ipad-normal-video-ad](https://github.com/b-jongwon/ipad-normal-video-ad) → `ipad-normal/`, 기준 커밋 `e2b6ffc84ab4d735c3bdec751482007e6297571d` (2026-10-06)
- [b-jongwon/ipad-vlm-process-ad](https://github.com/b-jongwon/ipad-vlm-process-ad) → `ipad-vlm/`, 기준 커밋 `cb6352401bc3a8d722ffbab2d3174d02c52e00a2` (2026-10-06)
- [b-jongwon/cyclevad-adaptive-stall-ad](https://github.com/b-jongwon/cyclevad-adaptive-stall-ad) → `adaptive-stall/`, 기준 커밋 `b4ed29e4c70a20210c685e01fe9d4addc6efed59` (2026-10-12)
- [b-jongwon/cyclevad-controlled-ablation](https://github.com/b-jongwon/cyclevad-controlled-ablation) → `controlled-ablation/`, 기준 커밋 `ae3b94a03db90669ad2e70e72bcac1850686d66c` (2026-10-16)


## 2026-12-29 · 추가 확인
종합설계 비교 기록. 프레임 AP는 일반 외형 68.34%, 위치 조건부 72.46%, 진행 결합 73.44%였다. 실제 영상 63개에 대한 결과다. 적응형 경보 비교는 별도 조건으로 정상 프레임 오경보율 12.31%→4.57%, 이벤트 탐지 35→32건을 함께 기록했다. 팀 성과와 개인 실험을 구분한다.


## 평가 대상 66개 중 63개를 지표에 사용한 이유

2026-12-29에 실제 장면 R01~R04의 시험 JPEG 개수와 대응 NPY 라벨 첫 번째 차원을 대조했다. 모든 장면의 영상 66개, 33,462프레임을 집계했다. R02의 12번은 806/805, 13번은 609/608, 14번은 497/498로 영상과 라벨 길이가 달랐다. 오류가 생긴 프레임의 정확한 위치를 특정하기 어려워 strict-v1은 해당 세 영상을 지표에서 제외한다. 1,912프레임을 빼면 63개 영상, 31,550프레임이 남는다.

[장면별 검사표](desktop/strict-v1.csv)는 영상 수와 길이의 대조 결과다. 데이터를 다시 학습하거나 모델의 점수를 새로 산출하지 않았다.

## 수치를 재사용할 때의 기준

| 실험 | 조건 | 결론 |
|---|---|---|
| E17 | C+P, seed 42, fold 0 | 두 프레임마다 갱신 시 AP 73.44%, 프레임마다 갱신 시 71.89% |
| E16 | 매 프레임, JPEG 속도 시험 | 87.36 FPS, 새 점수 지연 p95 12.77ms |
| E18C | 캐시 기반 B1→B3 | 정상 프레임 오경보율 12.31%→4.57%, 탐지 이벤트 35→32건 |
| E18D | 온라인 stride 2, B3 | 탐지 이벤트 33건 |

실시간 처리량과 정확도는 실행 조건을 함께 기록한다. 위치 조건부 외형을 비교하는 웹 데모와 연구의 진행 결합 모델은 보여주는 범위가 다르다. 팀 기준선과 개인 확장 실험의 경계는 SOURCES.json에서 확인할 수 있다.

[E16 속도](https://github.com/PigeonLabs/KNU_Capstone1_CycleVAD/blob/7aa58ce893181599c4b5bd6f779fa2461ce3f103/docs/STREAMING_RESULTS.md) · [E17 정확도](https://github.com/PigeonLabs/KNU_Capstone1_CycleVAD/blob/7aa58ce893181599c4b5bd6f779fa2461ce3f103/docs/ONLINE_ACCURACY_RESULTS.md) · [E18 경보](https://github.com/PigeonLabs/KNU_Capstone1_CycleVAD/blob/7aa58ce893181599c4b5bd6f779fa2461ce3f103/docs/E18_RESULTS.md)
