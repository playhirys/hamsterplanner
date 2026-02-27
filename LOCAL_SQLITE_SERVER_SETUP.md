# 햄스터 다계정 루틴 체커 - 로컬 SQLite 서버 구축 가이드

이 문서는 **로컬 SQL(SQLite) 모드**로 루틴 체커를 사용하는 방법입니다.  
(배포 공유용 / 빠른 온보딩용)

---

## 1) 준비물

- Python 3.9+
- 이 프로젝트 폴더
  - `multi-account-routine-checker/index.html`
  - `multi-account-routine-checker/server.py`

확인:

```bash
python3 --version
```

---

## 2) 서버 실행

프로젝트 폴더로 이동 후 실행:

```bash
cd multi-account-routine-checker
python3 server.py
```

성공 시 예시 출력:

- `Local server running: http://127.0.0.1:8080`
- `API health: /api/health`
- `API state: /api/state`

---

## 3) 접속

브라우저에서 아래 주소 열기:

- `http://127.0.0.1:8080`

화면 상단 저장 방식이 아래처럼 나오면 SQL 모드 정상:

- `로컬 DB(SQLite API)`

> 만약 `브라우저 저장(localStorage)`로 보이면 API 연결 실패 상태입니다.

---

## 4) 데이터 파일 위치

서버 최초 실행 시 같은 폴더에 DB가 생성됩니다.

- `multi-account-routine-checker/app.db`

이 파일이 실제 저장소입니다.

---

## 5) 백업 / 복원

### 백업

```bash
cp app.db app-backup-$(date +%Y%m%d-%H%M%S).db
```

### 복원

```bash
cp app-backup-YYYYMMDD-HHMMSS.db app.db
```

서버 실행 중이면 복원 전 서버를 먼저 끄는 것을 권장합니다.

---

## 6) 로컬 네트워크에서 함께 접속 (선택)

같은 와이파이에서 다른 기기 접속하려면, 서버 PC의 로컬 IP로 접속:

- 예: `http://192.168.0.10:8080`

`server.py`는 기본적으로 `0.0.0.0:8080` 바인딩이라 LAN 접속이 가능합니다.

---

## 7) 자주 있는 이슈

### Q1. 포트 충돌 (`Address already in use`)
- 8080을 쓰는 프로세스 종료하거나, `server.py` 포트를 바꿔 실행

### Q2. 새로고침 후 데이터가 안 보임
- 접속 주소가 `127.0.0.1:8080` 맞는지 확인
- 상단 저장 방식이 `로컬 DB(SQLite API)`인지 확인

### Q3. 서버 꺼지면?
- 웹은 열리더라도 API 저장이 안 되어 localStorage fallback이 될 수 있음
- SQL 모드 유지하려면 서버를 켜둬야 함

---

## 8) 운영 팁

- 실사용 전 `app.db` 백업 주기적으로 저장
- 큰 변경 전 백업 1회 권장
- 공유용 배포 링크(Vercel)와 로컬 SQL 모드는 별개
  - Vercel은 기본적으로 localStorage 사용
  - SQL 모드는 로컬 `server.py` 실행 환경에서 사용

---

문의 시 체크포인트:
1. `python3 server.py` 실행 로그
2. 브라우저 상단 저장 방식 표시
3. `app.db` 파일 생성 여부
