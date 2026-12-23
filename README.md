# oss-basic

「오픈소스SW기초」 강의의 "따라 해 보기" 실습 파일 저장소입니다. 슬라이드에는 명령과 확인할 출력만 싣고, 실습에 쓰는 파일과 단계별 실행 순서는 이 저장소에 둡니다.

학기 내내 명령줄 메모 도구 memo-cli 하나를 키워 갑니다. Python 파일 두 개와 짧은 README뿐인 memo-cli를 리눅스에서 정리하고 실행한 뒤, Git으로 기록하고, GitHub에서 Issue와 Pull Request로 고치고, 라이선스와 기여 안내를 갖추고, CI와 Docker Image, Release까지 붙여 다른 사람이 쓰고 기여할 수 있는 오픈소스 프로젝트로 만듭니다.

실습 VM의 홈 디렉터리에서 받아 `~/oss-basic`에 둡니다.

```bash
cd ~
git clone https://github.com/nam-jaehyun/oss-basic
```

강의마다 그 주의 폴더를 홈 아래 `~/chNN`으로 복사해 쓰므로, 실습 중에 파일을 고쳐도 저장소는 그대로 남습니다. 다음 주에는 `git -C ~/oss-basic pull --ff-only`로 새 파일을 받습니다. 복사할 위치는 기존 파일과 겹치지 않게 정합니다.

```bash
cp -r ~/oss-basic/ch03-install-run ~/ch03
```

## 강의별 폴더

| 폴더 | 강의 | 내용 | 환경 |
|---|---|---|---|
| [ch02-linux-basics](ch02-linux-basics/) | 2강 리눅스 첫걸음: Terminal과 파일 | SSH 접속과 Prompt, 디렉터리 이동, mkdir·touch, cp·mv·rm, nano, Tab·↑·Ctrl-C, 받은 memo-cli 파일을 `~/projects/memo-cli` 구조로 정리 | Ubuntu 24.04 VM |
| [ch03-install-run](ch03-install-run/) | 3강 리눅스에서 프로그램 설치하고 실행하기 | apt로 tree 설치, venv와 pytest, chmod와 Shebang, `~/bin`과 PATH, 환경 변수 MEMO_FILE, Redirection과 Pipe, Background Process와 kill, 실행 오류 진단하기 | Ubuntu 24.04 VM |
| [ch04-markdown-docs](ch04-markdown-docs/) | 4강 Markdown과 기술 문서 | cmark-gfm으로 HTML 변환, 기본 문법·줄바꿈·이스케이프, 확장 문법(표, 작업 목록, 각주), memo-cli README 다시 쓰기, 브라우저로 보기, 팀 프로젝트 계획서, 망가진 문서 고치기 | Ubuntu 24.04 VM |
| [ch05-git-basics](ch05-git-basics/) | 5강 Git 기초: 저장소와 Commit | git config, init과 .gitignore, 첫 Commit, status·diff, restore, reset --soft, 실수 세 가지 되돌리기 | Ubuntu 24.04 VM |
| [ch06-git-branch-merge](ch06-git-branch-merge/) | 6강 Git Branch와 Merge | feature Branch로 search 명령 개발, Fast-forward와 3-way Merge, 충돌 해결, Rebase, Revert와 Tag, detached HEAD, Stash, README 충돌 해결과 v0.2.0 | Ubuntu 24.04 VM |
| [ch07-github-remote](ch07-github-remote/) | 7강 GitHub와 원격 저장소 | SSH 키 등록, remote add와 push, 팀원 역할의 두 번째 복제본, fetch와 pull, 거부된 push와 pull 충돌, 원격 Branch, 복제본에서 Pull Request 보내기 | Ubuntu 24.04 VM, GitHub 계정 |
| [ch08-issue-review](ch08-issue-review/) | 8강 오픈소스 협업: Issue와 코드 리뷰 | Issue와 PR Template, 버그 Issue 등록, Closes #2로 연결, PR 리뷰와 후속 Commit, Merge와 Branch 정리, git blame, Projects 보드 | Ubuntu 24.04 VM, GitHub 계정 |
| [ch09-license-contributing](ch09-license-contributing/) | 9강 오픈소스 라이선스와 기여 절차 | 원본 MIT 고지 확인과 SPDX 헤더 추가, pip-licenses로 의존 Package 점검, dist-info의 라이선스 원문, CONTRIBUTING, v0.3.0 Tag와 Release, 실제 저장소의 라이선스 조사 | Ubuntu 24.04 VM, GitHub 계정 |
| [ch10-github-actions-ci](ch10-github-actions-ci/) | 10강 GitHub Actions로 CI 자동화 | hello Workflow, Python 3.11~3.13 Matrix로 pytest를 실행하는 ci.yml, 일부러 실패하는 PR과 수정, python:3.11 Container에서 재현, 필수 검사와 CI 배지 | Ubuntu 24.04 VM, GitHub 계정, docker.io(6단계에서 설치) |
| [ch11-docker-packaging](ch11-docker-packaging/) | 11강 Docker로 패키징하기 | docker 그룹 확인과 hello-world, nginx Container와 logs·exec, memo-cli Image 빌드, Volume에 메모 남기기, Layer 순서에 따른 빌드 시간, .dockerignore와 Build Context, README에 Docker 실행 절 | Ubuntu 24.04 VM, Docker, GitHub 계정 |
| [ch12-compose-release](ch12-compose-release/) | 12강 Docker Compose와 배포 자동화 | Flask 웹판과 MySQL을 compose.yaml로 실행, curl로 API 호출, logs·exec, Volume 유지, 수동 중지와 restart 정책, release.yml PR, v0.4.0 Tag로 CLI Image와 Release 발행, 검증한 버전으로 복귀 | Ubuntu 24.04 VM, Docker, GitHub 계정 |

