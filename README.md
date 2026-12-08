# Design Reference Studio

**포스터와 UI·UX의 실제 레퍼런스를 찾고, 필요한 요소를 골라 디자인 초안에 적용하는 Codex 스킬입니다.**

서비스 설명이나 원하는 분위기를 입력하면 이미지와 출처가 있는 레퍼런스를 제안합니다. 요청하면 적용 계획, 이미지 초안, 부분 수정까지 이어갑니다. 포스터에서는 주제와 한글 타이포를, UI·UX에서는 사용자가 하려는 일과 화면의 동작을 먼저 봅니다.

현재 스킬 버전은 **v0.8.0**, 호출명은 **`$design-reference-studio`**입니다. README는 `main` 기준으로 관리합니다.

[빠른 시작](#quick-start) · [포스터 예시](#poster-example) · [추천 모델](#recommended-model) · [작동 방식](#workflow) · [설치 방법](#installation) · [문제 해결](#troubleshooting) · [최신 릴리스](https://github.com/gunU01/design-reference-studio/releases/latest)

<a id="quick-start"></a>
## 빠른 시작

Codex에 다음 요청을 붙여 넣으세요.

```text
$skill-installer
https://github.com/gunU01/design-reference-studio/tree/main/plugins/design-reference-studio/skills/design-reference-studio
에 있는 design-reference-studio 스킬을 설치해줘.
이미 설치되어 있으면 현재 파일과 버전을 비교하고 내 수정 사항을 보존해줘.
```

설치 후 새 대화에서 실행합니다.

```text
$design-reference-studio
```

원하는 분야가 명확하지 않으면 **포스터 / UI·UX** 선택을 묻습니다. 요청에 분야가 이미 들어 있으면 바로 진행합니다. 목록에 나타나지 않으면 새 대화를 열거나 Codex를 다시 시작하세요.

<a id="poster-example"></a>
## 포스터 예시 — 막차가 지난 자리

<img src="docs/images/last-bus-poster.jpg" width="400" alt="찢긴 종이에 손글씨 제목이 있고, 그 아래에 비가 그친 밤의 빈 버스 정류장과 골목이 보이는 세로 포스터">

**요청 요약**

```text
$design-reference-studio
첨부한 포스터의 느낌을 참고해서 독립영화 상영회 포스터를 만들어줘.
비가 그친 여름밤, 도로 건너편에서 본 빈 정류장이 주제야.
짙은 청록과 젖은 아스팔트의 회색을 쓰고, 문구는 “막차가 지난 자리”만 넣어줘.
```

첨부한 기준 포스터를 ImageGen에 전달했습니다. 손글씨가 놓인 종이와 아래 풍경이 맞닿는 구성을 가져와, 찢긴 승차권 아래로 여름밤의 골목과 정류장이 이어지게 했습니다. [기준작 《윤희에게》 포스터 출처](https://magazine.beattitude.kr/visual-portfolio/parksiiyoung/#:~:text=윤희에게)

<a id="capabilities"></a>
## 할 수 있는 일

| 작업 | 결과 |
| --- | --- |
| 포스터 레퍼런스 탐색 | 주제, 구도, 색, 타이포, 재질 표현을 참고할 실제 작업 |
| UI·UX 레퍼런스 탐색 | 사용자 과업, 화면 구조, 상호작용 패턴을 참고할 실제 화면과 자료 |
| 디자인 적용 계획 | 레퍼런스의 어떤 요소를 어느 위치에 어떤 목적으로 사용할지 정리 |
| 이미지 초안 | 사용자가 요청하고 이미지 도구를 사용할 수 있을 때 생성 |
| 부분 수정 | 변경할 요소와 보존할 요소를 나눠 기존 이미지를 편집 |
| 시각 검수 | 실제 보이는 문제와 근거를 확인하고 최소 수정 방향 제안 |
| AI용 브리프 내보내기 | 요구 조건, 선택한 레퍼런스와 출처를 Markdown/JSON으로 정리 |
| 전문 출력 연결 | 요청에 맞춰 사용할 수 있는 브라우저·Figma·구현 도구 경로로 연결 |

일반 레퍼런스 결과는 **이미지 + 짧은 제목/ID + 출처 링크**입니다. 기본값은 3개이며 맞는 자료가 적으면 적게 제시합니다. 상세한 추천 이유나 평가표는 요청할 때 설명합니다.

이 저장소에는 검색 서버, 이미지 생성 모델, 크롤러가 포함되어 있지 않습니다. Codex가 사용할 수 있는 도구를 스킬 지침에 따라 활용합니다. 스킬 설치만으로 검색·생성 도구나 유료 서비스 권한이 생기지는 않습니다.

<a id="recommended-model"></a>
## 추천 모델

**기본 추천은 GPT-6.2 Sol, 추론 수준은 Medium입니다.** 레퍼런스 탐색부터 여러 자료의 비교, 적용 계획, 일반적인 수정까지 이 설정으로 시작하세요.

| 작업 | 추천 설정 | 선택 기준 |
| --- | --- | --- |
| 일반 탐색·적용 계획·부분 수정 | **GPT-6.2 Sol · Medium** | 여러 출처를 다루는 일상 작업과 계획에 맞는 기본값 |
| 복잡한 UI 과업·충돌하는 조건·깊은 비평 | GPT-6.2 Astra · High | 판단할 조건과 단계가 많을 때 선택적으로 사용 |
| 범위가 명확한 짧은 후속 수정 | GPT-6.2 Sol · Low | 기존 조건을 유지하는 작은 수정에서 대기와 추론량을 줄이는 출발점 |

OpenAI는 Codex의 일반 작업에 Sol을, 복잡한 프로젝트에는 Astra를 권장합니다. 이 스킬은 그 안내와 작업 범위를 고려해 위 설정을 추천합니다. 특정 설정의 우수성을 이 스킬로 비교 측정한 결과는 아닙니다. Sol은 Standard 속도 기준으로 Astra보다 토큰당 크레딧 소모가 적다고 안내되어 있지만, 전체 사용량은 입력 이미지·검색 결과·대화 길이·생성 횟수에 따라 달라집니다. 실제 절감률은 보장하지 않습니다.

Codex 앱의 모델 선택 메뉴에서 모델과 추론 수준을 고르세요. CLI에서는 `/model`에서 바꿀 수 있습니다. 이 스킬이 계정이나 전역 설정을 자동으로 바꾸지는 않습니다. 모델 제공 여부와 선택 가능한 수준은 플랜·클라이언트·워크스페이스 정책에 따릅니다.

**이미지 생성은 별도입니다.** Sol이나 Astra를 선택했다는 사실만으로 이미지 생성 도구가 활성화되지는 않습니다. 실제 포스터 생성·편집에는 실행 환경이 제공하는 이미지 도구를 사용하며, 이 스킬은 그 도구 내부의 이미지 모델을 고정하지 않습니다.

확인일: 2026-12-08. 근거: [Codex 모델 안내](https://learn.chatgpt.com/docs/models?surface=cli), [OpenAI 모델 선택 가이드](https://developers.openai.com/api/docs/guides/model-selection).

<a id="requirements"></a>
## 필요한 환경

| 기능 | 필요 조건 | 사용할 수 없을 때 |
| --- | --- | --- |
| 실제 레퍼런스 탐색 | Codex의 웹 검색과 페이지·이미지 확인 도구 | 한계를 알리고 검색 단서나 출처 링크로 안내 |
| 채팅 이미지 표시 | 실행 환경이 지원하는 이미지 출력 방식 | 지원되는 미리보기 등을 시도하고, 실패하면 링크로 안내 |
| 이미지 생성·편집 | 사용 가능한 이미지 생성 도구 | 적용 계획과 프롬프트 전달 |
| JSON 정합성 검사 | Python 3.9 이상 | 해당 검사 도구 실행에 Python 필요 |
| UI 지침 로컬 검색 | Python과 별도로 설치된 UI UX Pro Max | 기본 레퍼런스 탐색 계속 진행 |
| 실제 UI 동작 확인 | 접근 가능한 대상과 허용된 브라우저 도구 | 문서 근거와 미확인 동작을 구분 |
| 편집 가능한 Figma 화면 | 관련 Figma 도구와 파일 접근 권한 | 필요한 환경을 확인하고 가능한 대안 안내 |

Python 스크립트는 표준 라이브러리만 사용합니다. 이 패키지 자체에는 `OPENAI_API_KEY`가 필요하지 않습니다. 실제 검색·이미지 도구의 인증, 요금, 사용 한도는 실행 환경에 따릅니다. Pinterest는 로그인이나 접근 제한이 있을 수 있습니다.

<a id="installation"></a>
## 설치 방법

개인 스킬 설치와 플러그인 설치 중 **한 가지 방식**을 사용하세요. 중복 설치하면 서로 다른 버전이 함께 발견될 수 있습니다.

### 1. Codex에 설치 요청하기

가장 간단한 방법은 [빠른 시작](#quick-start)의 `$skill-installer` 요청문을 사용하는 것입니다. 저장소 전체가 아니라 다음 스킬 폴더를 설치합니다.

```text
plugins/design-reference-studio/skills/design-reference-studio
```

`SKILL.md`만 복사하지 말고 `references`, `scripts`, `tests`, `agents`를 포함한 폴더 전체를 설치하세요. 설치 위치는 클라이언트와 설정에 따라 달라집니다. 기존 환경에서는 `$CODEX_HOME/skills` 또는 `~/.codex/skills`를 사용할 수 있으며, 다른 스킬 루트를 쓰는 환경은 Codex가 확인하도록 요청하세요.

### 2. 릴리스 ZIP으로 설치하기

1. [최신 릴리스](https://github.com/gunU01/design-reference-studio/releases/latest)의 공유 ZIP을 내려받습니다.
2. 압축을 해제하고 Codex에 해당 폴더 경로를 알려줍니다.
3. 다음과 같이 요청합니다.

```text
압축을 푼 폴더의 plugins/design-reference-studio/skills/design-reference-studio를
내 Codex 개인 스킬로 설치해줘.
기존 설치가 있다면 버전과 파일을 비교하고 수정 사항을 백업해줘.
```

릴리스 ZIP은 해당 버전의 스냅샷입니다. README와 설치 안내의 최신 내용은 이 저장소의 `main`에서 확인할 수 있습니다.

### 3. Codex CLI 플러그인으로 설치하기

플러그인을 지원하는 Codex CLI에서는 이 저장소를 마켓플레이스로 등록할 수 있습니다.

```bash
codex plugin marketplace add gunU01/design-reference-studio
codex plugin add design-reference-studio@design-reference-studio-community
codex plugin list
```

명령 형식은 작성 시점의 로컬 CLI 도움말로 확인했습니다. 모든 클라이언트·관리 정책에서 설치를 시험한 것은 아닙니다. `plugin` 명령이 없으면 개인 스킬 설치 방식을 사용하거나 해당 클라이언트의 안내를 확인하세요.

저장소에는 `.agents/plugins/marketplace.json`과 `plugins/design-reference-studio/plugin.json`이 포함되어 있습니다. 이 구조를 갖췄다는 사실이 공식 플러그인 디렉터리 등록을 의미하지는 않습니다.

### 이전 이름에서 이전하기

이 스킬의 이전 이름은 `design-reference-finder`입니다. 현재 호출명은 `$design-reference-studio`입니다.

```text
기존 design-reference-finder와 새 design-reference-studio를 비교해줘.
기존 수정 사항을 백업하고 필요한 변경을 보존한 뒤 새 이름으로 이전해줘.
두 이름의 스킬을 중복 설치하지는 마.
```

업데이트할 때도 기존 파일을 먼저 비교하세요. 설치 도구가 이미 존재하는 폴더를 거부하면 폴더를 곧바로 삭제하지 말고 Codex에 비교·백업·이전을 요청하세요.

<a id="workflow"></a>
## 작동 방식

```mermaid
flowchart TD
    A[사용자 요청] --> B{분야가 명확한가?}
    B -->|아니오| C[포스터 / UI·UX 선택 질문]
    B -->|예| D[조건 정리]
    C --> D
    D --> E[선택한 분야의 지침]
    E --> F[검색 · 출처 열람 · 이미지 확인]
    F --> G[기본 3개 레퍼런스]
    G --> H{요청한 다음 작업}
    H -->|레퍼런스만| I[전달]
    H -->|적용·초안| J[참고 요소와 적용 위치]
    J --> K[요청 시 생성·편집]
    K --> L[같은 조건으로 검수]
    L -->|중요한 실패| M[기본 1회 교정·재검수]
    M --> I
    L -->|충족 또는 한계 명시| I
    H -->|내보내기| N[출력 계약 검사]
    N --> I
```

### 조건과 수정 범위

포스터 초안은 기준작 한 장으로 제목, 장면, 배경의 관계를 먼저 정합니다. 사용자가 방향을 지정한 이미지가 있으면 우선 사용하고, 부족한 조건에만 보조 자료를 최대 두 장 추가합니다. 이미지 도구가 지원하면 기준작을 직접 전달하고, 지원하지 않으면 관찰한 구성을 글로 전달했다는 점을 알립니다. 완성 후 기준작과 초안을 비슷한 크기로 비교해 어떤 구성이 실제로 반영됐는지 확인합니다.

| 구분 | 의미 |
| --- | --- |
| `mode`, `goal` | 포스터/UI·UX 선택과 작업 목표 |
| `must` | 핵심 주제·과업과 반드시 유지할 조건 |
| `flexible` | 구도·빛 등 조정할 수 있는 조건 |
| `avoid` | 제외할 요소 |
| `change`, `preserve`, `allowed` | 편집할 부분, 보존할 부분, 허용할 최소 변화 |

검수에서는 같은 조건을 `met`, `failed`, `unknown`으로 확인합니다. 이미지에서 보이지 않거나 도구로 검증하지 못한 내용을 통과 처리하지 않습니다. 이 상태는 기본적으로 대화 안에 유지하며 별도 DB에 자동 저장하지 않습니다.

### 토큰과 작업량

- 선택한 분야와 현재 단계에 필요한 지침만 읽습니다.
- 기본 탐색은 검색어 최대 2개, 후보 최대 6개로 시작해 적합한 3개를 찾습니다.
- 핵심 조건이 부족하면 검색어 최대 2개의 추가 탐색을 한 번 허용합니다.
- 초안은 요청할 때 한 장 생성하고 핵심 실패에 대한 자동 교정은 기본 한 번입니다.
- 부분 수정에서는 기존 이미지와 레퍼런스를 재사용합니다.

사용자가 요청한 범위가 우선입니다. 이 수치는 작업 지침이며 전체 Codex의 토큰·호출량을 코드로 차단하는 제한기는 아닙니다. 실제 비용이나 토큰 절감률은 측정하지 않았습니다.

<a id="integrations"></a>
## 선택형 보완 기능

| 기능 | 언제 사용하나 | 포함 범위 |
| --- | --- | --- |
| 포스터 구성 | 포스터 적용·초안 요청 | 기준작 선택, 제목과 배경의 배치, 이미지 입력과 비교 검수 |
| 경량 시각 비평 | 초안·편집 결과 확인 또는 명시적 비평 요청 | 문제 최대 3개와 근거·최소 수정 행동 |
| UI UX Pro Max 검색 연결 | UI 과업이나 패턴에 지침이 필요할 때 | 설치된 검색 도구 호출 어댑터 |
| 브라우저 확인 | 실제 UI 동작 근거가 필요할 때 | 호스트가 허용하는 도구의 실행 경로 안내 |
| Figma 전문 출력 | 편집 가능한 화면을 요청할 때 | 사용할 수 있는 Figma 스킬·도구 연결 안내 |

Impeccable, UI UX Pro Max, canvas-design 등의 접근을 검토해 필요한 기준을 자체 모듈로 재구성했습니다. 외부 스킬 전체를 병합한 것은 아니며 외부 원문, 데이터셋, 바이너리, 폰트는 포함하지 않습니다. [검토 원본과 커밋](plugins/design-reference-studio/skills/design-reference-studio/references/integration-sources.md)을 확인할 수 있습니다.

Impeccable의 전체 critique·detector, 자동 접근성 인증, 한글 조판 자동화를 실행한다고 표현하지 않습니다. Figma 스킬은 별도 약관과 의존성이 적용되므로 이 패키지에 복사해 넣지 않았습니다.

### UI UX Pro Max 검색 연결

이 기능은 [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)가 이미 설치되어 있을 때만 작동합니다. 별도 설치는 해당 프로젝트의 Codex 안내를 따르세요. 미설치 상태에서도 이 스킬의 일반 탐색은 사용할 수 있습니다.

저장소 루트에서 다음과 같이 연결을 확인할 수 있습니다.

```bash
python3 plugins/design-reference-studio/skills/design-reference-studio/scripts/lookup_ui_guidance.py \
  "<query>" --domain ux
```

다른 위치에 설치했다면 실제 경로를 명시합니다.

```bash
python3 plugins/design-reference-studio/skills/design-reference-studio/scripts/lookup_ui_guidance.py \
  "<query>" --domain ux \
  --skill-dir /absolute/path/to/ui-ux-pro-max
```

`<query>`를 확인할 UI 과업이나 문제로 바꿔 실행하세요. 지원 도메인은 `ux`, `product`, `style`, `color`, `typography`입니다. 검색 결과는 최대 3개이며 출력 일부가 축약될 수 있습니다. 어댑터는 알려진 프로젝트·사용자 스킬 경로를 확인합니다. 전체 DB를 모델 컨텍스트에 넣거나 디자인 시스템을 생성·저장하지 않습니다.

| 반환 상태 | 의미와 처리 |
| --- | --- |
| `ok` | 결과를 과업·플랫폼과 비교한 뒤 사용 |
| `empty` | 필요하면 더 좁힌 검색 한 번 후 일반 탐색으로 진행 |
| `unavailable` | 의존성 미설치 등. 일반 탐색 계속 진행 |
| `error` | 시간 초과·실행 실패·형식 오류 등. 일반 탐색 계속 진행 |
| `truncated: true` | 일부 결과가 축약됨. 보이지 않는 지침은 추정하지 않음 |

선택형 조회는 오류 상태를 JSON으로 반환하며 일반 작업을 막지 않도록 종료 코드 0을 사용합니다. 호출자는 종료 코드뿐 아니라 `status`를 읽어야 합니다. 잘못된 CLI 인자는 argparse 오류로 종료할 수 있습니다. 로컬 지침 결과를 실제 제품 이미지나 검증된 사용성으로 기록하지 않습니다.

<a id="limitations"></a>
## 확인 범위와 제한

- 검색 페이지에 나온 제목이나 이미지 URL만으로 열람을 완료했다고 하지 않습니다. 실제 출처와 이미지를 확인해야 합니다.
- 출처는 실제 열람한 핀·프로젝트 페이지입니다. 원작자 추적 여부, 이미지 확인 여부, 사용 권한은 별개입니다.
- 이미지 확인, 도구의 미리보기 반환, 사용자 화면의 표시 성공을 구분합니다. 호스트의 이미지 경고나 접근 제한을 스킬이 제거하지 않습니다.
- 생성물의 문구·구도·보존 상태를 살펴보지만 수학적으로 정확한 투시나 픽셀 단위 보존은 보장하지 않습니다.
- 래스터 UI는 시각적 개념안입니다. 실제 작동하는 앱, 편집 가능한 Figma 파일, 접근성이나 사용성 검증을 대신하지 않습니다.
- 공개 이미지를 볼 수 있다는 사실이 첨부·재배포 권한을 뜻하지 않습니다. 대상 AI에 실제 이미지가 전달되었는지도 따로 구분합니다.

<a id="troubleshooting"></a>
## 문제 해결

| 증상 | 확인할 내용 |
| --- | --- |
| 스킬이 목록에 없음 | 새 대화·재시작 후 설치 경로와 `SKILL.md`의 이름을 확인합니다. |
| 이전 이름이 계속 보임 | `design-reference-finder`가 중복 설치됐는지 확인하고 비교·백업 후 이전합니다. |
| 이미지가 채팅에 안 보임 | 실패한 임베드를 반복하지 않고 지원되는 미리보기·캡처를 사용합니다. 계속 실패하면 출처 링크로 확인합니다. |
| Pinterest 검색이 막힘 | 실제 접근 제한을 확인하고 다른 공개 출처로 이어갑니다. 접근 통제를 우회하지 않습니다. |
| 이미지 초안이 생성되지 않음 | 실행 환경의 이미지 도구 지원 여부를 확인합니다. 사용할 수 없으면 계획과 프롬프트를 받습니다. |
| UI 지침 결과가 `unavailable` | 선택형 의존성 상태입니다. 기본 기능 오류가 아닙니다. 필요하면 실제 설치 경로를 지정합니다. |
| UI 지침 결과가 엉뚱함 | 하나의 과업과 명시적 도메인으로 좁히고, 맞지 않는 결과는 채택하지 않습니다. |
| Figma 출력을 진행할 수 없음 | 도구 연결, 대상 파일 접근, 해당 경로가 요구하는 디자인 시스템을 확인합니다. |
| JSON 검사가 실패함 | 오류의 실제 원인을 고칩니다. 보지 않은 이미지를 열람 완료로 바꾸거나 권한을 만들어 넣지 않습니다. |

<a id="structure"></a>
## 저장소 구조

```text
.agents/plugins/marketplace.json
plugins/design-reference-studio/
├── plugin.json
└── skills/design-reference-studio/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    │   ├── search-playbook.md
    │   ├── uiux.md
    │   ├── presentation.md
    │   ├── compose-and-draft.md
    │   ├── poster-composition.md
    │   ├── visual-review.md
    │   ├── ui-guidance.md
    │   ├── specialist-output.md
    │   ├── integration-sources.md
    │   └── output-contract.md
    ├── scripts/
    │   ├── check_references.py
    │   └── lookup_ui_guidance.py
    └── tests/
        ├── test_check_references.py
        └── test_lookup_ui_guidance.py
```

`SKILL.md`는 진입·분기를 담당합니다. `references`는 해당 단계에서만 읽는 지침, `scripts`는 반복 가능한 검사·조회, `tests`는 그 코드의 회귀 검사입니다. 지침 문서는 영어로 작성했고 응답은 사용자 언어를 따릅니다.

<a id="development"></a>
## 개발과 검증

저장소 루트에서 실행합니다.

```bash
cd plugins/design-reference-studio/skills/design-reference-studio
python3 -m unittest discover -s tests -q
```

v0.7.0에서는 Python 3.11과 3.15에서 **33개 테스트**가 통과했습니다. 기본 실행 요구사항은 Python 3.9 이상입니다. 모든 지원 버전과 운영체제에서 실행한 것은 아닙니다.

| 확인한 항목 | 범위 |
| --- | --- |
| 출력 계약 검사기 24개 | ID·선택·열람 기록·표시 상태·첨부 경로·권한 기록 등의 정합성 |
| 선택형 검색 어댑터 9개 | 미설치·경로 선택·정상 결과·오류·시간 제한·결과 크기 등의 처리 |
| 실제 검색 연결 | 고정 버전 UI UX Pro Max 코드와 데이터로 로컬 검색 실행 |
| 실제 시각 검수 | 기존 포스터 생성물과 수정본을 열어 비교 |
| 미수행 | 전체 신규 이미지 생성·브라우저·Figma 흐름의 E2E 검증, 실제 토큰·비용 벤치마크 |

내보낸 JSON을 검사하려면 스킬 폴더에서 실행합니다.

```bash
python3 scripts/check_references.py /absolute/path/to/references.json
```

`check_references.py`는 종료 코드 0이면 기록 정합성 통과, 1이면 계약 위반, 2이면 CLI·파일·JSON 읽기 오류입니다. 출처 진위, 이미지의 시각 품질, 실제 렌더링, 이용 허가의 유효성을 자동 증명하지는 않습니다. 상세 형식은 [output-contract.md](plugins/design-reference-studio/skills/design-reference-studio/references/output-contract.md)에 있습니다.

변경 제안은 [Issues](https://github.com/gunU01/design-reference-studio/issues)에 입력 문장, 실행 환경, 기대한 동작과 실제 동작을 적어 남길 수 있습니다. 비공개 프로젝트 내용이나 인증 정보는 제거하세요. Pull Request에서는 기존 사용자 조건 보존, 필요한 문서만 읽는 구조, 선택형 의존성의 실패 처리, 실제 수행한 검사 범위를 확인해주세요.

<a id="license"></a>
## 라이선스와 외부 자료

이 저장소에는 아직 별도 프로젝트 라이선스를 지정하지 않았습니다. 공개 저장소라는 이유만으로 오픈소스 라이선스가 부여되는 것은 아닙니다.

외부 스킬의 검토 출처·커밋·각 적용 범위는 [integration-sources.md](plugins/design-reference-studio/skills/design-reference-studio/references/integration-sources.md)에 기록했습니다. 외부 코드를 복사하거나 배포할 때는 해당 파일의 라이선스·NOTICE·약관을 별도로 확인해야 합니다. 이 저장소의 라이선스 상태와 외부 도구의 조건은 서로 다릅니다.

검색 레퍼런스 이미지의 권리는 각 출처에 따릅니다. 공유 릴리스에는 개인 브라우저 세션, 검색 이미지 원본, 비공개 프로젝트 기록을 포함하지 않습니다.
