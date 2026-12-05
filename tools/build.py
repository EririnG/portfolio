"""Build the public HTML pages from the case notes (Python 3, no dependencies)."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
notes = json.loads((ROOT / "content/cases.json").read_text(encoding="utf8"))
def link(slug):
    return "./" + slug + ".html"

def page(title, body, rail):
    return f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | 백강민</title><link rel="stylesheet" href="./journal.css"><script defer src="./filter.js"></script></head><body>
<a class="skip" href="#main">본문으로</a>
<header><div class="wrap top"><a class="brand" href="./index.html"><b>BG</b> 서버 개발 노트</a><nav aria-label="주 메뉴"><a href="./index.html#notes">기술 기록</a><a href="./index.html#career">경력</a><a href="https://github.com/EririnG">GitHub ↗</a></nav></div></header>
<div class="wrap layout"><aside class="side"><span class="mono">AUTHOR</span><h2>백강민</h2><p>게임 서버 프로그래머<br>C++ · SQL Server</p>{rail}<hr><a href="https://erin-loft.tistory.com">개발 블로그 ↗</a></aside><main id="main">{body}</main></div><footer class="wrap">백강민 · 게임 서버 개발 기록</footer></body></html>'''

def save(name, data):
    (ROOT / name).write_text(data, encoding="utf8")

cards = []
figures = {"payment":["아이템몰 구매 흐름","결제 완료와 상품 수령은 별도로 확인한다."],"rewards":["이벤트 종료 보상","같은 시점에 모두 처리하지 않아도 미수령 보상을 지급할 수 있다."],"migration":["빌드 환경 전환","빌드 성공과 게임 동작 검증을 별도 단계로 두었다."],"vip":["VIP 등급과 혜택","성장에 기여하는 행동과 등급에 따라 달라지는 혜택을 연결했다."],"preset":["진형 프리셋","능력치를 복사하지 않고 용병과 배치 위치를 저장한다."],"buff":["버프 아이템 자동 사용","사용 요청을 보낸 시점과 효과가 반영된 시점을 구분한다."]}
figures["npc"] = ["멀티플레이 텍스트 RPG의 행동 처리와 AI 서술 전달 구조",
                  "서버가 확정한 행동 결과를 먼저 보여주고, 비동기로 생성한 NPC 대사와 장면 서술은 같은 행동 기록에 이어 붙인다."]

figures["incident"] = ["라이브 서버 장애: 추측에서 재현까지",
                       "호출 스택은 참조가 실패한 위치를 보여줬다. 수정의 근거는 두 작업이 같은 객체의 수명을 다르게 가정한다는 점이었다."]

def visual(key):
    title, caption = figures[key]
    if key == "buff":
        title = "버프 아이템 과다 소모: 사용 요청과 효과 반영의 시차"
        caption = "과다 소모를 조사할 때는 사용 내역과 버프 효과가 실제로 반영된 시점을 함께 확인한다."
    path = "./assets/figures/" + key + ".svg"
    return f'<figure style="margin-inline:0"><a href="{path}" aria-label="{title} 크게 보기"><img src="{path}" alt="{title}" style="display:block;width:100%;height:auto"></a><figcaption>{caption} <a href="{path}">크게 보기</a></figcaption></figure>'
tags = sorted({tag for n in notes for tag in n["tags"]})
for i,n in enumerate(notes,1):
    title, desc, slug = n["title"], n["desc"], n["slug"]
    meta = " · ".join(n["tags"])
    cards.append(f'<a class="entry" data-tags="{escape("|".join(n["tags"]))}" href="{link(slug)}"><small>{i:02} / {meta}</small><h3>{title}</h3><p>{desc}</p><span>{n["when"]}</span></a>')
    sections = ""
    for j, (heading, text) in enumerate(n["sections"], 1):
        paragraphs = "".join(f"<p>{escape(p)}</p>" for p in text.split("\n\n"))
        image = visual(slug) if slug in figures and j == 2 else ""
        sections += f'<section id="s{j}"><h2>{escape(heading)}</h2>{paragraphs}{image}</section>'
    toc = '<hr><span class="mono">이 글의 목차</span>' + "".join(f'<a class="toc" href="#s{j}">{h}</a>' for j,(h,_) in enumerate(n["sections"],1))
    nxt=notes[i % len(notes)]
    if slug == "vip":
        heading = "별도 사례: 폭죽 아이템 과다 소모 원인 분석"
        toc += f'<a class="toc" href="#firework">{heading}</a>'
        sections += (f'<section id="firework"><h2>{heading}</h2>'
                     '<p>폭죽 아이템이 자동 사용 중 필요 이상으로 소모되는 현상을 분석했다. '
                     '아이템 사용을 요청한 시점과 버프 효과가 반영된 시점 사이에 차이가 있어, '
                     '효과가 아직 보이지 않는다는 사실만으로 아이템이 사용되지 않았다고 판단할 수 없었다.</p>'
                     '<p>이 건에서 내가 맡은 범위는 원인 분석까지였다. 수정 대상은 클라이언트 코드였고, '
                     '실제 코드 변경은 클라이언트 개발자가 담당했다.</p>' + visual("buff") + '</section>')
    save(slug+".html", page(title,f'<article><a class="back" href="./index.html#notes">← 기술 기록</a><div class="kicker">CASE {i:02} / {meta}</div><h1>{title}</h1><small>{n["when"]}</small><p class="lead">{desc}</p>{sections}<a class="next" href="{link(nxt["slug"])}">다음 기록 · {nxt["title"]} →</a></article>',toc))

buttons=''.join(f'<button type="button" data-tag="{t}" aria-pressed="false">{t}</button>' for t in tags)
body=f'''<div class="kicker">ENGINEERING JOURNAL / GAME SERVER</div><h1>백강민의 서버 개발 노트</h1><p class="lead">아틀란티카에 첫 인게임 결제를 도입한 서버 개발자입니다.</p>
<a class="feature" href="./incident.html"><small>대표 기록 / 라이브 장애 분석</small><h2>크래시가 난 위치가 곧 원인일까?</h2><p>덤프와 로그에서 단서를 찾고, 수정 전후에 같은 조건을 반복해 원인에 대한 판단을 검증했습니다.</p><strong>사례 읽기 →</strong></a>
<section id="notes"><div class="bar"><h2>기술 기록</h2><output id="count" aria-live="polite">{len(notes)}편</output></div><div id="filters" hidden><input id="search" type="search" placeholder="제목 · 설명 · 기술 검색" aria-label="기술 기록 검색"><div class="tags"><button type="button" data-tag="" aria-pressed="true">전체</button>{buttons}</div></div><div id="entries">{"".join(cards)}</div><p hidden id="empty">일치하는 기록이 없습니다. <button type="button" id="reset">조건 초기화</button></p></section>
<section id="career"><h2>경력</h2><h3>밸로프 · 아틀란티카</h3><small>2025.01 – 재직 중</small><p>C++ 콘텐츠 서버와 MSSQL 테이블·프로시저, 패킷 설계 및 테스트. EU 격주 정기점검과 라이브 장애 대응.</p><h3>KOG · 서버 프로그래머 인턴</h3><small>2024.07 – 2024.08</small><p>C# 서버 구조를 문서화하고 최근 3시간의 매치메이킹 데이터를 바탕으로 예상 대기 시간을 계산해 클라이언트에 전달했습니다.</p></section>'''
save("index.html",page("게임 서버 개발 노트",body,f'<hr><a class="toc" href="#notes">기술 기록 <small>{len(notes):02d}</small></a><a class="toc" href="#career">경력</a>'))
