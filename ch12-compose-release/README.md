# 12강 Docker Compose와 배포 자동화: memo-cli 웹판을 띄우고 v0.4.0 배포하기

12강 "따라 해 보기"의 실행 순서다. feat/web Branch에 memo-cli 웹판(Flask)과 compose.yaml을 넣어 web과 db(MySQL) 두 Service를 함께 띄우고, API 호출, logs·exec, Volume, restart 정책을 확인한다. 이어서 release.yml까지 PR로 합치고 v0.4.0 Tag를 push해 테스트를 통과한 CLI Image를 ghcr.io에 올리고 Release를 만든다. 로컬에서 검증된 CLI 버전으로 복귀하는 절차도 확인한다. 마지막 미션에서 README만 읽고 설치, 실행, 기여까지 할 수 있도록 memo-cli를 마무리한다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| Docker | Docker Engine 28 이상, Compose 2.40.3 예시 (`docker compose version`과 `docker compose up --help`에서 --wait 지원 확인) |
| Image | `mysql:8.4`, `python:3.12-slim` |
| 계정 | GitHub 계정. 아래의 `<id>`는 자기 GitHub 계정 이름으로 바꾼다 |
| 앞 강의 결과 | 11강의 `~/projects/memo-cli` (저장소 최상위의 Dockerfile, CI Workflow) |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `web/app.py` | 1~6 | memo-cli 웹판(Flask). `GET /health`, `GET /memos`, `POST /memos` |
| `web/requirements.txt` | 1, 2 | Flask 3.1.3, PyMySQL[rsa] 1.2.4 (MySQL 8.4 기본 인증에 cryptography가 필요) |
| `web/Dockerfile` | 2 | `python:3.12-slim` 위에 웹판을 올린다 |
| `db/init.sql` | 2, 3, 5 | 첫 시작 때 memos 표를 만들고 메모 `buy milk` 하나를 넣는다 |
| `compose.yaml` | 1~7 | web(`restart: unless-stopped`, 5000번 포트)과 db(`mysql:8.4`, Volume `db-data`, healthcheck) Service |
| `.env.example` | 1 | 비밀번호를 비워 둔 양식. `.env`로 복사해 쓴다. `.env`는 Commit하지 않는다 |
| `.github/workflows/release.yml` | 7, 8 | `v*` Tag push 때 Image를 `ghcr.io/<id>/memo-cli:<Tag>`로 올리고 Release를 만든다. 저장소 최상위의 Dockerfile로 빌드한다 |

## 실행 순서

개인 실습 VM에서만 진행한다. 웹판은 인증 기능이 없는 로컬 학습용 Flask 서버다. 예제 데이터만 사용한다. 웹판은 MySQL에, CLI는 JSON 파일에 별도로 저장한다.

### 준비: 실습 파일 받기

홈에서 처음 받는 경우 `git clone https://github.com/nam-jaehyun/oss-basic`을 실행한다. 기존 복제본은 `git -C ~/oss-basic pull --ff-only`로 갱신한다. `~/ch12`가 아직 없는지 확인한다.

```bash
cp -r ~/oss-basic/ch12-compose-release ~/ch12
ls -a ~/ch12
docker compose version
docker compose up --help | grep -- --wait
cd ~/projects/memo-cli
git status
```

기존 작업을 마치고 11강의 PR이 병합됐는지 확인한다. 실습에 쓰는 파일과 Branch 이름이 기존 작업과 겹치지 않아야 한다. 5000번 포트, Compose 프로젝트 이름 memo-cli, Volume memo-cli_db-data가 이미 쓰이고 있다면 별도 실습 환경을 사용한다.

### 1단계: Branch와 환경 변수 준비

```bash
git switch main
git pull --ff-only
git switch -c feat/web
cp -r ~/ch12/web ~/ch12/db ~/ch12/compose.yaml ~/ch12/.env.example .
git check-ignore .env
git ls-files .env
```

