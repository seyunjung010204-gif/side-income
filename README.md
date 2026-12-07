# side-income

Claude와 함께 운영하는 부업 프로젝트입니다. 전략과 진행 상황은 [PLAN.md](PLAN.md)를 보세요.

## 구성
- `templates/landing-kr/` — 소상공인용 한국어 원페이지 템플릿 (파일 하나, 빌드 불필요)
  - 수정: `index.html` 안의 `CONFIG` 값과 `--brand` 색상만 바꾸면 됩니다
- `gigs/` — 판매 플랫폼에 붙여넣을 서비스 등록 문구
- `tools/ledger.py` — 수익 장부 (재투자 10%, 기부 5% 자동 계산)

## 템플릿 미리보기
`templates/landing-kr/index.html` 파일을 브라우저로 열면 됩니다.
