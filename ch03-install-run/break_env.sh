#!/bin/bash
cat <<'QUESTIONS'
각 메시지를 읽고 원인 확인 방법과 해결 방법을 설명하세요.
1. ./src/memo.py list → Permission denied
   ls -l에서 어떤 권한을 확인해야 할까요?
2. ./src/memo.py list → cannot execute: required file not found
   파일이 있고 실행 권한도 있다면 첫 줄에서 무엇을 확인할까요?
3. memo list → Command 'memo' not found
   직접 경로로 실행할 수 있다면 PATH와 링크를 어떻게 확인할까요?
4. python -m pytest → No module named pytest
   현재 Python과 pytest 설치 위치를 어떻게 비교할까요?
QUESTIONS
