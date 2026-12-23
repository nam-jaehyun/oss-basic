# 7강 GitHub와 원격 저장소: memo-cli를 GitHub에 올리고 주고받기

7강 "따라 해 보기"의 실행 순서다. GitHub에 memo-cli 저장소를 만들어 올리고, 같은 VM의 두 번째 복제본(`~/team/lee`)을 팀원 Lee로 삼아 Commit을 주고받는다. fetch와 pull, 거부된 push와 pull 충돌, 원격 Branch를 다루고, 마지막 미션에서 팀원 복제본의 Branch로 내 저장소에 Pull Request를 보내 Merge한다. 단계마다 `git status`의 ahead, behind 표시로 지금 상태를 확인한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | git 2.43.0, OpenSSH 9.6 |
| 계정 | GitHub 계정. 아래의 `<id>`는 자기 GitHub 계정 이름으로 바꾼다 |
| 앞 강의 결과 | 6강의 `~/projects/memo-cli` 저장소 (Tag v0.1.0, v0.2.0) |

## 실습 준비

본인이 관리하는 신뢰할 수 있는 개인 VM에서만 진행한다. Kim과 Lee는 같은 GitHub 계정으로 인증하고 각자 다른 폴더에서 작업한다. 아래 명령은 단계별로 한 줄씩 확인하며 실행한다. `<id>`는 꺾쇠까지 포함해 본인 계정명으로 바꾼다. 이 실습에서는 같은 저장소 안의 Branch로 PR을 보내므로 별도 Fork는 필요 없다.

### 1단계: SSH 키를 등록하고 인증 확인하기

Kim의 저장소에만 pull 방식을 설정한다. 개인 키나 공개 키가 이미 있으면 덮어쓰지 않는다.

```bash
git -C ~/projects/memo-cli config pull.rebase false
ls -la ~/.ssh
```

기본 경로에 `id_ed25519`와 `id_ed25519.pub`가 모두 없을 때만 새 키를 만든다. 키를 보호할 긴 암호를 설정한다.

```bash
ssh-keygen -t ed25519 -C "student@example.com"
```

본인 키 쌍의 공개 키만 확인한다. 첫 접속 시 호스트 키 지문이 [GitHub 공식 지문](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) 중 같은 알고리즘의 값과 일치할 때만 연결을 승인한다. 다르면 중단한다.

```bash
cat ~/.ssh/id_ed25519.pub
ssh -T git@github.com
```

아직 인증할 키가 등록되지 않았다면 `Permission denied (publickey)`가 나올 수 있다. GitHub의 Settings → SSH and GPG keys → New SSH key에서 인증용 키로 공개 키 한 줄만 등록한다. 개인 키와 암호는 공유하지 않는다. 이미 본인 계정으로 인증된다면 등록을 반복하지 않는다.

```bash
ssh -T git@github.com
```

[SSH 연결 확인](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection)에서 본인 계정명과 인증 성공 문구가 나오는지 본다. GitHub는 셸 접속을 제공하지 않으므로 성공 메시지가 나와도 종료 코드는 1이다.

### 2단계: 원본 고지를 포함하고 빈 저장소에 push하기

Kim의 main이 6강을 마친 상태인지 확인한다. 작업 트리가 깨끗하고 origin이 없으며, 두 Tag가 있어야 한다. 공유할 이력과 Tag에 비밀값, 개인 정보, 공개하면 안 되는 작성자 이메일 등이 있다면 올리지 않는다. 실습 묶음 최상위의 MIT 저작권과 허락 고지를 그대로 포함한다. 기존 LICENSE가 있다면 덮어쓰지 말고 내용을 먼저 비교한다.

```bash
cd ~/projects/memo-cli
git status
git remote -v
git tag
git log --format=fuller --stat main v0.1.0 v0.2.0
```

LICENSE가 없는 실습 프로젝트에서 다음과 같이 원본 파일을 추가한다. 경로는 실습 묶음을 둔 위치에 맞춘다. 변경 내용을 확인하고 LICENSE만 추가됐을 때 Commit한다.

```bash
cp -n ~/oss-basic/LICENSE ./LICENSE
git add LICENSE
git diff --staged
git commit -m "원본 MIT 고지 포함"
```

본인 계정에서 New repository로 빈 `memo-cli`를 만든다. README, License, .gitignore 자동 생성을 선택하지 않는다. 다른 용도로 쓰는 저장소와 이름이 겹치면 새 이름을 정하고 모든 원격 주소에도 적용한다. GitHub에서 저장소 주소와 공개 범위를 확인한다.

```bash
git remote add origin git@github.com:<id>/memo-cli.git
git push -u origin main
git push origin v0.1.0 v0.2.0
git status
```

확인: push가 `* [new branch]      main -> main`과 `branch 'main' set up to track 'origin/main'.`을 출력하고, Tag push는 `v0.1.0`, `v0.2.0` 두 개를 올린다. `git status`는 `Your branch is up to date with 'origin/main'.`이다. GitHub 저장소 화면을 새로 고쳐 파일과 Commit 수, Tag 두 개가 보이면 된다.

### 3단계: 두 번째 복제본에서 팀원처럼 Commit하기

