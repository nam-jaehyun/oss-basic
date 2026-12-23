# 10강 GitHub Actions로 CI 자동화: main push와 PR에서 memo-cli 테스트하기

10강 "따라 해 보기"의 실행 순서다. memo-cli에 hello.yml과 ci.yml 두 Workflow를 넣어 push하고, Actions 탭에서 Python 버전별 Job 세 개의 로그를 읽는다. 이어서 일부러 실패하는 PR을 만든 뒤 기능을 고쳐 초록으로 바꾸고, CI의 Step을 python:3.11 Container에서 재현한다. 마지막 미션에서 README에 CI 배지를 달고 별도의 실습 Branch에 필수 검사를 설정한다. main push는 Actions에서, PR 검사는 Checks에서 확인한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0, Python 3.12 (venv의 pytest 8.3.4), docker.io (6단계에서 설치) |
| CI | GitHub Actions의 ubuntu-latest Runner, Python 3.11~3.13 |
| 계정 | GitHub 계정. 아래의 `<id>`는 자기 GitHub 계정 이름으로 바꾼다 |
| 앞 강의 결과 | 9강의 `~/projects/memo-cli`와 GitHub의 `<id>/memo-cli` 저장소 |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `hello.yml` | 1, 2 | push마다 인사 문구와 Runner의 OS·Python 버전을 출력하는 Workflow |
| `.github/workflows/ci.yml` | 2, 3, 6 | main push와 PR마다 Python 3.11, 3.12, 3.13 Matrix로 `python -m pip install -r requirements.txt`와 `python -m pytest -v`를 실행하는 Workflow |
| `test_search_case.py` | 4 | `tests/test_memo.py` 끝에 덧붙이는 테스트. search가 대소문자를 무시하는지 검사한다 |

## 실행 순서

### 준비: 실습 파일 받기

```bash
cd ~
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch10-github-actions-ci ~/ch10
ls ~/ch10
```

이미 받아 두었다면 clone 대신 `git -C ~/oss-basic pull --ff-only`를 실행한다. `~/ch10`이 이미 있으면 복사 전에 내용을 확인하고 새 경로를 사용한다. 이후 경로도 맞춰 준다.

확인: `ls`에 `README.md`, `hello.yml`, `test_search_case.py`가 보인다. `.github`는 숨은 디렉터리라 `ls`에 나오지 않는다.

### 1단계: hello.yml을 넣고 읽어 보기

9강 미션을 병합한 개인 실습 저장소에서 Actions가 활성화되어 있고 main에 직접 push할 수 있는지 확인한다. 저장소 정책상 PR이 필요하면 해당 절차를 따른다. 아래에서 `git status`에 미반영 변경이 있으면 먼저 작업을 정리한다. 같은 이름의 Workflow나 Branch가 없는지 확인한다. 가상 환경은 4단계까지 유지한다.

```bash
cd ~/projects/memo-cli
git status
git switch main
git pull --ff-only
source .venv/bin/activate
mkdir -p .github/workflows
cp ~/ch10/hello.yml .github/workflows/
cat .github/workflows/hello.yml
uname -s; python3 --version
```

확인: `cat`이 `name: Hello`, `on: push`로 시작하는 Workflow를 보여 준다. `run:` 줄은 Runner에서 실행되는 Shell 명령이므로, VM에서 먼저 실행하면 `Linux`, `Python 3.12.3`처럼 결과를 미리 볼 수 있다. GitHub Runner의 Python 버전은 VM과 다를 수 있다.

### 2단계: ci.yml을 더해 push하기

```bash
cp ~/ch10/.github/workflows/ci.yml .github/workflows/
ls .github/workflows
git add .github/workflows
git commit -m "ci: hello와 pytest Workflow 추가"
git push
```

확인: `ls`에 `ci.yml`, `hello.yml`이 보이고, Commit은 `2 files changed, 37 insertions(+)`다. push 한 번에 두 Workflow가 시작되므로, push한 뒤 바로 Actions 탭을 연다. Hash는 사람마다 다르다.

### 3단계: Actions 탭에서 Job 세 개의 로그 읽기

GitHub의 Actions 탭에서 CI 실행을 열면 Python 버전별 Job 세 개(test (3.11), (3.12), (3.13))가 보인다. 각 Job의 Run tests Step을 연다.

확인: Run tests 로그에 `test_add_assigns_id`, `test_done_marks_memo`, `test_search`, `test_parse_id`가 PASSED로 나오고, 끝이 `4 passed`다. 세 Job 모두 `4 passed`이면 Matrix에 지정한 세 버전에서 테스트가 통과한 것이다.

### 4단계: 실패하는 PR 만들기

```bash
git switch -c feat/search-ignore-case
cat ~/ch10/test_search_case.py >> tests/test_memo.py
python -m pytest -q
git commit -m "test: 대소문자 무시" -- tests/test_memo.py
git push -u origin feat/search-ignore-case
```

GitHub 화면에서 Compare & pull request를 눌러 PR을 열고, Checks에서 CI 실패를 확인한다.

확인: VM의 pytest가 `FAILED tests/test_memo.py::test_search_ignores_case - assert [] == [1]`, `1 failed, 4 passed`를 출력한다. PR에는 빨간 엑스가 붙는다. Matrix의 한 Job이 실패하면 기본값(fail-fast)에 따라 아직 끝나지 않은 다른 Job은 취소될 수 있다.

