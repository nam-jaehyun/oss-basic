# 8강 오픈소스 협업: Issue부터 Merge까지 버그 하나 처리하기

7강에서 PR #1을 병합한 개인 실습 저장소를 사용한다. done의 입력 오류를 Issue #2로 등록하고 PR #3의 리뷰에서 빠진 경우를 찾아 고친다. Issue와 PR은 같은 번호 체계를 사용한다. 실제로 배정된 번호가 다르면 Commit과 PR 본문의 번호도 맞춘다. 마지막에는 GitHub Projects로 진행 상황을 관리한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0, Python 3.12 (venv의 pytest) |
| 계정 | GitHub 계정. 아래의 `<id>`는 자기 GitHub 계정 이름으로 바꾼다 |
| 앞 강의 결과 | 7강의 `~/projects/memo-cli`와 GitHub의 `<id>/memo-cli` 저장소 |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `.github/ISSUE_TEMPLATE/bug_report.md` | 1, 2 | Issue Template "버그 보고" |
| `.github/ISSUE_TEMPLATE/feature_request.md` | 1 | Issue Template "기능 제안" |
| `.github/PULL_REQUEST_TEMPLATE.md` | 1, 4 | PR Template |
| `solution/memo.py` | 3, 4 | parse_id로 done 번호를 검사하도록 고친 `src/memo.py` |
| `solution/test_memo.py` | 3 | test_parse_id를 더한 `tests/test_memo.py` (테스트 4개) |

## 실행 순서

### 준비

홈에서 시작한다. `~/oss-basic/ch08-issue-review`가 있으면 clone을 건너뛴다. `~/ch08`은 아직 없는 새 경로를 사용한다.

```bash
cd ~
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch08-issue-review ~/ch08
ls -a ~/ch08
```

`.github`, `README.md`, `solution`을 확인한다. 7강에서 main을 갱신한 본인의 저장소로 이동한다. main에 작업 중인 변경이 없고 origin이 내 실습 저장소인지 확인한다.

```bash
cd ~/projects/memo-cli
git status
git remote -v
source .venv/bin/activate
export PATH="$HOME/bin:$PATH"
command -v memo
export MEMO_FILE="$HOME/ch08/empty.json"
```

`memo`는 3강의 `~/bin/memo` 링크를 가리켜야 한다. 아직 없는 메모 파일을 지정하면 빈 목록에서 시작한다.

### 1단계: Issue와 PR 양식 등록하기

기본 Branch가 main이고 직접 push할 수 있는 개인 실습 저장소에서 진행한다. 기존 `.github`가 없을 때 다음 명령으로 양식을 넣는다. 기존 설정이 있으면 필요한 양식만 비교해 반영한다.

```bash
cp -r ~/ch08/.github .
find .github -type f | sort
git add .github
git diff --staged
git commit -m "docs: Issue와 PR 템플릿 추가"
git push
```

제공된 양식만 추가하면 `3 files changed`가 나온다. Issues → New issue에서 버그 보고와 기능 제안 두 양식을 확인한다.

팀 저장소에서 [Branch 보호 규칙](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)이 적용되면 양식도 PR로 제안하고 필요한 승인과 검사를 받는다. GitHub Free에서는 공개 저장소에서 보호 규칙을 사용할 수 있다. 이 개인 실습은 저장소의 공개 범위나 보호 설정을 바꾸지 않고 진행한다.

### 2단계: 버그를 재현해 Issue로 등록하기

```bash
memo done abc
memo done
```

첫 명령은 `ValueError: invalid literal for int() with base 10: 'abc'`로, 두 번째는 `IndexError: list index out of range`로 끝난다. 두 경우 모두 짧은 안내와 종료 코드 1을 기대한다. 버그 보고 양식에 재현 명령, 기대와 실제 결과, 환경을 적고 민감한 정보가 없는지 살핀다. bug Label과 생성된 Issue 번호를 확인한다.

### 3단계: 정수가 아닌 입력 처리하기

`git switch -c fix/done-id`로 작업 Branch를 만든다. `src/memo.py`의 main 함수 위에 아래 함수를 추가한다.

```python
def parse_id(text):
    try:
        return int(text)
    except ValueError:
        return None
```

main의 done 처리 부분에서 `if done(memos, int(argv[2])) is None:` 한 줄을 다음 코드로 바꾼다. 그 아래의 기존 처리 코드는 유지한다.

```python
        memo_id = parse_id(argv[2])
        if memo_id is None:
            print("error: id must be a number", file=sys.stderr)
            return 1
        if done(memos, memo_id) is None:
```

`tests/test_memo.py`에서 memo 모듈의 import 목록에 parse_id를 추가하고 다음 테스트를 넣는다.

```python
def test_parse_id():
    assert parse_id("3") == 3
    assert parse_id("abc") is None
```

```bash
python -m pytest -q
git diff
git add src/memo.py tests/test_memo.py
git commit
git push -u origin fix/done-id
```

