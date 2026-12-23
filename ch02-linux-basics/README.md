# 2강 리눅스 첫걸음: 받은 memo-cli 파일 정리하기

2강 "따라 해 보기"의 실행 순서다. SSH로 실습 VM에 접속해 디렉터리를 둘러보고, 실습 자료를 준비한 뒤 디렉터리와 파일을 만들고, 복사·이동·삭제하고, nano로 편집한다. 마지막 미션에서는 `download/`에 받은 memo-cli 파일을 안내 없이 `~/projects/memo-cli` 구조로 정리한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS, 사용자 `student`, 컴퓨터 이름 `ossw` |
| 도구 | bash 5.2, nano 7.2, git |
| 접속 | 내 컴퓨터의 Terminal과 ssh |

실습 전용 계정에서 시작한다. `~/ch02`와 `~/projects/memo-cli`는 새로 만들 경로다. 기존 자료가 있다면 덮어쓰지 말고 별도의 실습 환경을 준비한다.

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `download/memo.py` | 4, 7 | memo-cli 본체. 4단계에서 `~/ch02/projects/memo-cli/src/`로 옮긴다 |
| `download/test_memo.py` | 7 | memo-cli 테스트 |
| `download/README.md` | 7 | memo-cli의 짧은 README |
| `download/TODO.txt` | 7 | memo-cli 할 일 목록 |
| `download/memo.py.bak` | 7 | 백업 파일. 미션에서 가져오지 않는다 |
| `download/notes.tmp` | 7 | 임시 파일. 미션에서 가져오지 않는다 |

## 실행 순서

### 1단계: SSH로 접속하고 Prompt 확인하기

내 컴퓨터의 Terminal에서 접속한다. `<서버 주소>` 전체를 실습 VM 주소로 바꾼다.

```bash
ssh student@<서버 주소>
whoami
hostname
pwd
```

첫 접속 시 서버 키 지문을 교수자가 제공한 값과 대조한다. 일치할 때만 yes를 입력하고 인증한다. 다르거나 확인할 수 없으면 접속을 중단하고 담당자에게 문의한다.

확인: `whoami`는 `student`, `hostname`은 `ossw`, `pwd`는 `/home/student`를 출력한다. Prompt `student@ossw:~$`의 사용자 이름, 컴퓨터 이름, 위치와 같다.

### 2단계: 디렉터리 둘러보기

```bash
cd /
ls
cd etc
cd ~
cd -
cd
```

확인: `/`의 `ls`에 `bin`, `etc`, `home`, `tmp`, `usr`, `var` 등이 보인다. `cd -`는 직전 위치 `/etc`를 출력하고, `cd ~`와 `cd`는 모두 홈으로 돌아온다. `ls`의 열 배치는 Terminal 창의 폭에 따라 달라진다.

### 3단계: 디렉터리와 파일 만들기

홈에서 시작한다. 제공 파일을 쓰면 `~/oss-basic/ch02-linux-basics/download/`에 예제 파일이 있는지 확인하고 첫 줄의 복제 명령을 건너뛴다. 명령은 한 줄씩 실행하고, 실패하면 다음 단계로 넘어가기 전에 위치와 경로를 확인한다.

```bash
git clone https://github.com/nam-jaehyun/oss-basic
mkdir ch02 && cd ch02
mkdir -p projects/memo-cli/src
touch notes.txt
ls -l
```

확인: clone은 `Cloning into 'oss-basic'...`를 출력한다. `ls -l`의 첫 글자가 `notes.txt`는 `-`(일반 파일), `projects`는 `d`(디렉터리)다. `&&`는 앞 명령이 성공했을 때만 뒤 명령을 실행한다.

### 4단계: 복사, 이동, 이름 바꾸기, 삭제

새로 만든 `~/ch02`에서만 연습한다. 삭제 대상은 직접 만든 사본이다. 복사에 실패하면 중단하고, 삭제 전에 `pwd`와 `ls -la`로 현재 위치와 대상 내용을 확인한다.

```bash
cp ~/oss-basic/ch02-linux-basics/download/memo.py .
cp notes.txt notes-backup.txt
mv notes-backup.txt old-notes.txt
mv memo.py projects/memo-cli/src/
rm old-notes.txt
cp -r projects projects-copy
rm projects-copy
rm -r projects-copy
ls
```

확인: 디렉터리를 `rm`으로 지우면 `rm: cannot remove 'projects-copy': Is a directory` 오류가 나고, `rm -r`로 지워진다. 마지막 `ls`는 `notes.txt  projects`다.

### 5단계: nano로 todo.txt 쓰기

```bash
nano todo.txt
cat todo.txt
wc -l todo.txt
```

nano에서 `오늘 할 일`, `- 리눅스 명령 연습` 두 줄을 입력하고, `^O`, Enter로 저장한 뒤 `^X`로 나간다.

확인: `cat`이 입력한 두 줄을 그대로 출력하고, `wc -l`은 `2 todo.txt`다.

### 6단계: Tab, ↑, Ctrl-C 써 보기

- `cd pro`를 입력하고 Tab을 눌러 `projects/`까지 완성되는지 본 뒤, Enter 없이 Ctrl-C로 줄을 지운다.
- ↑를 눌러 `cat todo.txt`가 나올 때까지 이동한 뒤 명령을 확인하고 실행한다.
- `sleep 100`을 실행하고 Ctrl-C로 중간에 끝내, Prompt가 돌아오는지 확인한다.

### 7단계 미션: memo-cli를 정해진 구조로 정리하기

`~/oss-basic/ch02-linux-basics/download`에서 필요한 파일만 다음 구조로 복사한다. 명령은 스스로 고른다.

- `~/projects/memo-cli` 아래에 `README.md`, `TODO.txt`, `src/memo.py`, `tests/test_memo.py`
- `.bak`과 `.tmp` 파일은 가져오지 않는다.

확인: 다음과 같이 나오면 성공이다. 다음 강의에서도 이 프로젝트를 사용한다.

```text
student@ossw:~/ch02$ cd ~/projects/memo-cli
student@ossw:~/projects/memo-cli$ ls
README.md  TODO.txt  src  tests
student@ossw:~/projects/memo-cli$ ls src/memo.py tests/test_memo.py
src/memo.py  tests/test_memo.py
```

## 자주 만나는 오류

| 메시지 (일부) | 원인 | 해결 |
|---|---|---|
| `No such file or directory` | 이름이나 경로가 틀림 | pwd와 ls로 위치 확인, Tab으로 완성 |
| `Not a directory` | 파일 이름으로 cd 함 | ls -l로 d인지 확인 |
| `Is a directory` | 디렉터리에 기본 rm 사용 | 대상과 내용을 확인하고 사본만 정리 |
| `Permission denied` | 쓸 권한이 없는 곳 (/etc) | 내 홈 아래에서 작업 |
| `Command 'sl' not found` | 명령 이름 오타 | 제안된 이름이나 --help 확인 |
