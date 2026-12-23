# 5강 Git 기초: memo-cli를 Git 저장소로 만들기

5강 "따라 해 보기"의 실행 순서다. 지금까지 만든 `~/projects/memo-cli`를 Git 저장소로 만들고, 이름과 이메일 설정, `.gitignore`, 첫 Commit, 변경 확인과 기록, 수정 취소, Commit 취소를 차례로 해 본다. 마지막 미션에서 스크립트가 만든 실수 세 가지를 status와 log를 읽고 되돌린다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0 |
| 앞 강의 결과 | 4강의 `~/projects/memo-cli` (`.venv` 포함) |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `memo-cli/.gitignore` | 2 | `.venv/`, `__pycache__/`, `.pytest_cache/`, `*.log`, `memos.txt`, `.env`. `~/projects/memo-cli`에 복사한다 |
| `memo-cli/` 나머지 파일 | 쓰지 않음 | 4강 완료 상태를 보여 주는 예시 파일 |
| `mistakes.sh` | 7 | 연습용 복제본에 임시 Commit, 작업 트리에서 빠진 `src/memo.py`, Staging된 모의 파일(`secret.txt`)를 만든다 |

## 실행 순서

### 준비: 실습 파일 받기

```bash
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch05-git-basics ~/ch05
ls ~/ch05
```

제공 파일이 이미 있으면 복제는 건너뛴다. `~/ch05`는 새 경로여야 한다.

확인: `ls`에 `memo-cli`와 `mistakes.sh`가 보인다.

### 1단계: 이름과 이메일 설정하기

새 실습 계정에서만 전역 설정을 연습한다. 예시의 이름과 이메일은 공개해도 되는 본인의 값으로 바꾼다. 다른 프로젝트에도 쓰는 계정은 전역 설정을 유지한다. 이 경우 2단계에서 `git init -b main`으로 시작하고 저장소 안에서 이름과 이메일만 --local로 설정한다.

```bash
git config --global user.name "Kim Student"
git config --global user.email "student@example.com"
git config --global init.defaultBranch main
git config --global --get-regexp "^(user|init)\."
```

확인: `user.name Kim Student`, `user.email student@example.com`, `init.defaultbranch main` 세 줄이 보인다. 설정은 `~/.gitconfig`에 저장된다. 이메일은 GitHub 계정에 등록한 주소를 쓰면 Commit이 계정과 연결된다.

### 2단계: 저장소를 만들고 .gitignore 넣기

기존 저장소나 .gitignore가 없는 4강 프로젝트를 사용한다.

```bash
cd ~/projects/memo-cli
git init
git status --short
cp ~/ch05/memo-cli/.gitignore . && cat .gitignore
git status --short
```

확인: `git init`이 `Initialized empty Git repository in /home/student/projects/memo-cli/.git/`를 출력한다. `.gitignore`를 넣기 전에는 Untracked 목록에 `?? .venv/`가 보이고, 넣은 뒤에는 `.venv/`가 사라지고 `?? .gitignore`가 새로 보인다.

### 3단계: 첫 Commit 만들기

한 줄씩 실행한다. 추가하기 전에 아래 일곱 파일만 있는지 확인한다. 다른 파일이나 민감한 값이 있으면 진행을 멈추고 무시 규칙과 변경 내용을 확인한다.

- .gitignore, README.md, TODO.txt, pytest.ini, requirements.txt
- src/memo.py, tests/test_memo.py

```bash
git status --short --untracked-files=all
git add .
git diff --staged
git commit -m "memo-cli 첫 Commit"
git log
git status
```

확인: Commit 출력이 `[main (root-commit) …] memo-cli 첫 Commit`, `7 files changed, 131 insertions(+)`다. `git log`에 `Author: Kim Student <student@example.com>`과 날짜가 보이고, `git status`는 `nothing to commit, working tree clean`이다. 줄 수는 4강 README 예시 기준이며, 실제 작성한 내용에 따라 달라진다. Hash와 시각도 달라질 수 있다.

