# 4강 Markdown과 기술 문서: memo-cli README와 계획서 쓰기

4강 "따라 해 보기"의 실행 순서다. cmark-gfm으로 Markdown을 HTML로 변환해 보며 기본 문법, 줄바꿈과 이스케이프, 확장 문법(표, 작업 목록, 각주)을 익힌다. 이어서 `~/projects/memo-cli`의 README를 다시 쓰고 브라우저로 확인한 뒤, 팀 프로젝트 계획서를 쓴다. 마지막 미션에서 실수가 세 군데 숨은 `broken.md`를 고친다.

## 필요한 것

| 항목 | 값 |
|---|---|
| 서버 | 실습 VM, Ubuntu 24.04 LTS (`student@ossw`) |
| 도구 | cmark-gfm 0.29.0.gfm.6 (1단계에서 설치), nano, Python 3 (개발 서버) |
| 접속 | 6단계에서 내 컴퓨터의 Terminal과 브라우저 (SSH 터널) |
| 앞 강의 결과 | 3강의 `~/projects/memo-cli` |

## 이 폴더의 파일

| 파일 | 쓰는 단계 | 내용 |
|---|---|---|
| `hello.md` | 1 | 제목, 강조, 목록, 인라인 코드, 링크가 든 짧은 문서 |
| `br.md` | 2 | 빈 줄 없이 바꾼 줄과 새 문단 |
| `basic.md` | 2 | 제목 단계와 `#` 뒤 공백 같은 기본 문법 예 |
| `ext.md` | 4 | 취소선, 각주 같은 확장 문법 예 |
| `memo-cli/README.md` | 5 | 다시 쓴 README의 완성본 예시 |
| `memo-cli/` 나머지 파일 | 쓰지 않음 | 3강을 마친 memo-cli와 같은 파일 |
| `plan_skeleton.md` | 7 | 팀 프로젝트 계획서 뼈대. `plan.md`로 복사해 채운다 |
| `broken.md` | 8 | 미션용. 문법 실수 세 군데가 숨은 문서 |

3단계의 `br2.md`, `esc.md`는 직접 만든다. 14쪽의 추가 예시를 확인하려면 다음 내용을 `code.md`로 저장해 `cmark-gfm code.md`로 변환한다.

````markdown
```bash
echo **굵게 아님**
```

`**이것도**` 그대로
````

## 실행 순서

### 준비: 실습 파일 받기

```bash
git clone https://github.com/nam-jaehyun/oss-basic
cp -r ~/oss-basic/ch04-markdown-docs ~/ch04
ls ~/ch04
```

`~/oss-basic`에 제공 자료가 있으면 첫 줄의 복제 명령은 건너뛴다. `~/ch04`는 새로 만들 경로다.

확인: `ls`에 `basic.md`, `br.md`, `broken.md`, `ext.md`, `hello.md`, `memo-cli`, `plan_skeleton.md`가 보인다.

### 1단계: hello.md를 HTML로 변환하기

```bash
sudo apt install cmark-gfm
cd ~/ch04
cmark-gfm hello.md
```

확인: `#`, `**`, `-`, `` ` `` 같은 기호가 각각 `<h1>`, `<strong>`, `<li>`, `<code>` 태그로 바뀐다. 첫 줄은 `<h1>memo-cli 사용 메모</h1>`이고, 링크는 `<a href="https://commonmark.org/help/">`로 바뀐다.

### 2단계: 기본 문법의 변환 결과 읽기

`basic.md`와 `br.md`를 nano로 열어 원문을 본 뒤 변환한다.

```bash
cat br.md
cmark-gfm br.md
cmark-gfm basic.md | head -n 3
```

확인: `br.md`의 `첫 줄`과 `둘째 줄`은 한 `<p>` 안에 이어지고, 빈 줄 뒤의 `새 문단`만 따로 `<p>`가 된다. `basic.md`는 `<h1>제목 1</h1>`, `<h2>제목 2</h2>`, `<p>#제목 아님</p>`으로 시작한다.

### 3단계: 줄바꿈과 이스케이프 직접 써 보기

- `nano br2.md`: 첫 줄 끝에 공백 두 칸, 둘째 줄 끝에 `\`를 두고 셋째 줄까지 쓴다.
- `cat -E br2.md`: 첫 줄 끝 `$` 앞에 공백이 있는지 확인한다.
- `cmark-gfm br2.md`: `<br />`이 두 번 나오는지 확인한다.
- `nano esc.md`: `\*별표\*`와 `\# 제목 아님` 두 문단을 쓴다.
- `cmark-gfm esc.md`: `*`와 `#`이 글자 그대로 `<p>` 안에 남는지 확인한다.

확인: `<br />`이 두 개, `*별표*`가 글자 그대로 나오면 이 단계를 마친 것이다.

### 4단계: 확장 문법을 켜고 변환하기

```bash
cmark-gfm ext.md | tail -n 2
cmark-gfm -e strikethrough ext.md | grep del
cmark-gfm -e footnotes ext.md | tail -n 8
```