1강 「오픈소스 소프트웨어의 이해」의 실습은 웹 브라우저로 실제 저장소와 memo-cli를 살펴보는 것이라 폴더가 없습니다. 7강 폴더에는 README만 있습니다. 7강 실습은 각자 GitHub에 만든 memo-cli 저장소와 그 두 번째 복제본으로 진행하므로 복사할 파일이 없습니다.

## 예제 프로젝트 memo-cli

[`memo-cli/`](memo-cli/)는 학기를 시작할 때의 memo-cli입니다. 이 폴더에는 `memo.py`, `test_memo.py`, 짧은 `README.md`가 있습니다. 1강에서는 허락 조건을 알 수 없는 가상의 독립 저장소로 가정합니다. 실제 배포 묶음에는 최상위 [MIT 라이선스](LICENSE)가 적용됩니다. 1강에서 이 상태를 진단하고, 2강부터 강의마다 각자의 `~/projects/memo-cli`를 고쳐 갑니다.

| 명령 | 하는 일 |
|---|---|
| `python3 memo.py add <텍스트>` | 메모를 추가한다 |
| `python3 memo.py list` | 메모 목록을 본다 |
| `python3 memo.py done <번호>` | 메모를 완료로 표시한다 |

메모는 `~/.memo.json`에 저장하고, 환경 변수 `MEMO_FILE`이 있으면 그 파일에 저장합니다.

학기 동안 memo-cli가 바뀌는 순서는 다음과 같습니다.

| 강의 | memo-cli에 생기는 것 |
|---|---|
| 2강 | `~/projects/memo-cli` 아래 `src/memo.py`, `tests/test_memo.py`, `README.md`, `TODO.txt` 구조 |
| 3강 | `requirements.txt`(pytest), `pytest.ini`, `.venv`, `~/bin/memo` 링크 |
| 4강 | 소개·설치·사용법·테스트·할 일·라이선스 절을 갖춘 README |
| 5강 | Git 저장소와 `.gitignore`, 첫 Commit과 TODO 변경 Commit |
| 6강 | search 명령, Tag v0.1.0, v0.2.0 |
| 7강 | GitHub의 `<id>/memo-cli` 원격 저장소와 원본 MIT 고지 |
| 8강 | Issue·PR Template, done 번호 검사(parse_id) |
| 9강 | 기존 MIT LICENSE 확인, SPDX 헤더, CONTRIBUTING.md, Release v0.3.0 |
| 10강 | CI Workflow(ci.yml), 대소문자를 무시하는 search, CI 배지 |
| 11강 | Dockerfile, .dockerignore |
| 12강 | Flask 웹판, compose.yaml, release.yml, Release v0.4.0과 ghcr.io Image |

