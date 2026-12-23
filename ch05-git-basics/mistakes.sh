#!/bin/bash
# 5강 미션. 새 복제본에서 세 가지 변경을 만들어 복원을 연습한다.
set -eu
src="$HOME/projects/memo-cli"
dest="$HOME/ch05/practice"
if [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "연습 경로가 이미 있습니다. 기존 작업을 확인하세요." >&2
    exit 1
fi
[ -d "$src/.git" ] && [ "$(git -C "$src" branch --show-current)" = main ] &&
    [ "$(git -C "$src" rev-list --count HEAD)" = 2 ] &&
    [ -z "$(git -C "$src" status --porcelain)" ] || {
    echo "6단계까지 마치고 main의 두 Commit과 작업 상태를 확인하세요." >&2
    exit 1
}
mkdir "$dest"
git clone --no-local --single-branch --branch main "$src" "$dest"
cd "$dest"
git remote remove origin
for file in README.md src/memo.py; do
    [ -f "$file" ] && [ ! -L "$file" ] || exit 1
done
[ ! -e secret.txt ] && [ ! -L secret.txt ] || exit 1
git config --local user.name "Kim Student"
git config --local user.email "student@example.com"
echo "테스트 중" >> README.md
git add README.md
git commit -qm "임시 Commit"
outside=$(mktemp -d "$HOME/ch05/mission-files.XXXXXX")
meantarget="$outside/memo.py"
mv src/memo.py "$meantarget"
echo "연습용 데이터" > secret.txt
git add secret.txt
echo "연습 저장소: $dest"