```bash
mkdir -p ~/team && cd ~/team  # lee 경로가 아직 없어야 한다
git clone git@github.com:<id>/memo-cli.git lee
cd lee
git config user.name "Lee Partner"
git config user.email "lee@example.com"
echo '- 메모 태그 붙이기' >> TODO.txt
git commit -am "TODO에 태그 기능 추가"
git push
```

확인: clone이 `Cloning into 'lee'...`를 출력하고, push가 `main -> main`으로 끝난다. `git config`에 `--global`을 빼면 그 저장소에만 적용되므로, 한 VM에서 두 사람의 Commit을 구분할 수 있다. Hash는 사람마다 다르다.

### 4단계: fetch로 확인하고 합치기

```bash
cd ~/projects/memo-cli
git status
git fetch
git status
git diff main origin/main --stat
git merge origin/main
```

확인: fetch 전의 `git status`는 `up to date`라고 말한다. fetch 뒤에는 `Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.`가 나오고, diff는 `TODO.txt | 1 +`, merge는 `Fast-forward`다. 같은 결과를 `git pull` 한 번으로 얻을 수 있다.

### 5단계: 거부된 push와 pull 충돌 해결하기

```bash
cd ~/team/lee
echo '- 메모를 파일로 백업' >> TODO.txt
git commit -am "백업 항목 추가" && git push
cd ~/projects/memo-cli
echo '- 메모를 클라우드에 백업' >> TODO.txt
git commit -am "백업 항목 추가: 클라우드"
git push
git pull
nano TODO.txt
git add TODO.txt && git commit --no-edit
.venv/bin/python -m pytest -q
# 세 테스트 통과 후
git push
```

nano에서 태그 기능 항목을 보존하고 두 백업 항목을 합쳐 충돌 표시를 없앤다. 해결한 줄의 예는 `- 메모를 파일이나 클라우드에 백업`이다.

확인: Kim의 첫 push가 `! [rejected]        main -> main (fetch first)`로 거부되고, pull이 `CONFLICT (content): Merge conflict in TODO.txt`를 출력한다. 해결한 Commit은 `Merge branch 'main' of github.com:<id>/memo-cli`이고, 마지막 push가 성공한다. Lee 쪽에서도 `git -C ~/team/lee pull --ff-only`로 main을 맞춘다.

### 6단계: 원격 Branch 올리고 지우기

```bash
cd ~/projects/memo-cli
git switch -c feature/sort
sed -i 's/- 메모 정렬/- 메모 정렬 (진행 중)/' TODO.txt
git commit -qam "정렬 작업 시작"
git push -u origin feature/sort
cd ~/team/lee
git fetch
cd ~/projects/memo-cli
# 다른 사람이 사용하지 않고 로컬에 남아 있는 실습용 Branch만 정리한다.
git switch main && git push origin --delete feature/sort
cd ~/team/lee
git fetch --prune
git branch -r
```

확인: Lee의 fetch에 `* [new branch]      feature/sort -> origin/feature/sort`가 보인다. 마지막 `git branch -r`에 `origin/HEAD -> origin/main`과 `origin/main`만 있고 `origin/feature/sort`가 없으면 정리된 것이다. Kim의 로컬 `feature/sort`에는 아직 병합하지 않은 작업이 남아 있다.

### 7단계 미션: 팀원 복제본에서 Pull Request 보내기

```bash
cd ~/team/lee
git switch main && git pull --ff-only
git switch -c add-lee
mkdir -p contributors
echo "Lee" > contributors/lee.txt
git add contributors/lee.txt
git commit -m "기여자 목록에 Lee 추가"
git push -u origin add-lee
```

GitHub에서 base가 main, compare가 add-lee인지 확인하고 진행한다.

- Compare & pull request → Create pull request
- Files changed 확인 → Merge pull request → Confirm merge

```bash
cd ~/projects/memo-cli
git pull
ls contributors
```

PR의 base와 compare, Files changed의 파일 수, Merge Commit의 위치, Lee 쪽 main의 상태를 확인한다. 끝나면 `~/team/lee`에서도 `git switch main`, `git pull --ff-only`로 맞추고 `git branch -d add-lee`로 지운다.

확인: PR의 Files changed에 `lee.txt` 하나만 보이고, Merge 뒤 Kim 쪽 `ls contributors`가 `lee.txt`를 출력하며 두 복제본의 main이 같아지면 미션을 마친 것이다.

## 자주 만나는 오류

| 메시지 (일부) | 원인 | 해결 |
|---|---|---|
| `Permission denied (publickey)` | SSH 공개 키 미등록 | `.pub`를 GitHub에 등록 |
| `Authentication failed for 'https://…'` | Password에 계정 비밀번호 | PAT 또는 SSH 주소 |
| `! [rejected] … (fetch first)` | 원격에 모르는 Commit | 이력 차이를 확인하고 통합한 뒤 push |
| `Need to specify how to reconcile …` | pull 방법 미설정 | 병합 방식을 쓸 경우 해당 저장소에서 `git config pull.rebase false` |
| `has no upstream branch` | -u 없이 새 Branch push | `git push -u origin 이름` |

SSH 인증 테스트는 성공 시에도 GitHub가 Shell을 제공하지 않으므로 종료 코드 1을 반환한다. 성공 메시지에서 본인의 계정 이름을 확인한다.
