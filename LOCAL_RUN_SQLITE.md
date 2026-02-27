# 로컬 실행용 서버 구축 & 실행 방법 (SQLite)

이 문서는 **배포용이 아닌, 내 PC에서 로컬 실행**할 때 기준입니다.

## 1) 폴더 이동
```bash
cd multi-account-routine-checker
```

## 2) Python 확인
```bash
python3 --version
```
- Python 3.9+ 권장

## 3) 서버 실행
```bash
python3 server.py
```

## 4) 접속
브라우저에서:
- `http://127.0.0.1:8080`

## 5) 정상 확인
화면 상단 저장 방식이 아래로 나오면 성공:
- `로컬 DB(SQLite API)`

## 6) 저장 파일 위치
- `multi-account-routine-checker/app.db`

## 7) 종료
터미널에서 `Ctrl + C`

---

## 자주 있는 문제

### 포트 충돌 (Address already in use)
- 8080 쓰는 다른 프로세스 종료 후 재실행

### localStorage로 보일 때
- `server.py`가 실행 중인지 확인
- 접속 주소가 `127.0.0.1:8080`인지 확인

### 백업
```bash
cp app.db app-backup.db
```