`git check-ignore`는 `.env`를 출력하고 `git ls-files`에는 결과가 없어야 한다. 기존 `.env`가 없는 상태에서 진행한다. 셸에 같은 이름의 변수가 있으면 파일보다 우선하므로 충돌이 없는 환경을 쓴다.

```bash
(umask 077; cp -n .env.example .env)
nano .env
docker compose config -q
git status --short
```

`DB_PASSWORD`와 `DB_ROOT_PASSWORD`에 서로 다른 실습 전용 난수 문자열을 입력하고 저장한다. 각 값은 충분히 긴 영문과 숫자 조합을 사용한다. 화면이나 로그에 공유하지 않는다. `config -q`로 값 노출 없이 구성을 검사한다. 새 파일 목록에는 .env.example, compose.yaml, db/, web/이 보이고 .env는 없어야 한다.

### 2단계: 웹판과 DB 시작

```bash
docker compose up --build --wait
docker compose ps
```

db는 MySQL의 TCP 응답, web은 /health에서 memos 테이블 조회까지 확인한다. 두 서비스가 healthy이고 web에 `127.0.0.1:5000->5000/tcp`가 표시되는지 확인한다. 초기화 시간은 환경마다 다르다.

### 3단계: 같은 VM에서 API 호출

```bash
curl -sS 127.0.0.1:5000/memos
curl -sS -H 'Content-Type: application/json' \
    -d '{"text":"read docs"}' 127.0.0.1:5000/memos
curl -sS -H 'Content-Type: application/json' \
    -d '{}' 127.0.0.1:5000/memos
curl -sS 127.0.0.1:5000/memos
```

새 DB에는 init.sql이 넣은 buy milk 한 건이 있다. 첫 POST는 read docs를 ID 2로 추가하고 201을 반환한다. 두 번째 POST는 400과 `{"error":"text is required"}`를 반환한다. 양끝 공백을 뺀 1~200자의 문자열만 받는다. 최종 목록은 두 건이다.

### 4단계: 로그와 DB 조회

```bash
docker compose logs web | grep '/memos' | tail -3
docker compose exec web getent hosts db
docker compose exec db mysql -umemo -p memo -e "SELECT * FROM memos ORDER BY id"
```

상태 코드 201, 400, 200을 확인한다. db는 서비스 이름이며 IP 주소는 달라질 수 있다. MySQL이 비밀번호를 물을 때 `DB_PASSWORD` 값을 입력한다. 두 행 모두 done 값은 0이다.

### 5단계: Volume의 데이터 유지 확인

```bash
docker compose down
docker volume ls --filter name=memo-cli
docker compose up --wait
curl -sS 127.0.0.1:5000/memos
```

같은 프로젝트에서 memo-cli_db-data를 다시 연결해 두 메모를 읽는다. init.sql은 데이터 디렉터리가 처음 구성될 때만 실행된다.

### 6단계: 수동 중지와 재시작 정책

```bash
docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' memo-cli-web-1
docker compose stop web
docker compose ps -a web --format "{{.Name}}  {{.Status}}"
docker compose up --wait
curl -sS 127.0.0.1:5000/health
```

`unless-stopped`는 비정상 종료 후 재시작할 수 있지만 수동으로 멈춘 web은 Exited 상태를 유지한다. 다시 시작하면 `{"status":"ok"}`가 반환된다. 종료 코드는 환경에 따라 다르다.

### 7단계: PR로 병합

복사할 파일과 Workflow의 내용을 검토한다. 기존에 같은 이름의 Workflow가 없는지 확인한다. 각 Commit 전에 `git diff --cached`로 비밀값이나 개인 파일이 없는지 확인한다.

```bash
git add web/app.py web/requirements.txt web/Dockerfile
git add db/init.sql compose.yaml .env.example
git diff --cached
git commit -m "feat: Flask 웹판과 Compose 구성 추가"
cp ~/ch12/.github/workflows/release.yml .github/workflows/
git add .github/workflows/release.yml
git diff --cached
git commit -m "ci: Tag push 때 Image와 Release를 만드는 Workflow 추가"
git push -u origin feat/web
```

