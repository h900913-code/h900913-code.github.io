# WORKLOG

---

## 2026-12-24 - 실적·이력 최신화

- `cv.json`을 최신 CV와 맞춤: 학술지 논문 3편 · 발표 12건 · 연구보고서 · 채택된 발표(`forthcoming`) · 학회·연구모임 활동(`service`) · 학력·경력·장학·수상·과제 표기
- 첫 화면의 편수·건수와 「최근 실적」은 이제 `cv.json`에서 자동으로 나온다(손으로 적지 않는다)
- 공개용 CV PDF(국문·영문)를 `tools/build_cv_pdf.py`가 `cv.json`에서 만들어 `src/assets/cv/`에 넣는다
- 배포 워크플로를 Node 24용 액션 판으로 올림

---

## 2026-07-23 (7일차 - cv.json SSoT 통합 + 제출용 PDF CV 생성)

### 작업 목표

- 실적 최신화와 함께, 제출용 PDF로 바로 쓸 수 있는 CV를 만들고 싶다는 요청에서 시작
- 확인 결과 `cv.json`은 실적(논문·발표·수상 등)만 담고 있었고, 홈페이지(`publications.md`/`projects.md`/`index.md`)는 모두 HTML로 하드코딩되어 있어 "한 곳만 고치면 양쪽 다 반영"이 안 되는 상태였음 → SSoT를 실제로 통합

### 수행 내용

- `cv.json`에 `profile`·`education`·`experience`·`languages`·`skills`, 그리고 각 논문·프로젝트의 홈페이지용 요약문(`takeaway`/`desc`)을 추가해 이력·요약까지 포함하는 완전한 단일 정본으로 확장
- `eleventy.config.js`에 `cvDate`/`mdBold`/`rtrimDot`/`byRole`/`sortByDateDesc` 필터를 추가하고, `publications.md`·`projects.md`(한/영)와 `index.md`의 학력·경력 타임라인을 `cv.json` 루프 렌더로 전환(하드코딩 제거)
- `tools/build_cv_pdf.py` 신규 작성 — `cv.json` → 문서형 학술 CV HTML(한/영) → Chrome headless로 A4 PDF 렌더(`exports/Park_Jeonghyeon_CV_ko.pdf`, `_en.pdf`). 기존 `export_cv.py`(md·BibTeX 생성)와 별개 도구
- 로컬 빌드(Playwright 번들 node)와 스크린샷으로 항목 수·날짜·저자표기·markdown 깨짐 여부를 실제 검증
- 사용자 피드백 반영: 학위 상태에서 "(학위논문 작성 중)" 제거, 연구관심에서 "남북 환경 협력"·"에너지 정책" 제거, 논문·발표 저자명 볼드 해제(제목만 볼드로 가독성 개선), 장학 항목의 기관명 축약(New York 제거로 한 줄 정리), 연구 프로젝트 항목을 경력과 동일한 틀(제목+우측 기간 / 기관)로 재구성해 두 줄일 때의 가독성 문제 해소, PDF 헤더 연락처에서 GitHub·홈페이지 주소 제거(이메일만 유지)

### 검증 및 다음

- Eleventy 로컬 빌드 정상(13 파일, 에러 0), 국·영문 PDF 각 3쪽 정상 생성
- 이번 변경은 로컬 커밋까지만 — 홈페이지 저장소가 public이라 push(=GitHub Pages 자동 배포)는 별도 승인 필요
- 다음: 배포 여부 결정, `src/ko|en/contact.md` 등 나머지 페이지에 남아 있는 "남북 환경 협력" 문구 정리 여부 확인

---

## 2026-03-20 (6일차 - 논문/발표 링크 및 문서 정리)
### 작업 목표

- 이중 언어 publications 페이지에 공식 DOI/Proceedings 링크를 연결하여 "논문·발표 → 원문" 흐름을 완성
- 최근 멀티 에이전트 조사 결과와 디자인/타이포 변화를 `README.md`/`DESIGN_NOTES.md`에 반영
- 린터/빌드(`npm.cmd run build`)를 확인한 뒤 로그와 배포 상태를 정리

### 수행 내용

- DOI 3건, 학회 논문 1건에 공식 DOI/저널 링크를, 발표 8건에 공식 Proceedings/프로그램/뉴스레터 링크를 한영 페이지에 추가하고 `pub-link` 버튼 스타일을 만들었습니다.
- 2024·2025 한국환경사회학회 발표는 공식 DBpia Proceedings 항목을 대응시켜 `Proceedings` 링크를 붙였고, Urban Transitions 2022·한국기후변화학회 2021 등은 공식 PDF/프로그램을 연결했습니다.
- 멀티 에이전트로 유명 개인 홈페이지 사례(예: Seth Godin, Maggie Appleton) 조사를 통해 랜딩 타이포/구조를 정리했고, `DESIGN_NOTES.md`와 README에 요약을 남겼습니다.
- 문서 갱신 중에도 `npm.cmd run build`는 통과했고, 커밋 `3a01c27`, `49f0256` 이후 `main`에서 GitHub Actions 배포를 유지 중입니다.

