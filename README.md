# 암 발생 현황 모니터링 대시보드

## 폴더 구성
| 파일 | 역할 |
|---|---|
| index.html | 대시보드 (암_발생자수.csv를 직접 읽어 K1~K5 표시) |
| 암_발생자수.csv | 입력 데이터 (첨부 원본) |
| solution.py | KPI/차트 데이터 집계 코드 |
| 결과.csv | K5 차트 데이터 (연도, 발생건수) |
| kpi.json | K1~K4 값 (대조용, solution.py가 생성) |
| AI 활용메모.md | AI 활용 내역 |

## 집계 실행
```bash
python solution.py
```

## 로컬에서 미리 보기
```bash
python -m http.server 8000
# 브라우저에서 http://localhost:8000 접속
```
(index.html을 더블클릭하면 브라우저 보안 때문에 CSV를 못 읽습니다. 꼭 위 명령으로 여세요.)

## 배포 (GitHub + Vercel)
1. github.com → New repository → 이름 `cancer-dashboard`, Public → Create
2. "uploading an existing file" 클릭 → 이 폴더의 파일 전체를 끌어다 놓기 → Commit changes
3. vercel.com → GitHub 계정으로 로그인 → Add New… → Project → `cancer-dashboard` Import
4. Framework Preset: **Other**, Build/Output 설정은 비워 둔 채 → Deploy
5. 완료 화면의 `https://cancer-dashboard-xxxx.vercel.app` 주소가 제출용 배포 URL
