# 3강 리눅스에서 프로그램 설치하고 실행하기: memo-cli를 어디서나 실행하기

3강 "따라 해 보기"의 실행 순서다. 2강 미션에서 `src`·`tests`로 정리한 `~/projects/memo-cli`를 사용한다. 실습 VM에 apt로 도구를 설치하고, venv에 pytest를 설치해 테스트하고, 실행 권한과 PATH를 맞춰 어느 디렉터리에서나 `memo`로 실행한다. 이어서 환경 변수, Redirection과 Pipe, Background Process를 다루고, 마지막 미션에서 네 가지 실행 오류의 원인과 해결 방법을 설명한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | bash 5.2, Python 3.12, python3-venv, curl, pytest 8.3 (requirements.txt로 설치) |
| 앞 강의 결과 | 2강 미션의 `~/projects/memo-cli` (`README.md`, `TODO.txt`, `src/memo.py`, `tests/test_memo.py`) |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `memo-cli/requirements.txt` | 준비, 2 | `pytest==8.3.4`. `~/projects/memo-cli`에 복사한다 |
| `memo-cli/pytest.ini` | 준비, 2 | `pythonpath = src`, `testpaths = tests`. `~/projects/memo-cli`에 복사한다 |
| `memo-cli/README.md`, `memo-cli/TODO.txt`, `memo-cli/src/memo.py`, `memo-cli/tests/test_memo.py` | 쓰지 않음 | 2강 미션을 마친 memo-cli와 같은 파일 |
| `break_env.sh` | 8 | 오류 메시지와 진단 질문 네 개를 보여 주는 연습 문제 |

## 실행 순서

### 준비: 실습 파일 받기

2강의 실습 VM에서 같은 Bash 세션을 사용한다. `~/oss-basic/ch03-install-run`에 제공 자료가 있는지 확인한다. 저장소를 처음 받을 때만 홈에서 `git clone https://github.com/nam-jaehyun/oss-basic`을 실행한다.

`~/ch03`은 새로 만들 폴더다. 기존 작업이나 같은 이름의 설정 파일이 있다면 덮어쓰지 않고 별도의 실습 환경을 사용한다. 명령은 한 줄씩 실행하고 오류가 나면 원인을 확인한 뒤 계속한다.

```bash
cp -r ~/oss-basic/ch03-install-run ~/ch03
cd ~/ch03/memo-cli
cp requirements.txt pytest.ini ~/projects/memo-cli/
ls ~/projects/memo-cli
cd
```

목록에는 `README.md`, `TODO.txt`, `pytest.ini`, `requirements.txt`, `src`, `tests`가 보인다.

### 1단계: apt로 tree 설치하기

실습 VM에서 허용된 경우에만 관리 권한을 사용한다. tree가 이미 설치되어 있으면 마지막 줄만 실행한다.

```bash
sudo apt update
sudo apt install tree python3-venv curl
tree -L 2 -I .venv ~/projects/memo-cli
```

프로젝트 루트와 src, tests 안에 파일이 총 여섯 개 있다. 그중 두 개는 `src/memo.py`와 `tests/test_memo.py`다.

### 2단계: venv에 pytest 설치하고 테스트 실행하기

```bash
cd ~/projects/memo-cli
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
deactivate
```

pytest 8.3.4가 설치되고 두 테스트가 통과하면 `2 passed`가 보인다. 의존 패키지의 버전과 실행 시간은 달라질 수 있다.

### 3단계: 소유자에게 실행 권한 주기

새 실습 폴더의 메모 파일을 사용한다. 메모 번호는 빈 목록에서 시작한 예다.

```bash
export MEMO_FILE="$HOME/ch03/memos.json"
ls -l src/memo.py
chmod u+x src/memo.py
ls -l src/memo.py
./src/memo.py add 장보기
./src/memo.py add 과제 제출
```

