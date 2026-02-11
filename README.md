# Naver Hanja radical 조회 도구

`https://hanja.dict.naver.com/`에서 `type=radical` 조건으로 입력 한자를 조회하고,
검색된 한자 목록을 기본적으로 **최대 2개**까지 출력하는 파이썬 프로그램입니다.

## 실행 방법

```bash
python naver_hanja_radical.py 水
```

또는 실행 후 입력:

```bash
python naver_hanja_radical.py
```

## 옵션

- `--limit`: 출력 개수 제한 (기본값 `2`)

예시:

```bash
python naver_hanja_radical.py 水 --limit 2
```

## 테스트

```bash
python -m unittest discover -s tests
```
