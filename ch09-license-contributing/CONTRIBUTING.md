# memo-cli에 기여하기

memo-cli에 관심을 가져 주셔서 고맙습니다. 버그 보고, 기능 제안, 코드와 문서 수정 모두 환영합니다.

## 시작하기 전에

- 버그와 제안은 먼저 Issue로 등록해 주세요. 양식(버그 보고, 기능 제안)을 고르면 필요한 항목이 채워집니다.
- 처음이라면 `good first issue` Label이 붙은 Issue부터 골라 보세요.
- 같은 일을 이미 누가 맡았는지 Issue의 Assignee를 확인해 주세요.

## 개발 환경

먼저 GitHub에서 이 저장소를 본인 계정으로 Fork합니다. 아래 주소는 본인 Fork의 Code 메뉴에서 복사한 HTTPS 주소로 바꿉니다. 새 작업 폴더에서 시작하세요.

```bash
git clone https://github.com/<id>/memo-cli.git
cd memo-cli
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

## Pull Request 보내기

1. 복제한 폴더에서 `fix/…` 또는 `feat/…` 이름의 Branch를 만듭니다.
2. Commit 메시지는 Conventional Commits 형식(`fix: …`, `feat: …`, `docs: …`)으로 씁니다.
3. `python -m pytest`가 통과하는지 확인합니다.
4. 본인 Fork에 작업 Branch를 올립니다. 원본 저장소의 기본 Branch를 대상으로 PR을 열고, 해결한 Issue가 있으면 PR 본문에 `Closes #번호`를 적습니다.

## 라이선스

기여한 코드는 이 저장소의 라이선스(MIT)로 배포됩니다.
