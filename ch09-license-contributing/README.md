# 9강 오픈소스 라이선스와 기여 절차: memo-cli의 MIT 고지 확인과 기여 안내 작성

9강 "따라 해 보기"의 실행 순서다. memo-cli의 MIT 고지를 확인하고 SPDX 헤더를 넣은 뒤, pip-licenses로 의존 Package의 라이선스를 점검하고, 설치된 Package의 라이선스 원문을 직접 연다. 이어서 CONTRIBUTING을 더해 push하고 v0.3.0 Tag와 Release를 만든다. 마지막 미션에서 실제 저장소 네 곳의 라이선스를 조사한다. 이 실습에서는 본인의 기여분도 MIT로 제공한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0, Python 3.12, pip-licenses (3단계에서 venv에 설치), curl |
| 계정 | GitHub 계정. 아래의 `<id>`는 자기 GitHub 계정 이름으로 바꾼다 |
| 앞 강의 결과 | 8강의 `~/projects/memo-cli` (`.venv`, `docs/` 포함)와 GitHub의 `<id>/memo-cli` 저장소 |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `CONTRIBUTING.md` | 5 | memo-cli 기여 안내와 Fork 절차 |

## 실행 순서

### 준비

홈에서 시작한다. `~/oss-basic`에 이번 강의 자료가 있다면 clone은 건너뛴다. `~/ch09`는 새 경로를 사용한다.

```bash
cd ~
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch09-license-contributing ~/ch09
ls ~/ch09
cd ~/projects/memo-cli
git status
git remote -v
```

8강 미션을 마친 main에 미반영 변경이 없고 원격이 본인의 실습 저장소인지 확인한다.

### 1단계: 원본 MIT 라이선스와 저작권 표시 확인하기

```bash
git ls-files LICENSE
cmp ~/oss-basic/LICENSE LICENSE
echo "$?"
head -3 LICENSE
```

Git에서 추적 중이면 첫 줄에 LICENSE가 표시된다. 두 파일이 같으면 cmp는 아무것도 출력하지 않고 바로 다음 명령에 0이 표시된다. 제공된 LICENSE의 첫 줄은 `MIT License`, 셋째 줄은 `Copyright (c) 2026 Jaehyun Nam`이다. 내용이 다르면 원본과 비교해 저작권과 허락 고지가 온전히 유지됐는지 확인한다. 자기 기여분을 별도로 표시하더라도 원저작자 이름과 연도를 바꾸지 않는다.

### 2단계: 소스 파일에 SPDX 헤더 넣기

두 파일에 이미 SPDX 식별자가 있는지 먼저 확인한다. 아래 명령은 헤더가 없는 파일에 한 번만 사용한다.

```bash
sed -i "1a # SPDX-License-Identifier: MIT" src/memo.py
sed -i "1i # SPDX-License-Identifier: MIT" \
    tests/test_memo.py
head -3 src/memo.py
grep -n SPDX src/memo.py tests/test_memo.py
source .venv/bin/activate
python -m pytest -q
```

확인: `src/memo.py`는 `#!/usr/bin/env python3` 다음 줄에, `tests/test_memo.py`는 첫 줄에 SPDX 줄이 들어간다(`src/memo.py:2:`, `tests/test_memo.py:1:`). pytest는 `4 passed`다. `#!` 줄이 첫 줄에서 밀려나면 Shell이 파일을 Python으로 실행하지 못하므로, memo.py에는 두 번째 줄에 넣는다. sed의 `1a`는 첫 줄 뒤에, `1i`는 첫 줄 앞에 넣는다.

### 3단계: 의존 Package 라이선스 점검하기

venv를 활성화한 상태로 이어서 실행한다.

```bash
python -m pip install -q pip-licenses
pip-licenses
pip-licenses --format=markdown \
    > ~/ch09/THIRD_PARTY.md
```

memo-cli는 실행할 때 표준 라이브러리만 쓴다. 테스트에 쓰는 pytest와 그 의존성에는 iniconfig, packaging, pluggy 등이 있다. packaging의 `Apache-2.0 OR BSD-2-Clause`는 둘 중 한 조건을 선택해 따를 수 있다는 뜻이다. 설치 환경에 따라 목록이 달라지므로 버전과 실제 배포 대상을 확인한다. 도구가 만든 목록 자체가 필요한 고지를 모두 대신하지는 않는다.

### 4단계: 설치된 패키지의 라이선스 원문 찾기

```bash
SP=.venv/lib/python3.12/site-packages
ls "$SP"/pytest-8.3.4.dist-info
head -3 "$SP"/pytest-8.3.4.dist-info/LICENSE
ls "$SP"/packaging-*.dist-info/licenses
```

Python 3.12와 requirements.txt의 pytest 8.3.4를 기준으로 한다. pytest의 LICENSE에서 MIT 고지를 확인하고, packaging에서 LICENSE.APACHE와 LICENSE.BSD를 비교한다. 디렉터리 구성이 다르면 해당 버전의 배포 파일과 원본 저장소에서 원문과 고지를 찾는다.