### 4단계: 고치고, 확인하고, 기록하기

```bash
echo '- 완료한 메모 지우기' >> TODO.txt
git status --short
git diff
git add TODO.txt
git diff --staged --stat
git commit -m "TODO에 할 일 추가"
git log --oneline
```

확인: `git status --short`는 ` M TODO.txt`, `git diff`에는 `+- 완료한 메모 지우기`가 보인다. `git log --oneline`에 `TODO에 할 일 추가`와 `memo-cli 첫 Commit` 두 Commit이 최신순으로 나온다.

### 5단계: 잘못 고친 파일 되돌리기

5단계와 6단계 각각 시작 전에 `git status`로 다른 변경이 없는지 확인한다. 공유하지 않은 실습용 이력에서만 연습하고, 복원 전에 `git diff`로 실습용 변경만 있는지 확인한다.

```bash
echo '잘못 붙인 줄' >> README.md
git diff --stat
git restore README.md
git status
```

확인: `git diff --stat`이 `README.md | 1 +`를 보여 주고, restore 뒤 `git status`는 `working tree clean`이다.

### 6단계: 방금 만든 Commit 취소하기

```bash
echo '- 메모 검색 기능' >> TODO.txt
git commit -am "검색 기능 할 일 추가"
git reset --soft HEAD~1
git status --short
git restore --staged TODO.txt
git status --short
git restore TODO.txt
git log --oneline
```

확인: `reset --soft` 뒤에는 현재 Branch가 첫 번째 부모로 옮겨 가고 변경은 `M  TODO.txt`(Staging Area)로 남는다. `restore --staged` 뒤에는 ` M TODO.txt`(Working Directory)가 되고, 마지막 `git log --oneline`에는 Commit 두 개만 남는다. `commit -a`는 이미 추적 중인 파일의 수정과 삭제를 add 없이 바로 Commit한다.

### 7단계 미션: 연습용 복제본에서 세 가지 변경 되돌리기

6단계를 마친 main의 이력이 두 Commit이고 작업 트리가 깨끗한지 확인한다. 다음 명령은 한 줄씩 실행한다. 스크립트가 새 연습 경로를 출력한 경우에만 해당 경로로 이동한다.

```bash
bash ~/ch05/mistakes.sh
cd ~/ch05/practice
git status
git log --oneline
```

`~/ch05/practice`는 실습 원본과 분리된 복제본이다. 다음 세 가지 상태를 확인하고 되돌린다.

1. 모의 데이터만 담은 `secret.txt`의 Staging을 취소하고 파일을 저장소 밖의 빈 경로로 옮긴다.
2. 작업 트리에서 사라진 `src/memo.py`를 Index에서 복원한다.
3. 마지막 Commit이 `임시 Commit`인지 확인한다. 6단계에서 사용한 방법으로 첫 번째 부모로 이동하고 README의 연습용 변경만 되돌린다.

`git status`로 작업 트리가 깨끗한지, `git log --oneline`으로 두 Commit이 남았는지 확인한다. 연습용 복제본에는 가상 환경이 없으므로 원본 프로젝트의 가상 환경에 설치한 Python으로 테스트한다.

```bash
~/projects/memo-cli/.venv/bin/python -m pytest
```

두 테스트가 통과하면 미션이 끝난다. 6강은 원래 저장소 `~/projects/memo-cli`에서 시작한다.

## 자주 만나는 오류

| 메시지 (일부) | 원인 | 해결 |
|---|---|---|
| `fatal: not a git repository` | 저장소 밖에서 실행 | `cd ~/projects/memo-cli` |
| `Author identity unknown` | 이름·이메일 설정하지 않음 | 저장소 작성자 설정 확인 |
| `nothing to commit, working tree clean` | 기록할 변경이 없음 | 변경이 없다면 정상 |
| `error: pathspec '…' did not match` | 파일 이름 오타 | git status로 이름 확인 |
| `no changes added to commit` | 수정만 하고 add하지 않음 | git add 뒤 commit |