### 5단계: 기능을 고쳐 초록으로 만들고 Merge하기

`src/memo.py`의 search를 양쪽 모두 `lower()`로 바꿔 비교하도록 고친다.

```python
def search(memos, word):
    return [m for m in memos if word.lower() in m["text"].lower()]
```

```bash
git diff
python -m pytest -q
git commit -m "feat: 대소문자 무시" -- src/memo.py
git push
```

GitHub 화면에서 CI가 초록인지 확인하고 Merge pull request를 누른다.

확인: pytest가 `5 passed`이고, 같은 Branch에 push하면 CI가 다시 돌아 초록 체크로 바뀐다. Merge하면 main에서도 CI가 한 번 더 돈다. 로컬 main에도 병합한 변경을 반영한다.

```bash
git switch main
git pull --ff-only
```

### 6단계: Docker를 설치하고 docker 그룹에 들어가기

[docker 그룹](https://docs.docker.com/engine/install/linux-postinstall/)은 사실상 관리자 권한을 준다. 본인이 관리하는 전용 실습 VM에서만 설정한다. Docker를 이미 사용할 수 있으면 설치와 그룹 추가를 건너뛴다.

```bash
sudo apt install -y docker.io docker-compose-v2
sudo usermod -aG docker "$USER"
```

로그아웃했다가 다시 SSH로 접속한 뒤 이어서 실행한다.

```bash
groups
docker version --format '{{.Server.Version}}'
docker compose version
```

확인: `groups`에 `docker`가 보이고(`student sudo docker`), `docker version`이 `29.1.3`처럼 Server 버전을 출력하면 sudo 없이 Docker를 쓸 수 있다. 그룹 변경이 반영되지 않으면 소켓 접근 권한 오류가 날 수 있다. 버전 번호는 설치 환경에 따라 달라진다.

### 6단계 (계속): CI의 Step을 python:3.11 Container에서 실행하기

`~/projects/memo-cli`에서 실행한다.

```bash
cd ~/projects/memo-cli
docker run --rm -v "$PWD":/src:ro -w /src \
    python:3.11-slim sh -c "python -m pip install -q -r requirements.txt \
    && python -B -m pytest -q -p no:cacheprovider"
```

확인할 결과는 `5 passed`다. `:ro`로 소스 폴더를 읽기 전용으로 연결한다. `-B`는 바이트코드 저장을 막고 `-p no:cacheprovider`는 pytest 캐시를 끈다. 설치한 패키지는 컨테이너 안에만 남는다. 운영체제와 패키지가 Runner와 다를 수 있으므로 CI 결과도 확인한다.

### 7단계 미션: README 배지와 필수 검사

1. main에서 새 작업 Branch를 만들어 README에 아래 배지를 넣는다. `<id>`를 본인 계정으로 바꾼다. PR의 검사를 확인하고 main에 병합한다. 기본 Branch의 CI 결과가 배지에 반영되는지 확인한다.

```markdown
![CI](https://github.com/<id>/memo-cli/actions/workflows/ci.yml/badge.svg)
```

2. 개인 실습 저장소의 최신 main에서 `ci-lab`을 만든다. [Branch 보호](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)는 GitHub Free의 공개 저장소에서 지원하며 개인 비공개 저장소에는 Pro 등이 필요하다. 기능이나 권한이 없으면 저장소 공개 범위를 유지하고 4번의 Checks 결과만 확인한다.
3. Settings → Branches → Add classic branch protection rule에서 `ci-lab`만 지정한다. Require status checks to pass before merging에서 `test (3.11)`, `test (3.12)`, `test (3.13)`을 선택한다. 관리자도 적용받도록 이 규칙에만 Do not allow bypassing the above settings를 설정하고 저장한다. [최근 7일 이내 성공한 검사](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)를 선택한다. 필수 Workflow에는 실행을 건너뛸 수 있는 경로 필터를 쓰지 않는다.
4. `ci-lab`에서 분기한 새 Branch에서만 검색 테스트의 예상 ID를 1에서 2로 바꾼다. `ci-lab`을 대상으로 PR을 열어 Checks가 실패하고 보호 규칙이 적용되면 병합이 제한되는지 확인한다. 이 PR은 병합하지 않고 닫는다. 로컬에서는 작업 폴더가 깨끗한지 확인한 뒤 `git switch main`과 `git pull --ff-only`로 다음 강을 준비한다.

## 자주 만나는 오류

| 메시지·증상 (일부) | 원인 | 해결 |
|---|---|---|
| Actions 탭에 실행이 없음 | `.github/workflows` 밖에 파일 | 디렉터리 이름과 위치 확인 |
| `Invalid workflow file` | 탭 들여쓰기, 콜론 뒤 공백 없음 | 공백 들여쓰기와 콜론 뒤 공백 확인 |
| Python 3.1을 찾지 못함 | 따옴표 없는 3.10 | `"3.10"`처럼 따옴표 |
| `No such file: requirements.txt` | checkout Step 빠짐 | `uses: actions/checkout@v5` 추가 |
| 내 VM은 통과, CI는 실패 | 버전 차이, Commit하지 않은 파일 | git status, 같은 버전으로 재현 |
| Fork PR에서 secrets가 비어 있음 | 외부 Fork에는 기본적으로 저장소 비밀값을 제공하지 않음 | secrets 없이 도는 테스트로 |
