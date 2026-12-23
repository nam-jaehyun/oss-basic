# 11강 Docker로 패키징하기: memo-cli를 Image 하나로 묶기

11강 "따라 해 보기"의 실행 순서다. Docker 설치를 확인하고 nginx Container로 run, ps, logs, exec, stop, rm을 익힌다. 이어서 memo-cli를 Image로 만들어 Volume에 메모를 남기고 컨테이너에서 pytest를 실행하고, Dockerfile의 명령 순서와 `.dockerignore`에 따라 빌드 시간과 Image가 어떻게 달라지는지 비교한다. 마지막 미션에서 README에 Docker 실행 방법을 쓴다. 개인 실습 VM에서 진행한다. 실습용 이름과 포트, Image 태그, Volume 이름이 이미 사용 중이면 새로운 이름이나 포트를 정해 이후 명령에도 일관되게 적용한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| Docker | Docker Engine 28 이상, BuildKit 권장 (10강 6단계 참고) |
| Image | `hello-world`, `nginx:stable`, `python:3.12-slim` |
| 계정 | GitHub 계정 (미션의 PR) |
| 앞 강의 결과 | 10강의 `~/projects/memo-cli` (search 대소문자 무시, 테스트 5개) |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `Dockerfile` | 4~7 | `python:3.12-slim` 위에 requirements.txt를 먼저 복사해 설치한 뒤 코드를 복사한다. `MEMO_FILE=/data/memo.json`, ENTRYPOINT `python src/memo.py`. memo-cli 루트에 복사한다 |
| `.dockerignore` | 4, 7 | `**`로 전체를 제외하고 `!`로 소스·테스트·pytest 설정·의존 목록·LICENSE만 다시 포함한다 |
| `slow/Dockerfile` | 6 | 코드를 먼저 복사한 뒤 설치하는 순서. 별도 실습 복사본에서 빌드 시간을 비교한다 |

## 실행 순서

### 준비: 실습 파일 받기

```bash
cd ~
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch11-docker-packaging ~/ch11
ls ~/ch11
```

이미 받아 두었다면 clone 대신 `git -C ~/oss-basic pull --ff-only`로 갱신한다. `~/ch11`은 새 경로를 사용한다.

확인: `ls`에 `Dockerfile`, `README.md`, `slow`가 보인다.

### 1단계: Docker 설치를 확인하고 hello-world 실행

10강 6단계의 전용 VM에서 `docker version`으로 서버 버전을 확인한다. root로 실행하는 데몬에서 docker 그룹은 사실상 관리자 권한을 갖는다. 공유 서버의 권한은 관리자에게 문의한다.

```bash
groups
docker run hello-world
docker ps -a --filter ancestor=hello-world \
    --format "{{.ID}}   {{.Image}}   {{.Status}}"
```

확인: 처음에는 `Unable to find image 'hello-world:latest' locally`로 Image를 받은 뒤 `Hello from Docker!`를 출력하고 끝난다. `docker ps -a`에 `Exited (0)` 상태로 남는다. 그룹을 변경했다면 다시 로그인해 확인한다.

### 2단계: nginx Container를 백그라운드로 실행

```bash
docker run -d -p 127.0.0.1:8080:80 --name web nginx:stable
docker ps
curl -fsS http://127.0.0.1:8080/ | head -4
```

확인: `docker run -d`는 Container ID를 출력한다. `docker ps`의 PORTS 열에 `127.0.0.1:8080->80/tcp`, NAMES 열에 `web`이 보이고, curl은 `<title>Welcome to nginx!</title>`가 든 HTML을 받는다.

### 3단계: logs, exec로 살펴보고 정리하기

```bash
docker logs web
docker exec web ls /usr/share/nginx/html
docker exec web cat /etc/os-release | head -1
docker stop web && docker rm web
```

확인: 같은 VM에서 보낸 `"GET / HTTP/1.1" 200` 요청을 로그에서 찾는다. `exec`는 `50x.html`, `index.html`과 `PRETTY_NAME="Debian GNU/Linux 13 (trixie)"` 같은 배포판 정보를 보여 준다. 태그가 가리키는 이미지에 따라 출력은 달라진다. stop과 rm은 각각 `web`을 출력한다. Shell로 들어가려면 `docker exec -it web sh`를 쓴다.

### 4단계: memo-cli의 Image 만들기

10강 미션 후 main을 최신 상태로 맞춘다. `git status`에서 작업 폴더가 깨끗하고 같은 이름의 파일과 Branch가 없는지 확인한다. 아래 두 파일과 빌드 대상에 비밀값이 없는지 확인하고 진행한다.

```bash
cd ~/projects/memo-cli
git status
git switch main
git pull --ff-only
git switch -c docs/docker-run
cp ~/ch11/Dockerfile ~/ch11/.dockerignore .
docker build -t memo-cli .
docker images memo-cli
git add Dockerfile .dockerignore
git commit -m "build: Dockerfile과 .dockerignore 추가"
```

패키지 설치 단계와 최종 태그 `memo-cli:latest`를 확인한다. 빌더에 따라 진행 표시가 다르며 캐시를 사용하면 설치 로그 대신 CACHED가 보일 수 있다. 표시 크기와 실제 추가 디스크 사용량은 공유 계층 때문에 다를 수 있다.

