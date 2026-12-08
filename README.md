# 디자인 레퍼런스 스튜디오

Design Reference Studio · Codex skill · v0.6.1.

포스터 / UI·UX를 선택해 실제 레퍼런스를 찾고, 요청하면 적용 계획과 이미지 초안·수정을 진행합니다. v0.6.0의 동작을 유지하며 이름만 변경했습니다. 이전 호출명은 `$design-reference-finder`입니다.

## GitHub에서 설치

```text
$skill-installer
https://github.com/gunU01/design-reference-studio/tree/main/plugins/design-reference-studio/skills/design-reference-studio
에 있는 design-reference-studio 스킬을 설치해줘.
기존 design-reference-finder가 있다면 변경 사항을 비교·백업하고 새 이름으로 이전해줘.
```

## ZIP으로 설치

압축 해제 후 Codex에 다음과 같이 요청하세요.

```text
이 폴더의 plugins/design-reference-studio/skills/design-reference-studio를
내 Codex 공용 스킬로 설치해줘.
기존 design-reference-finder가 있다면 수정 사항을 비교하고 백업한 뒤
새 이름으로 이전해줘. 두 스킬을 중복 설치하지는 마.
```

`SKILL.md` 한 파일이 아니라 스킬 폴더 전체를 설치합니다. 설치 위치는 실행 환경에 따릅니다. 플러그인 방식과 직접 스킬 설치 방식 중 하나만 사용하세요.

## 호출

```text
$design-reference-studio
포스터 레퍼런스를 찾아주고 적용 계획과 초안을 만들어줘.
```

분야가 명확하지 않으면 포스터 / UI·UX 선택을 묻습니다. 검색과 이미지 생성은 호스트 도구를 사용하며 별도 검색 서버·생성 모델이 포함된 패키지는 아닙니다. Pinterest 접근과 이미지 표시는 환경에 따라 달라집니다.

## 구조

```text
.agents/plugins/marketplace.json
plugins/design-reference-studio/plugin.json
plugins/design-reference-studio/skills/design-reference-studio/
```

JSON 내보내기 검사에는 Python 3.9 이상이 필요합니다. 스킬 폴더에서 `python3 -m unittest discover -s tests -q`로 검사기 테스트를 실행할 수 있습니다. 검사기는 기록 일관성만 확인하며 시각 품질·출처 진위·사용성을 증명하지 않습니다.

## 배포 상태

[공개 저장소](https://github.com/gunU01/design-reference-studio) · [v0.6.1 릴리스](https://github.com/gunU01/design-reference-studio/releases/tag/v0.6.1)

이전 이름은 design-reference-finder입니다. v0.3.0 릴리스는 과거 기록으로 보존합니다. 새 설치에는 위 경로와 `$design-reference-studio` 호출명을 사용하세요. 공식 플러그인 디렉터리 등록을 의미하지는 않습니다.

별도 오픈소스 라이선스는 지정하지 않았습니다. 참고 이미지의 권리는 각 출처에 따릅니다. 이 공유 패키지에는 검색 이미지·개인 세션·작업 이력을 포함하지 않습니다.