권한이 `-rw-r--r--`였다면 `-rwxr--r--`로 바뀐다. 두 명령은 각각 `added 1`, `added 2`를 출력한다.

### 4단계: 심볼릭 링크와 PATH

자신이 관리하는 `~/bin`을 사용한다. `~/bin/memo`가 이미 있으면 `ls -l ~/bin/memo`로 대상을 확인한다. 같은 파일을 가리키면 링크 생성은 건너뛰고 다른 파일이면 실습을 중단해 환경을 확인한다.

```bash
mkdir -p ~/bin
ln -s ~/projects/memo-cli/src/memo.py ~/bin/memo
which memo
export PATH="$HOME/bin:$PATH"
hash -r
which memo
cd /tmp
memo list
```

첫 which의 결과는 기존 PATH에 따라 다르다. 두 번째 결과가 `/home/student/bin/memo`인지 확인한 뒤 목록에서 장보기와 과제 제출을 찾는다.

### 5단계: 환경 변수로 메모 파일 바꾸기

```bash
MEMO_FILE="$HOME/ch03/test.json" memo add 임시 메모
memo list
export MEMO_FILE="$HOME/ch03/test.json"
memo list
export MEMO_FILE="$HOME/ch03/memos.json"
```

첫 줄의 설정은 한 번만 적용된다. 첫 목록에는 원래 두 메모가, 두 번째 목록에는 임시 메모가 보인다. 마지막 명령으로 원래 실습 파일을 다시 선택한다.

### 6단계: 결과와 오류를 나눠 저장하고 Pipe로 거르기

```bash
cd ~/projects/memo-cli
memo list | grep 과제
memo list > memos.txt
memo list | wc -l
memo done abc 2> error.log
tail -n 1 error.log
```

grep은 `2 [ ] 과제 제출`, wc는 `2`를 출력한다. 메모 번호 자리에 abc를 주면 error.log의 마지막 줄에 `ValueError: invalid literal for int() with base 10: 'abc'`가 보인다.

### 7단계: 실습 VM 안에서 개발 서버 실행하기

실습용 소스만 있는 src를 사용한다. 기본 포트 8000이 비어 있는지 확인한다.

```bash
python3 -m http.server -b 127.0.0.1 -d src >http.log 2>&1 &
jobs -l
curl -sS http://127.0.0.1:8000/ | head -n 2
pgrep -af http.server
```

서버가 시작되면 curl이 HTML 첫 두 줄을 보여 준다. `jobs -l`에서 직접 실행한 서버의 작업 번호와 PID를 대조한다. 이 서버가 1번인 경우에만 `kill %1`을 쓴다. 실제 작업 번호가 다르면 그 번호로 바꾼다. 서버가 시작되지 않으면 http.log를 확인한다.

### 8단계 미션: 실행 오류 진단하기

`bash ~/ch03/break_env.sh`로 네 문제를 읽고 각각 어떤 명령으로 원인을 확인할지, 무엇을 고칠지 설명한다. 다음 순서로 정상 동작을 확인한다.

```bash
cd /tmp
memo list
cd ~/projects/memo-cli
source .venv/bin/activate
python -m pytest
deactivate
```

메모 두 개가 보이고 두 테스트가 통과하는지 확인한다.

## 자주 만나는 오류

| 메시지 (일부) | 원인 | 해결 |
|---|---|---|
| `Could not open lock file … are you root?` | sudo 없이 apt 실행 | 관리 권한과 허용 범위 확인 |
| `error: externally-managed-environment` | 시스템 Python에 pip 설치 | venv를 만들고 그 안에서 |
| `ln: failed to create … File exists` | 대상 경로가 이미 존재함 | `ls -l ~/bin`으로 확인 |
| `OSError: [Errno 98] Address already in use` | 같은 포트의 서버가 실행 중 | 사용 중인 포트를 확인하고 다른 포트 선택 |
| `ValueError: invalid literal for int()` | done 뒤에 숫자가 아닌 값 | memo list로 번호 확인 |
