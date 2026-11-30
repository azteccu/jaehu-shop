# 재후곤충TV 용품 모음

재후곤충TV 유튜브 채널 프로필에 연결하는 용품 모음 페이지입니다. 곤충 사육용품 12종과 낚시 입문용품 8종, 모두 20종을 담았습니다.

- 공개 주소: https://azteccu.github.io/jaehu-shop/
- 채널: https://www.youtube.com/channel/UCoLZ89Qwv_RP8T-9QuLF73Q
- 가격 기준일: 2026년 11월 30일 (쿠팡파트너스에서 확인한 값)

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 실제 페이지. HTML과 CSS, 필터용 자바스크립트가 한 파일에 들어 있습니다. `build_v2.py`가 만든 결과물입니다. |
| `links-v2.tsv` | 상품 원본 데이터. 번호, 카테고리, 상품명, 가격, 단축 링크, 상품 ID, 이미지 주소. |
| `build_v2.py` | `links-v2.tsv`와 팁 문구로 `index.html`을 다시 만드는 스크립트 |
| `make_og.py` | 공유 미리보기 `og.png`(1200 x 630)를 만드는 스크립트 |
| `og.png` | 카카오톡이나 메시지로 링크를 공유할 때 보이는 미리보기 이미지 |
| `verify_v2_links.py` | 20개 단축 링크가 `lptag=AF4813442`, `subid=jaehuinsect`, 해당 상품 ID로 연결되는지 확인 |
| `verify_v2_live.py` | 공개 페이지를 390px, 1440px로 열어 카드 수, 가로 넘침, 이미지 깨짐, 필터 동작을 확인하고 `downloads/`에 스크린샷을 남김 |

## 상품을 추가하거나 바꾸는 방법

1. `links-v2.tsv`에 한 줄 추가합니다. 형식은 `번호|카테고리|상품명|가격|단축 링크|상품 ID|이미지 주소`이고, 카테고리는 `사육` 또는 `낚시`입니다.
2. `build_v2.py`의 `TIPS`에 같은 번호의 한 줄 소개를 넣습니다.
3. `python3 build_v2.py`로 `index.html`을 다시 만들고, `python3 make_og.py`로 미리보기 이미지를 갱신합니다.
4. `python3 verify_v2_links.py`로 링크를 확인한 뒤 `git add -A && git commit -m "..." && git push origin main` 하면 1분 안에 반영됩니다.

링크는 `azteccu@naver.com` 쿠팡파트너스 계정의 채널 아이디 `jaehuinsect`로 발급합니다. 쿠팡파트너스 > 링크 생성 > 상품 탐색에서 상품을 고르고, 채널 아이디를 `jaehuinsect`로 두고 단축 URL을 복사하면 됩니다. 이미지 주소는 링크 생성 화면 주소의 `product[image]` 값에서 `212x212ex`를 `492x492ex`로 바꿔 씁니다.

## 지켜야 하는 것

- 하단에 쿠팡 파트너스 대가성 고지 문구를 그대로 둡니다.
- 가격은 바뀌므로 기준 날짜를 함께 적고, 결제 전 확인 안내를 유지합니다.
- 모든 상품 링크에 `rel="sponsored noopener noreferrer"`를 유지합니다.
- 문체에 가운데 점(`·`)은 쓰지 않습니다. 숫자 범위는 `~`로 적습니다.

## 지금 담긴 상품 (2026-11-30 기준)

### 곤충 사육 12종

| 번호 | 상품 | 가격 | 링크 |
|---|---|---|---|
| 01 | 아트조이 투명 통풍 다용도 사육통 중형 25.5 x 18 x 11cm | 5,700원 | https://link.coupang.com/a/i5z1jqzg6e |
| 02 | 노모이펫 스테인리스 파충류 피딩 핀셋 곡선형 38cm | 3,800원 | https://link.coupang.com/a/i5z3RqVC6C |
| 03 | 앙플랜트 압축 안개스프레이 대용량 분무기 500ml, 2개 | 5,990원 | https://link.coupang.com/a/i5z52sr2w8 |
| 04 | 파충류 필수품 온습도계 (배터리 포함) | 5,800원 | https://link.coupang.com/a/i5z7T9G8Bw |
| 05 | 벅스프린스 장수풍뎅이 발효톱밥 3L, 2개 | 5,500원 | https://link.coupang.com/a/i6kX4Ow6TI |
| 06 | 그로비타 곤충 젤리 3가지맛 50p 세트 | 5,450원 | https://link.coupang.com/a/i6k1gerIvQ |
| 07 | 국내산 참나무 산란목 (소 / 중 / 대), 대 | 8,000원 | https://link.coupang.com/a/i6k2dOeqnA |
| 08 | 캐스비 네이처 자연관찰 채집통 | 8,480원 | https://link.coupang.com/a/i6k27qhHoW |
| 09 | 아트조이 투명 통풍 다용도 사육통 소형 16.5 x 11.5 x 6.5 cm, 3개 | 6,780원 | https://link.coupang.com/a/i6k5zi0vxA |
| 10 | 바니랜드 자연 관찰 잠자리채 2단 스텐 | 6,000원 | https://link.coupang.com/a/i6k6pBycoe |
| 11 | 최강왕 곤충 슈퍼 대도감 (글송이) | 9,000원 | https://link.coupang.com/a/i6k7kWwtqe |
| 12 | 벅스프린스 코코피트 3L, 2개 | 5,300원 | https://link.coupang.com/a/i6k8pIZrLE |

### 낚시 입문 8종

| 번호 | 상품 | 가격 | 링크 |
|---|---|---|---|
| 13 | 갓포스 (풀세트) 나노카본 트래블 루어 릴 낚시대 세트 | 11,900원 | https://link.coupang.com/a/i6k9zgsP3A |
| 14 | 아이코어스 나일론 낚싯줄 100m, 2개 | 6,000원 | https://link.coupang.com/a/i6laxVN4SG |
| 15 | 싸파 24칸 3도어 태클박스 | 5,280원 | https://link.coupang.com/a/i6lbwfnoui |
| 16 | 기마퀸 초보자용 웜 지그헤드 세트 38개입 | 11,110원 | https://link.coupang.com/a/i6lcyXf4Uu |
| 17 | 아이코지 길이조절 낚시 뜰채 스테인리스 | 6,800원 | https://link.coupang.com/a/i6ldCFn6Ci |
| 18 | 엘마운틴 MK37 편광선글라스 | 12,650원 | https://link.coupang.com/a/i6leQ7JQ3U |
| 19 | 실버캐스트 티타늄 낚시 플라이어 | 7,900원 | https://link.coupang.com/a/i6lfQxUj7s |
| 20 | 즐낚 대용량 야간케미 50p | 6,000원 | https://link.coupang.com/a/i6lhqGRluu |