몇몇 강의 폴더에는 그 강의를 시작할 때(또는 한 단계를 마쳤을 때)의 memo-cli 복사본이 `memo-cli/`로 들어 있습니다. 실습에서는 각 폴더 README가 가리키는 파일만 복사해 씁니다.

## 실습 환경

- 실습 VM은 Ubuntu 24.04 LTS 한 대입니다. 사용자 이름은 `student`, 컴퓨터 이름은 `ossw`이며, 슬라이드의 Prompt는 `student@ossw:~$`입니다.
- 자기 컴퓨터의 Hypervisor(VirtualBox, VMware, UTM, Hyper-V 등)나 Cloud의 VM으로 만들고, 내 컴퓨터의 Terminal에서 SSH로 접속합니다.
- 7강부터는 GitHub 계정이 필요합니다. 슬라이드와 README의 `<id>`는 자기 GitHub 계정 이름으로 바꿉니다.
- 강의별 기준 환경은 다음과 같습니다.

| 폴더 | 기준 환경 |
|---|---|
| ch02 | Ubuntu 24.04, bash 5.2, nano 7.2 |
| ch03 | Ubuntu 24.04, bash 5.2, Python 3.12, pytest 8.3 |
| ch04 | Ubuntu 24.04, cmark-gfm 0.29.0.gfm.6 |
| ch05 | Ubuntu 24.04, git 2.43.0 |
| ch06 | Ubuntu 24.04, git 2.43.0, Python 3.12 |
| ch07 | Ubuntu 24.04, git 2.43.0, OpenSSH 9.6 |
| ch08 | Ubuntu 24.04, git 2.43.0, Python 3.12 |
| ch09 | Ubuntu 24.04, git 2.43.0, Python 3.12, pip-licenses |
| ch10 | Ubuntu 24.04, git 2.43.0, Python 3.11~3.13, pytest 8.3.4 |
| ch11 | Ubuntu 24.04, Docker Engine 28 이상, python:3.12-slim, nginx:stable |
| ch12 | Ubuntu 24.04, Docker Engine 28 이상, Docker Compose 2.40.3, mysql:8.4 |

## 주의

- **비밀값 보호** GitHub Personal Access Token, SSH Private Key(`~/.ssh/id_ed25519`), `.env` 파일은 저장소에 Commit하지 않습니다. 12강에서는 `.env`가 Git 추적에서 제외됐는지 확인한 뒤 빈 양식을 복사하고 두 값을 다르게 정합니다.
- **공개 키 등록** GitHub에는 `~/.ssh/id_ed25519.pub`(공개 키)만 붙여 넣습니다.
- **리뷰와 병합** 8강 개인 실습에서는 자기 PR에 Comment로 의견을 남깁니다. 팀 저장소에서는 기존 보호 규칙에 따라 필요한 승인과 검사를 마친 뒤 병합합니다.
- **docker 그룹** root로 실행되는 데몬에 접근하면 사실상 관리자 권한이 생깁니다. 개인 전용 실습 VM에서만 설정합니다.
- **접속 범위** Docker Engine 28 이상에서 실습 포트를 `127.0.0.1`에 연결하고 같은 VM에서 접속합니다.
- Commit Hash, Image ID, Container ID, PID, 시각, 빌드 시간, IP 주소는 실행할 때마다, 사람마다 다릅니다. Package 버전에 따라 출력 모양이 조금 다를 수 있습니다.

## License

[MIT License](LICENSE)

1강의 라이선스 진단은 별도로 전달받은 가상의 독립 저장소를 대상으로 합니다. 이 저장소의 실습 자료는 최상위 LICENSE를 따릅니다. 실습에 필요한 숨김 파일(.gitignore, .github, .dockerignore, .env.example 등)도 함께 복사합니다.