표와 작업 목록은 `cmark-gfm -e table -e tasklist ext.md`로 확인한다.

확인: 확장 없이 변환하면 `<p>본문[^1]</p>`, `<p>[^1]: 각주 내용</p>`처럼 글자 그대로 남는다. `-e strikethrough`를 켜면 `<p><del>취소</del></p>`가 나오고, `-e footnotes`를 켜면 본문의 `[^1]`이 위첨자 번호(`<sup class="footnote-ref">`)로, `[^1]:` 줄이 문서 끝의 `<section class="footnotes" data-footnotes>`로 옮겨진다. `-e` 옵션은 여러 번 붙여 한 번에 켤 수 있다.

### 5단계: memo-cli의 README.md 다시 쓰기

`cd ~/projects/memo-cli`로 이동한다. `nano README.md`로 파일을 열어 소개, 설치, 사용법, 테스트, 할 일·라이선스 절로 다시 쓴 뒤, `~/projects/memo-cli`에서 제목 줄만 뽑는다.

```bash
grep "^#" README.md
```

확인: `# memo-cli`, `## 설치`, `## 사용법`, `## 테스트`, `## 할 일`, `## 라이선스`가 나온다. 완성본 예시는 `~/ch04/memo-cli/README.md`에 있다.

### 6단계: HTML로 만들어 브라우저로 보기

실습 VM의 `~/projects/memo-cli`에서 실행한다. 새 폴더에 HTML만 담는다. 폴더가 이미 있으면 내용을 확인하고 별도의 빈 폴더를 사용한다. VM과 내 컴퓨터에서 8000번 포트를 쓸 수 있어야 한다.

```bash
mkdir ~/ch04/preview
echo '<meta charset="utf-8">' > ~/ch04/preview/README.html
cmark-gfm -e table -e tasklist -e footnotes README.md >> ~/ch04/preview/README.html
python3 -m http.server -b 127.0.0.1 -d ~/ch04/preview
```

서버는 실행한 상태로 둔다. 내 컴퓨터의 새 터미널에서 `<서버 주소>` 전체를 실습 VM 주소로 바꿔 SSH 터널을 연다. 처음 접속하는 경우 서버 키 지문이 제공된 값과 일치하는지 확인한다.

```bash
ssh -N -L 127.0.0.1:8000:127.0.0.1:8000 student@<서버 주소>
```

내 컴퓨터의 브라우저에서 `http://127.0.0.1:8000/README.html`을 연다. 한글과 표, 작업 목록, 각주가 올바르게 표시되는지 확인한다. 터널과 서버를 실행한 터미널에서 각각 Ctrl-C를 눌러 마친다.

### 7단계: 팀 프로젝트 계획서 쓰기

`cd ~/ch04`로 이동한다. `plan_skeleton.md`를 `plan.md`로 복사하고, 팀원과 역할·일정은 표로, 할 일은 작업 목록 두 줄(`- [x]`, `- [ ]`)로 채운 뒤 변환한다.

```bash
cmark-gfm -e table \
    -e tasklist plan.md > plan.html
grep -c "<table>" plan.html
grep -c checkbox plan.html
```

확인: `<table>` 줄 수는 `2`, `checkbox` 줄 수는 `2`이다. 표 두 개와 작업 목록 두 줄이 변환되었다는 뜻이다.

### 8단계 미션: 망가진 broken.md 고치기

`broken.md`에는 오늘 배운 실수가 세 군데 숨어 있다. 변환 결과를 보고 원인을 찾아 고친다.

```bash
cmark-gfm -e table broken.md
```

처음 변환하면 `<p>#memo-cli`처럼 제목이 문단이 되고, 표가 `|` 기호가 든 문단으로 보이며, 코드 블록이 `## 라이선스`까지 삼킨다.

확인: 고친 뒤 변환 결과에 `<h1>`, `<table>`, 코드 블록을 닫는 `</pre>`, 마지막 `<h2>라이선스</h2>`가 모두 보이면 미션을 마친 것이다.

## 자주 만나는 오류

| 보이는 증상 | 원인 | 해결 |
|---|---|---|
| 제목이 # 붙은 문단으로 보인다 | `#` 뒤에 공백이 없음 | `# 제목`처럼 한 칸 띄우기 |
| 표가 \| 기호가 든 문단으로 보인다 | 구분 줄이 없거나 확장이 꺼짐 | `\|---\|` 줄 추가, `-e table` |
| 코드 블록 아래가 전부 코드 | 닫는 ```` ``` ````가 없음 | 코드 끝에 ```` ``` ```` 추가 |
| 두 줄이 한 줄로 이어진다 | 빈 줄 없이 줄만 바꿈 | 빈 줄로 문단 나누기 |
| 한글이 깨져 보인다 (브라우저) | HTML에 문자 인코딩 표시 없음 | `<meta charset="utf-8">` |
