# magokgoldentower.co.kr — 골든타워 노래방 가이드

정적 HTML 사이트입니다. 빌드 과정 없이 이 폴더를 그대로 GitHub에 올리고 Vercel에 연결하면 됩니다.

## 배포
1. GitHub에서 새 저장소를 만들고 이 폴더의 파일을 모두 올립니다.
2. Vercel → Add New → Project → 저장소 선택 → Framework Preset은 **Other**, Build Command는 비워 둔 채 Deploy.
3. Vercel → Settings → Domains에 `magokgoldentower.co.kr`과 `www.magokgoldentower.co.kr`을 추가합니다.
   도메인 업체 DNS에 Vercel이 안내하는 A 레코드(루트)와 CNAME(www)을 넣습니다.
4. Google Search Console에 도메인 속성을 등록하고 `https://magokgoldentower.co.kr/sitemap.xml`을 제출합니다.

## 구조
- `/` 메인 (골든타워 노래방 전체)
- `/hyper-public`, `/shirtroom`, `/gender-bar` 종목 페이지
- `/store/<slug>` 업소 상세 10개
- `vercel.json`: `.html` 없는 주소(cleanUrls)

## 수정 방법
`_src/data.py`(업소·문구)나 `_src/style.css`를 고친 뒤, `_src` 폴더 내용을 한 폴더에 모아 `python3 build.py`를 실행하고 생성된 `site/` 내용을 저장소 루트에 덮어쓰면 됩니다.
