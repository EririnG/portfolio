# 백강민의 서버 개발 노트

`index.html`을 브라우저에서 열면 된다. 외부 폰트, API 키, 빌드 서버는 필요하지 않다.

## 글 관리

1. `content/cases.json`에서 본문, 제목, 태그를 수정한다. 기존 글의 slug는 공유 주소이므로 유지한다.
2. 이 폴더에서 `python tools/build.py`를 실행해 HTML을 갱신한다.
3. 첫 화면과 수정된 글을 확인한 뒤 원본과 생성된 HTML을 함께 커밋한다.

공통 레이아웃은 `tools/build.py`, 화면 스타일은 `journal.css`, 검색과 태그 필터는 `filter.js`에서 관리한다.

## GitHub Pages

이 폴더의 내용만 저장소 루트에 둔다. Settings → Pages → Deploy from a branch → main → /(root)로 설정한다. 상대 경로를 사용하므로 계정 사이트와 프로젝트 사이트 양쪽에서 사용할 수 있다. 전화번호나 제출용 PDF는 포함하지 않는다.
