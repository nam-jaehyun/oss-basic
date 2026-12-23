# memo-cli

터미널에서 짧은 메모를 남기고 확인하는 Python 명령줄 도구입니다.

## 설치

Ubuntu 24.04, Python 3.12와 python3-venv를 사용합니다. 프로젝트 최상위 폴더에서 시작합니다. 새 환경을 만들 때는 첫 줄부터, 3강에서 만든 .venv가 있으면 두 번째 줄부터 실행합니다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 사용법

| 명령 | 하는 일 |
|---|---|
| `python3 src/memo.py add <텍스트>` | 메모를 추가한다 |
| `python3 src/memo.py list` | 메모 목록을 본다 |
| `python3 src/memo.py done <번호>` | 메모를 완료로 표시한다 |
| `python3 src/memo.py search <단어>` | 단어가 든 메모를 찾는다 |

메모가 없는 상태에서 시작한 예입니다.

```text
$ python3 src/memo.py add 장보기
added 1
$ python3 src/memo.py list
  1 [ ] 장보기
```

별도 설정이 없으면 메모는 `~/.memo.json`에 저장됩니다.[^file]

## 테스트

```bash
python -m pytest
```

## 할 일

- [x] 메모 추가와 목록 보기
- [ ] 잘못된 메모 번호에 대한 안내 추가

## 라이선스

이 예제는 실습 자료 최상위의 MIT License를 따릅니다. 재배포 시 저작권과 허락 고지를 포함하세요.

[^file]: 환경 변수 `MEMO_FILE`로 다른 파일을 지정할 수 있습니다.