### 5단계: memo-cli Container로 메모 쓰고 테스트하기

`docker volume ls`로 `memo-data`가 아직 없는지 확인한다. 기존 데이터가 있으면 새 이름을 정한다.

```bash
docker run --rm memo-cli add "buy milk"
docker run --rm memo-cli list
docker run --rm -v memo-data:/data memo-cli add "buy milk"
docker run --rm -v memo-data:/data memo-cli add "read docs"
docker run --rm -v memo-data:/data memo-cli done 1
docker run --rm -v memo-data:/data memo-cli list
docker run --rm --entrypoint python memo-cli -m pytest -q
```

확인: `--rm`만 쓰면 `added 1` 뒤의 `list`가 아무것도 출력하지 않는다. Volume `memo-data`를 붙이면 메모가 남아 마지막 `list`가 `1 [x] buy milk`, `2 [ ] read docs`를 출력한다. Image 안의 pytest는 `5 passed`다.

### 6단계: 별도 복사본에서 빌드 시간 비교하기

4단계에서 Commit한 파일 중 실습에 필요한 파일만 새 디렉터리에 복사한다. 아래 명령은 같은 Bash 세션에서 한 줄씩 진행한다. 준비가 실패하면 다음 단계로 넘어가지 않는다.

```bash
demo=$(mktemp -d)
git archive HEAD Dockerfile .dockerignore src/memo.py tests/test_memo.py pytest.ini requirements.txt LICENSE | tar -x -C "$demo"
cp ~/ch11/slow/Dockerfile "$demo/Dockerfile.slow"
cd "$demo"
docker build -t memo-cli:fast .
docker build -f Dockerfile.slow -t memo-cli:slow .
echo "# edit" >> src/memo.py
time docker build -t memo-cli:fast .
time docker build -f Dockerfile.slow -t memo-cli:slow .
```

두 빌드의 real 시간과 설치 단계 캐시 사용 여부를 비교한다. 한 예에서 fast는 2.692초, slow는 7.494초다. fast는 requirements.txt만 먼저 복사해 설치 단계를 재사용한다. slow는 소스까지 먼저 복사하므로 코드만 바뀌어도 설치를 다시 실행한다. 시간은 컴퓨터와 네트워크에 따라 다르다.

### 7단계: .dockerignore의 포함 규칙 비교하기

같은 복사본에서 테스트용 파일 하나만 더 포함해 본다. 실제 저장소의 이력이나 비밀값은 실습에 사용하지 않는다.

```bash
echo sample > sample.txt
docker build -t memo-cli:base .
docker run --rm --entrypoint ls memo-cli:base -1 /app
echo '!sample.txt' >> .dockerignore
docker build -t memo-cli:extra .
docker run --rm --entrypoint ls memo-cli:extra -1 /app
cd ~/projects/memo-cli
```

두 결과에 공통으로 LICENSE, pytest.ini, requirements.txt, src, tests가 나온다. extra에만 sample.txt가 보인다. `**`로 전체를 제외한 뒤 뒤쪽 규칙에서 `!sample.txt`를 지정해 다시 포함했기 때문이다.

### 8단계 미션: README에 Docker 실행 방법 쓰기

4단계의 `docs/docker-run` Branch에서 README에 “Docker로 실행하기” 절을 더한다. 새 이름의 Volume으로 다음 예시를 검증한다.

```bash
docker build -t memo-cli:guide .
docker run --rm -v memo-guide:/data memo-cli:guide add "buy milk"
docker run --rm -v memo-guide:/data memo-cli:guide list
docker run --rm --entrypoint python memo-cli:guide -m pytest -q
```

목록에 `1 [ ] buy milk`가 보이고 테스트가 `5 passed`인지 확인한다. README 변경을 검토해 Commit하고 `git push -u origin docs/docker-run`으로 올린다. PR에 Dockerfile과 .dockerignore, README 변경이 함께 있는지 확인한다. CI가 통과하면 main에 병합한 뒤 `git switch main`과 `git pull --ff-only`로 로컬을 갱신한다.

## 자주 만나는 오류

| 메시지·증상 (일부) | 원인 | 해결 |
|---|---|---|
| `permission denied ... docker.sock` | docker 그룹 미적용 | 개인 VM에서 데몬과 그룹 적용 상태 확인 |
| `port is already allocated` | 호스트 포트를 이미 사용 중 | `-p 127.0.0.1:8081:80`처럼 다른 번호 |
| `Conflict. name "/web" is in use` | 같은 이름의 Container가 남음 | `--name web2`처럼 새 이름 사용 |
| `No such file: /data/memo.json` | /data 디렉터리 없음 | Dockerfile의 `RUN mkdir /data` |
| add한 메모가 사라짐 | 다른 컨테이너에 같은 Volume을 연결하지 않음 | `-v memo-data:/data` |
| 코드를 고쳐도 그대로 | 다시 빌드하지 않음 | docker build 후 run |

Image Tag는 변경될 수 있다. 운영에서 동일한 Base Image가 필요하면 검증한 Registry Digest를 기록하고 Dockerfile의 FROM에 Tag와 Digest를 함께 지정한다.