### 5단계: 기여 안내와 SPDX 헤더를 나눠 Commit하기

기여자가 자신의 Fork를 복제하고 원본으로 PR을 보낼 수 있도록 안내한다. 기존 기여 안내가 있으면 두 문서를 비교해 필요한 내용만 반영한다. 각 Commit 전에는 스테이징한 변경이 의도한 내용인지 확인한다.

```bash
cp -n ~/ch09/CONTRIBUTING.md .
git add src/memo.py tests/test_memo.py
git diff --staged
git commit -m "docs: SPDX 헤더 추가"
git add CONTRIBUTING.md
git diff --staged
git commit -m "docs: CONTRIBUTING 추가"
git push
```

첫 Commit은 `2 files changed, 2 insertions(+)`이다. 두 번째 Commit에는 CONTRIBUTING.md가 들어간다. LICENSE는 7강의 고지를 유지한다. 테스트 환경 목록은 별도로 `~/ch09/THIRD_PARTY.md`에 보관한다.

### 6단계: v0.3.0 Tag를 붙이고 Release 만들기

본인 실습 저장소에서 최신 Commit과 공개 범위를 검토하고, 로컬과 원격에 v0.3.0이 없을 때 새 Tag를 만든다. 0.y.z는 초기 개발 단계이며 이번 번호는 프로젝트에서 정했다.

```bash
git tag
git ls-remote --tags origin
git tag -a v0.3.0 \
    -m "v0.3.0: done 번호 검사, SPDX와 기여 안내"
git push origin v0.3.0
git describe --tags
```

GitHub 화면에서 Releases → Create a new release → v0.3.0 → Generate release notes → v0.2.0 이후의 변경과 직접 Commit한 내용 확인 → Publish를 한다.

확인: 처음 `git tag`는 `v0.1.0`, `v0.2.0`을 보여 준다. Tag push는 `* [new tag]         v0.3.0 -> v0.3.0`, `git describe --tags`는 `v0.3.0`이다. Release 페이지에 v0.3.0과 소스 압축 파일(zip, tar.gz)이 보이면 된다.

### 7단계 미션: 실제 저장소의 라이선스 조사하기

공개 API로 저장소 네 곳의 라이선스를 확인한다.

```bash
curl -fsSL https://api.github.com/repos/pallets/flask/license \
    | grep -E '"(path|spdx_id)"'
```

같은 방법으로 `psf/requests`, `torvalds/linux`, `microsoft/vscode`를 조회하고, 각 저장소의 라이선스 파일 이름과 SPDX 식별자, 조건(표시 유지, 소스 공개, 같은 라이선스 여부), MIT 프로젝트인 memo-cli에 그 코드를 넣을 수 있는지를 표로 정리한다. 표는 README에 넣어 PR로 Merge한다.

[Flask](https://github.com/pallets/flask/blob/main/LICENSE.txt)의 BSD-3-Clause, [Requests](https://github.com/psf/requests/blob/main/LICENSE)의 Apache-2.0과 [NOTICE](https://github.com/psf/requests/blob/main/NOTICE), [VS Code 저장소](https://github.com/microsoft/vscode/blob/main/LICENSE.txt)의 MIT 조건을 확인한다. 배포 제품과 원본 저장소의 조건은 다를 수 있다.

[Linux 커널](https://docs.kernel.org/process/license-rules.html)의 COPYING과 대상 파일의 SPDX 표기를 확인한다. 커널은 GPL 버전 2에 시스템 호출 예외를 명시한다. 시스템 호출로 커널을 이용하는 경우와 커널 코드를 가져와 결합하는 경우를 구분한다. API에 NOASSERTION이 나오면 식별자가 확정되지 않은 것이므로 원문을 직접 확인한다. 조사한 버전과 대상 파일, 재배포 방식을 표에 명시하고 PR 병합 후 로컬 main도 갱신한다.

## 자주 만나는 오류

| 메시지·증상 (일부) | 원인 | 해결 |
|---|---|---|
| GitHub에 라이선스가 보이지 않음 | 파일이 하위 디렉터리에 있음 | 저장소 맨 위 LICENSE로 |
| 라이선스 이름이 Other로 보임 | 자동 판별 불가 | 원래 고지와 적용 범위 확인 |
| `./src/memo.py`가 실행되지 않음 | SPDX 줄이 `#!` 앞에 들어감 | `#!`를 첫 줄로 되돌리기 |
| curl 결과가 rate limit 오류 | 공개 API 호출 횟수 초과 | 재시도 가능 시각을 확인하거나 웹에서 조회 |
| git push가 Tag를 올리지 않음 | Tag는 따로 push해야 함 | `git push origin v0.3.0` |
| `fatal: tag 'v0.3.0' already exists` | 같은 이름의 Tag가 이미 있음 | 대상 Commit을 확인하고 새 배포는 다른 번호 사용 |
