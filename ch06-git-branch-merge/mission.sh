#!/bin/bash
# README의 같은 위치에 서로 다른 개발 과제를 추가한다.
set -eu
cd "$HOME/projects/memo-cli"
[[ "$(git rev-parse --show-toplevel)" == "$PWD" &&
   "$(git branch --show-current)" == main &&
   -z "$(git status --porcelain)" &&
   "$(git rev-parse --verify refs/tags/v0.1.0^{commit})" == "$(git rev-parse HEAD)" &&
   -f README.md && ! -L README.md &&
   "$(grep -Fxc -- '## 할 일' README.md)" == 1 ]] || {
    echo "6강 8단계까지 마친 깨끗한 main과 README의 할 일 목록을 확인하세요." >&2
    exit 1
}
git ls-files --error-unmatch README.md >/dev/null
git switch -q -c feature/delete
sed -i 's/^## 할 일$/&\n\n- [ ] 번호로 메모 한 개 삭제/' README.md
git add README.md
git commit -qm "할 일에 단일 메모 삭제 추가"
git switch -q main
sed -i 's/^## 할 일$/&\n\n- [ ] 완료한 메모 일괄 정리/' README.md
git add README.md
git commit -qm "할 일에 완료한 메모 일괄 정리 추가"
echo "main과 feature/delete에 서로 다른 과제를 추가했습니다. git merge feature/delete로 합쳐 보세요."