### 검증 및 다음

- `npm.cmd run build` 정상, GitHub Actions 배포 흐름 유지
- 추가 링크로 누락된 발표(한국환경사회학회 2025 등)의 공식 표기/제목 변화를 검토하고 필요 시 문서에 후속 기록 예정


## 2026-03-19 (5차) - 배포 상태 점검 및 문서 최신화

### 이번 세션에서 한 작업

- 현재 저장소 상태 재확인
- `README.md`, `WORKLOG.md`를 실제 상태 기준으로 다시 정리
- 지금까지 한 작업과 다음에 해야 할 작업을 문서화
- 배포 이슈를 문서에 명시

### 확인 결과

- 로컬 빌드 정상
- GitHub 저장소 `h900913-code/h900913-code.github.io` 존재
- 원격 `main` 브랜치 push 완료 상태
- `.github/workflows/deploy.yml` 원격 반영 완료
- 사이트 접속은 아직 안 됨
  - 증상: `DNS_PROBE_FINISHED_NXDOMAIN`

### 현재 판단

코드 문제보다는 배포 설정 또는 GitHub Pages 프로비저닝 문제일 가능성이 큼.

가능성:

- `Settings > Pages > Source`가 `GitHub Actions`로 설정되지 않음
- GitHub Actions workflow가 아직 실행되지 않음
- GitHub Pages 도메인 반영이 아직 안 끝남

### 다음에 바로 해야 할 일

1. GitHub 저장소 `Settings > Pages`에서 Source를 `GitHub Actions`로 확인
2. `Actions` 탭에서 `Build and Deploy to GitHub Pages` 실행 여부 확인
3. 실행 이력이 없으면 workflow 수동 실행 또는 새 커밋으로 재트리거
4. 이후 `https://h900913-code.github.io` 접속 재확인

---

## 2026-03-19 (4차) - 배포 완료 및 마감 작업

### 이번 세션에서 한 작업

- GitHub 계정 `h900913-code` 확인
- `h900913-code.github.io` 저장소 생성
- 로컬 저장소를 `origin`에 연결하고 `main` 브랜치 첫 push 완료
- 연락처 페이지에 GitHub 프로필 링크 추가
- 프로필 사진 `src/assets/images/profile.jpg` 반영
- favicon 추가 (`src/assets/favicon.svg`)
- 공통 SEO 메타태그 추가
  - description
  - canonical
  - Open Graph
  - Twitter card
  - hreflang
- 불필요한 placeholder / TODO 스타일 정리
- README와 WORKLOG 갱신

### 완료 항목

- 사이트 구축 완료
- 콘텐츠 반영 완료
- GitHub 저장소 생성 완료
- GitHub push 완료
- 프로필 사진 반영 완료
- GitHub 링크 반영 완료
- favicon 추가 완료
- 기본 SEO 메타태그 추가 완료

### 후속 후보 작업

- Google Scholar / ORCID / LinkedIn / ResearchGate 링크 추가
- 페이지별 `pageDescription` 세분화
- sitemap 또는 robots.txt 확장 검토

---

## 2026-03-18 (3차) - GitHub 배포 준비 및 세션 정리

### 이번 세션에서 한 작업

- GitHub Pages 배포 방식 결정
- `.github/workflows/deploy.yml` 생성
- git 초기화 및 최초 커밋 완료
- GitHub 계정과 배포 목표 URL 정리

### 당시 상태

- 사이트 구조 완성
- 콘텐츠 완성
- GitHub Actions 워크플로우 작성 완료
- 로컬 git 저장소 구성 완료
- 원격 저장소 생성 및 push는 다음 세션으로 이월

---

## 2026-03-17 (2차) - 노션 데이터 반영 및 콘텐츠 완성

### 이번 세션에서 한 작업

- Notion 데이터를 바탕으로 한국어/영어 콘텐츠 반영
- 소개, 연구 관심사, 연구성과, 프로젝트, 연락처 페이지 완성
- placeholder를 실제 정보로 교체

### 결정 사항

- 전화번호는 개인정보 보호를 위해 사이트에서 제외
- 주소는 서울대학교 일반 주소로 표기
- 참고인 섹션은 보류

---

## 2026-03-17 (1차) - 초기 프로젝트 구축

### 이번 세션에서 한 작업

- Eleventy 기반 정적 사이트 구조 설계 및 구현
- 한국어/영어 이중언어 구조 구성
- 루트에서 `/ko/`로 리다이렉트 설정
- 상단 언어 전환 UI와 반응형 레이아웃 구현
- 5개 핵심 섹션 페이지 생성

### 결정 사항

- 기술 스택: Eleventy + Nunjucks + Markdown + 순수 CSS
- 다국어 방식: URL 기반 디렉터리 구조
- 콘텐츠 관리: Markdown 직접 편집