PR을 열고 CLI의 CI 결과와 별도로 웹판 동작을 확인한다. 병합 후 다음 명령으로 로컬을 갱신한다.

```bash
git switch main
git pull --ff-only
git log --oneline --graph -3
```

### 8단계: CLI Image와 Release 발행

본인 소유의 실습 저장소에서만 진행한다. main의 CI 성공과 배포 대상 Commit, 패키지 쓰기 권한과 공개 범위를 확인한다. 로컬과 원격에 v0.4.0이 없는 경우에만 아래 예시를 쓴다. Tag를 push하면 실제 패키지와 Release가 발행된다.

```bash
git tag -a v0.4.0 -m "memo-cli 0.4.0: Docker Image와 웹판"
git push origin v0.4.0
```

Actions의 Release 실행에서 CLI 테스트가 5 passed인지 확인한다. 같은 이미지가 ghcr.io에 올라갔는지 Packages에서 버전과 다이제스트를 확인한다. Releases에서는 태그와 자동 생성 노트를 읽는다. 최초 패키지는 기본적으로 비공개다. 웹 서버가 자동 배포되지는 않는다.

### 9단계: 검증한 CLI 버전으로 복귀하기

새 후보 버전이 검증에 실패한 상황을 가정한다. 로컬에서 현재 Commit과 v0.4.0이 같은지, 작업 폴더가 깨끗한지 확인한다. 사용하지 않은 태그와 새 Volume 이름을 쓴다. 아래는 같은 소스를 다시 빌드하는 연습으로, 발행된 패키지와 동일한 바이너리인지는 별도의 다이제스트 확인이 필요하다.

```bash
git status --short
git rev-parse HEAD 'v0.4.0^{commit}'
docker build -t memo-cli:v0.4.0 .
img=memo-cli:v0.4.0
docker run --rm --entrypoint python "$img" -m pytest -q
docker run --rm -v memo-check:/data "$img" add "buy milk"
docker run --rm -v memo-check:/data "$img" list
```

5 passed, added 1, 목록의 1번 메모를 확인한다. 실제 운영에서는 소스를 재빌드하지 않고 발행 시 기록한 Digest로 동일한 이미지를 가져온다. 예: `docker pull ghcr.io/<id>/memo-cli@sha256:<digest>` (계정과 실제 SHA-256 값으로 치환). 비공개 이미지라면 먼저 인증하고, 동일한 Digest의 이미지로 검증한 뒤 배포한다. 기존 데이터를 연결할 때는 이전 버전의 데이터 형식과 호환되는지 확인한다.

### 10단계 미션: 새 사용자의 관점에서 검토하기

README에 설치와 실행, 웹 API, 기여 절차, CI 배지를 정리한다. Release 노트에는 CLI Image와 로컬 웹판의 차이를 설명한다. 별도 복제본과 새 프로젝트 이름으로 검토하고 이전 서비스와 포트가 겹치지 않게 한다. 막히는 부분이 있으면 비밀값을 뺀 재현 조건으로 Issue를 작성하고 수정 PR에 `Closes #N`을 적는다.

## 자주 만나는 오류

| 증상 | 확인할 항목 |
|---|---|
| compose 명령을 찾지 못함 | Docker Compose 플러그인과 버전 |
| 웹판 연결 실패 | 서비스 상태와 루프백 포트, web 로그 |
| DB 인증 실패 | 기존 Volume을 초기화한 계정 정보와 현재 설정의 일치 여부 |
| /health가 503을 반환 | DB 접속 상태와 memos 테이블 초기화 여부 |
| Release에서 403 발생 | 저장소 정책, 해당 패키지 연결과 쓰기 권한 |
| Image 이름 오류 | 소문자 저장소 경로와 유효한 버전 태그 |
