# 6강 Git Branch와 Merge: search 명령을 Branch로 개발하기

6강 "따라 해 보기"의 실행 순서다. Commit 두 개가 쌓인 `~/projects/memo-cli`에서 search 명령을 Branch로 개발하고, Fast-forward, 3-way Merge, 충돌 해결, Rebase로 합쳐 본다. 이어서 Revert와 Tag, detached HEAD, Stash를 써 보고, 마지막 미션에서 README 충돌을 해결한 뒤 v0.2.0 Tag를 붙인다. 단계마다 `git log --oneline --graph --all`로 모양을 확인한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0, Python 3.12 (venv의 pytest) |
| 앞 강의 결과 | 5강의 `~/projects/memo-cli` 저장소 (Commit 두 개), 3강의 `~/bin/memo` 링크 |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `memo-cli/src/memo.py`, `memo-cli/tests/test_memo.py`, `memo-cli/README.md` | 1, 3 | search 명령과 test_search, README의 search 줄을 더한 완성본. 직접 고칠 때 참고한다 |
| `memo-cli/` 나머지 파일 | 쓰지 않음 | `.gitignore`, `TODO.txt`, `pytest.ini`, `requirements.txt` |
| `mission.sh` | 9 | 미션용. main과 feature/delete에서 README의 할 일 목록 같은 위치에 서로 다른 과제를 Commit한다 |

## 실행 순서

### 준비: 실습 파일 받기

홈에서 시작한다. `~/oss-basic/ch06-git-branch-merge`가 있으면 clone을 건너뛴다. `~/ch06`은 아직 없는 새 경로여야 한다.

```bash
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch06-git-branch-merge ~/ch06
ls ~/ch06
```

확인: `ls`에 `memo-cli`와 `mission.sh`가 보인다.

5강에서 만든 저장소의 main에 Commit이 두 개 있고 작업 트리가 깨끗한지 확인한다. 이후에는 이 폴더에서 작업한다. `command -v memo`는 3강에서 만든 `~/bin/memo`의 전체 경로를 보여야 한다.

```bash
cd ~/projects/memo-cli
git status
git log --oneline
source .venv/bin/activate
export PATH="$HOME/bin:$PATH"
command -v memo
```

### 1단계: feature/search에서 search 명령 만들기

```bash
git switch -c feature/search
nano src/memo.py
nano tests/test_memo.py
python -m pytest -q
git commit -am "search 명령 추가"
git log --oneline --graph --all
```

`src/memo.py`에 다음 함수를 더하고, main 함수의 허용 명령과 usage에 search를 넣고 elif에서 검색 결과를 출력한다. 테스트에서도 search를 가져오고 test_search를 추가한다. 완성본은 `~/ch06/memo-cli`에 있다.

```python
def search(memos, word):
    return [m for m in memos if word in m["text"]]
```

확인: pytest가 `3 passed`이고, 그래프에서 `search 명령 추가` Commit만 앞으로 나가 있다.

### 2단계: main에 Fast-forward로 합치기

```bash
git switch main
grep -c search src/memo.py
git merge feature/search
git branch -d feature/search
export MEMO_FILE="$HOME/ch06/memos.json"
memo add 장보기
memo add 과제 제출
memo add 과제 채점 기준 읽기
memo search 과제
```

확인: 병합 전 main에서는 일치하는 줄이 없어 `grep -c`가 `0`을 출력하고 종료 상태는 1이다. merge 출력에 `Updating …`과 `Fast-forward`가 보이면 새 Commit 없이 main 이름표만 옮겨 간 것이다. `memo search 과제`는 메모 세 개(장보기, 과제 제출, 과제 채점 기준 읽기)를 추가한 상태에서 `2 [ ] 과제 제출`, `3 [ ] 과제 채점 기준 읽기`를 출력한다.

### 3단계: 양쪽에 Commit을 만들고 3-way Merge

```bash
git switch -c docs/search
nano README.md
git commit -am "README에 search 사용법 추가"
git switch main
echo '- 메모 내보내기' >> TODO.txt
git commit -am "TODO에 내보내기 추가"
git merge docs/search -m "Merge branch docs/search"
git log --oneline --graph -3
```

README의 명령 표에서 `python3 src/memo.py done <번호>` 줄 아래에 `` | `python3 src/memo.py search <단어>` | 단어가 든 메모를 찾는다 | `` 한 줄을 더한다. `-m`을 빼면 Merge 메시지를 고칠 편집기가 열린다.

확인: `Merge made by the 'ort' strategy.`가 나오고, 그래프에 `|\` 모양과 Merge Commit이 보인다.

### 4단계: 일부러 충돌을 만들고 해결하기

```bash
git switch -c fix/todo
sed -i '1s/.*/- 저장 위치를 설정 파일로 바꿀 수 있게 하기/' \
    TODO.txt
git commit -am "TODO 첫 줄 수정: 설정 파일"
git switch main
sed -i '1s/.*/- 저장 위치의 환경 변수 사용 예제 추가/' \
    TODO.txt