`4 passed`와 두 파일의 변경을 확인한 뒤 Commit한다. 편집기에서 다음과 같이 적는다.

```text
fix: done에 숫자가 아닌 번호를 주면 오류 메시지 출력

int() 변환 실패로 Traceback이 나던 문제를 parse_id로 막는다.

Closes #2
```

### 4단계: PR에서 누락된 입력을 검토하고 반영하기

Compare & pull request에서 base를 main, compare를 fix/done-id로 선택한다. PR 본문의 관련 Issue에 `Closes #2`를 채우고 확인한 항목만 체크해 PR #3을 연다. Files changed의 `argv[2]` 줄에 “번호가 없으면 IndexError가 납니다. 인자 개수를 먼저 확인하면 어떨까요?”라는 의견을 Comment로 남긴다. 본인이 작성한 PR은 직접 승인할 수 없다.

번호가 빠졌을 때도 같은 안내를 출력하도록 `memo_id = parse_id(argv[2] if len(argv) > 2 else "")`로 바꾼다. test_parse_id에 `assert parse_id("") is None`을 추가한다. 이 단계까지 반영한 두 파일을 `~/ch08/solution/`과 비교한다.

```bash
memo done abc
echo "$?"
memo done
echo "$?"
python -m pytest -q
git diff
```

두 경우 모두 `error: id must be a number`와 종료 코드 1이 나오고 테스트 네 개가 통과해야 한다. 두 파일에 의도한 변경만 있는지 확인한 뒤 같은 Branch에 올린다.

```bash
git add src/memo.py tests/test_memo.py
git commit -m "fix: 번호 없이 done을 실행해도 오류 메시지 출력"
git push
```

### 5단계: PR 병합과 Branch 정리

필수 검사와 리뷰를 마친 뒤 Create a merge commit 방식으로 병합한다. PR #3에서 Issue #2로 연결되는지, Issue가 Closed인지 확인한다.

```bash
git switch main && git pull --ff-only
git log --oneline --graph -4
```

병합 Commit과 수정 Commit 두 개가 보이면 로컬 작업 Branch를 `git branch -d fix/done-id`로 정리한다. 원격에도 해당 실습 Branch가 남아 있고 다른 사람이 쓰지 않는 경우에만 `git push origin --delete fix/done-id`로 정리한다.

### 6단계: 줄별 변경 확인

```bash
git blame -L 40,43 src/memo.py
git show --stat --format="%h %an %s" d144853
```

제공된 소스에서 parse_id 본문은 40~43행이다. 내 파일에서 줄 번호가 다르면 범위를 조정하고, d144853 대신 첫 번째 명령으로 찾은 실제 Hash를 쓴다. 첫 번째 수정 Commit에서 소스와 테스트가 함께 바뀌었는지 살펴본다.

### 7단계 미션: Projects 보드로 진행 관리하기

1. 본인 계정의 Projects에서 보드를 만들고 memo-cli 저장소를 연결한다. Status를 기준으로 열을 나눈다.
2. 메모 삭제 명령 제안, 검색 예시 추가, 빈 검색어 처리 오류를 각각 Issue로 등록하고 enhancement, documentation, bug Label과 담당자를 지정한다.
3. 세 Issue를 보드에 추가하고 발표 준비용 Draft 카드도 만든다. 저장소를 연결해도 기존 Issue가 모두 자동으로 들어오지는 않는다.
4. [Workflows](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations)에서 Item closed가 Status를 Done으로 바꾸도록 설정됐는지 확인한다.
5. 최신 main에서 새 Branch를 만들어 README에 검색 예시를 추가하고 Commit한 뒤 push한다. 검색 예시가 Issue #5라면 PR 본문에 `Closes #5`를 적고 main에 병합한다.
6. Issue가 닫히고 해당 카드가 Done으로 이동하는지 확인한다. 로컬에서도 `git switch main`과 `git pull --ff-only`로 최신 상태를 받는다.

## 자주 만나는 오류

| 증상 | 확인할 내용 |
|---|---|
| New issue에 양식이 없음 | 기본 Branch의 양식 파일 경로와 name, about을 확인한다. |
| 자기 PR을 승인할 수 없음 | Comment로 의견을 남긴다. 승인이 필요하면 권한이 있는 동료에게 검토를 요청한다. |
| Merging is blocked | PR에 표시된 필수 검사와 리뷰 요건을 충족한다. |
| Issue가 열려 있음 | 실제 번호, PR 본문의 키워드와 병합 대상이 기본 Branch인지 확인한다. |
| 카드가 이동하지 않음 | 프로젝트에 Issue가 추가됐는지, Item closed 설정이 맞는지 확인한다. |
| push가 거부됨 | fetch 후 로컬과 원격 이력의 차이를 확인하고 변경을 통합한다. |
| git branch -d가 거부됨 | 병합 방식과 main에 반영된 변경을 확인한다. |
