# 디자인 레퍼런스 찾기

Codex용 디자인 레퍼런스 검색 스킬을 담은 플러그인 패키지입니다. 버전: 0.3.0.

서비스 설명과 원하는 분위기를 입력하면 브랜딩·포스터 등의 참고 작업을 찾습니다. 기본 결과는 이미지·짧은 제목·출처 링크입니다. Pinterest와 디자인 포트폴리오를 탐색하며, 선택한 자료는 AI용 브리프로 정리할 수 있습니다.

## 받는 사람이 설치하는 방법

GitHub에서 바로 설치하려면 Codex에 다음 요청문을 붙여 넣으세요.

```text
$skill-installer
https://github.com/gunU01/design-reference-finder/tree/main/plugins/design-reference-finder/skills/design-reference-finder
에 있는 design-reference-finder 스킬을 설치해줘.
```

아래는 ZIP을 전달받은 경우의 설치 방법입니다.

1. 공유 ZIP을 압축 해제합니다.
2. Codex에 압축 푼 폴더를 열거나 해당 경로를 알려주고 아래처럼 요청합니다.

```text
이 폴더의 plugins/design-reference-finder/skills/design-reference-finder를
내 Codex의 개인 공용 스킬로 설치해줘.
SKILL.md와 scripts를 확인하고, 이미 같은 이름의 스킬이 있으면
덮어쓰거나 중복 설치하지 말고 현재 버전부터 비교해줘.
```

수동 설치 시 복사할 것은 SKILL.md 한 파일이 아니라 `design-reference-finder` 스킬 폴더 전체입니다. 현재 공식 문서의 개인 스킬 위치는 `~/.agents/skills/design-reference-finder`입니다. 기존 설치 경로가 다른 환경에서는 Codex에 해당 환경의 경로를 확인하도록 요청하세요. 이름이 같은 스킬을 여러 위치에 중복 설치하지 마세요.

설치 후 새 대화에서 다음처럼 실행합니다. 목록에 나타나지 않으면 Codex를 다시 시작합니다.

```text
$design-reference-finder
독립서점 여름 포스터 레퍼런스를 찾아줘.
청량하지만 유치하지 않고 한글 타이포 중심으로.
```

브랜딩 예시:

```text
$design-reference-finder
차분한 동네 베이커리 브랜딩 레퍼런스를 찾아줘.
로고, 타이포그래피, 포장에 일관되게 적용되는 작업이면 좋겠어.
```

선택과 내보내기 예시:

```text
1번은 색감만, 3번은 구도만 참고해서 AI용 브리프로 내보내줘.
```

## 플러그인으로 사용하기

저장소 구조에는 `.agents/plugins/marketplace.json`과 `plugins/design-reference-finder/plugin.json`이 포함돼 있습니다. 로컬 또는 저장소 마켓플레이스를 지원하는 Codex 환경에서 이 폴더를 열고 플러그인 디렉터리의 해당 소스를 통해 설치할 수 있습니다. 지원 여부는 클라이언트와 관리 정책에 따라 다릅니다. 이 ZIP을 만들었다고 공식 플러그인 디렉터리에 등록되거나 모든 사용자에게 자동 설치되는 것은 아닙니다.

플러그인 방식과 개인 스킬 복사 방식 중 한 가지를 사용하세요.

## 필요한 환경

- Codex와 사용 가능한 웹 검색·이미지 확인 도구. 스킬이 검색 도구를 새로 제공하지는 않습니다.
- Pinterest는 경우에 따라 로그인이 필요합니다.
- 내보내기 JSON 검사에는 Python 3.9 이상이 필요합니다. 별도 Python 패키지나 API 키는 요구하지 않습니다.
- 이미지 표시 방법은 실행 환경에 따라 다릅니다. 이 스킬은 호스트의 이미지 경고나 렌더러를 변경하지 않습니다.

## 패키지 구조와 확인

```text
.agents/plugins/marketplace.json
plugins/design-reference-finder/
  plugin.json
  skills/design-reference-finder/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/check_references.py
    tests/test_check_references.py
```

스킬 폴더에서 회귀 테스트:

```sh
python3 -m unittest discover -s tests -q
```

내보낸 파일의 정합성 검사:

```sh
python3 scripts/check_references.py /absolute/path/references.json
```

검사 성공은 출처 진위·디자인 적합성·실제 화면 표시의 증명이 아닙니다. 검색 이미지의 이용 권한은 각 원출처에 따릅니다. 테스트에는 실제 작품이 아닌 모의 자료가 포함돼 있습니다.

## 배포 상태

공개 저장소: https://github.com/gunU01/design-reference-finder

GitHub에서 내려받아 설치할 수 있는 패키지입니다. 공식 플러그인 디렉터리에는 아직 등록하지 않았으며 오픈소스 라이선스는 별도로 지정하지 않았습니다. 패키지에는 개인 계정 정보, 로컬 작업 기록, 브라우저 세션, 검색 이미지 파일이 포함돼 있지 않습니다.

## 공식 안내

- [스킬 작성과 개인 설치 위치](https://learn.chatgpt.com/docs/build-skills)
- [플러그인 패키징과 배포](https://developers.openai.com/plugins/build/plugins)