git commit -am "TODO 첫 줄 수정: 환경 변수"
git merge fix/todo
nano TODO.txt
git add TODO.txt
git commit -m "fix/todo 병합: 충돌 해결"
```

nano에서 충돌 표시를 지우고 두 내용을 합친다. 해결한 1번째 줄의 예는 `- 저장 위치 설정 파일 지원과 환경 변수 사용 예제 추가`다.

확인: merge가 `CONFLICT (content): Merge conflict in TODO.txt`를 출력한다. 해결 뒤 `git status`에서 both modified가 사라지고 Merge Commit `fix/todo 병합: 충돌 해결`이 만들어진다.

### 5단계: docs/usage를 main 위로 Rebase

```bash
git switch -c docs/usage
mkdir docs && nano docs/usage.md  # 검색 명령 예시 한 줄을 작성하고 저장한다
git add docs/usage.md && git commit -m "사용 안내 문서 추가"
git switch main && echo '- 메모 정렬' >> TODO.txt
git commit -am "TODO에 정렬 추가"
git switch docs/usage
git rebase main
git switch main && git merge docs/usage
git branch -d docs/usage
```

확인: rebase가 `Successfully rebased and updated refs/heads/docs/usage.`를 출력하고, main에서 합치면 `Fast-forward`가 된다. 새 Commit 두 개가 한 줄로 이어지고 앞 단계의 병합 이력은 그대로 남는다.

### 6단계: 임시 Commit을 Revert하고 Tag 붙이기

```bash
echo '- 임시 항목' >> TODO.txt
git commit -am "TODO에 임시 항목 추가"
git revert --no-edit HEAD
tail -1 TODO.txt
git tag v0.1.0
git log --oneline --decorate -2
```

확인: revert가 `Revert "TODO에 임시 항목 추가"` Commit을 만들고, `tail -1`은 `- 메모 정렬`이다. log에 원래 Commit과 Revert Commit이 모두 남고, 마지막 Commit에 `(HEAD -> main, tag: v0.1.0)`이 표시된다.

### 7단계: 예전 Commit 둘러보고 돌아오기

`2e42d62`는 예시 Hash다. 자기 저장소의 `TODO에 할 일 추가` Commit Hash를 쓴다.

```bash
git switch --detach 2e42d62
cat TODO.txt
echo t >> TODO.txt && git commit -qam "실험 Commit"
git switch main
```

확인: `HEAD is now at … TODO에 할 일 추가`가 나오고, TODO.txt는 두 줄이다. 실험 Commit을 보관하려면 main으로 돌아가기 전에 `git branch experiment`를 실행한다. Branch 없이 main으로 돌아올 때는 보통 `Warning: you are leaving 1 commit behind, not connected to any of your branches:` 경고와 `실험 Commit`이 보인다. 실험 Commit을 살리려면 경고가 알려 주는 `git branch` 명령을 실행한다.

### 8단계: 하던 수정을 Stash로 치워 두기

```bash
echo '작업 중' >> README.md
git stash
git status --short
git switch -c hotfix
git switch main
git stash pop
git status --short
git diff
```

README.md에 실습용 ‘작업 중’ 한 줄만 추가됐을 때 다음 명령으로 그 수정을 되돌리고 main과 같은 Commit을 가리키는 hotfix를 정리한다.

```bash
git restore README.md && git branch -d hotfix
```

확인: stash가 `Saved working directory and index state WIP on main: …`를 출력하고, 바로 뒤 `git status --short`는 아무것도 출력하지 않는다. `stash pop` 뒤에는 `Dropped refs/stash@{0} (…)`와 ` M README.md`가 다시 보인다.

### 9단계 미션: README 충돌을 해결하고 v0.2.0 붙이기

```bash
bash ~/ch06/mission.sh
cd ~/projects/memo-cli
git merge feature/delete
git diff
```

merge는 `CONFLICT (content): Merge conflict in README.md`를 출력하고, `git diff`에 `- [ ] 완료한 메모 일괄 정리`와 `- [ ] 번호로 메모 한 개 삭제`가 충돌 표시 사이에 보인다. 두 항목은 앞으로 구현할 기능이다. README.md의 할 일 목록에 두 항목을 모두 남기고 충돌 표시를 없앤다. `git add README.md`와 `git commit`으로 병합을 마친다. `python -m pytest -q`에서 세 테스트가 모두 통과하면 `git tag -a v0.2.0 -m "search 명령 추가"`로 표시한다.

확인: 두 과제가 모두 남고, 표시 세 줄이 없고, 테스트 3개가 통과한 Commit에 v0.2.0 Tag가 붙으면 미션을 마친 것이다.

## 자주 만나는 오류

| 메시지 (일부) | 원인 | 해결 |
|---|---|---|
| `Your local changes … would be overwritten` | Commit하지 않은 수정 | Commit 또는 git stash |
| `CONFLICT (content): Merge conflict in …` | 같은 줄을 양쪽에서 고침 | 고치고 add, commit |
| `the branch '…' is not fully merged` | 합치지 않은 Branch 지우기 | 이력 확인 후 필요시 병합 |
| `fatal: invalid reference: …` | Branch 이름 오타 | git branch로 이름 확인 |
| `You have unmerged paths` | Merge 충돌 해결 중 | 해결 후 병합하거나 git merge --abort |
