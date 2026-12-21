# -*- coding: utf-8 -*-
# 사용법: index.html과 같은 폴더에서  python3 patch_banner.py
import sys, shutil

P = 'index.html'
s = open(P, encoding='utf-8').read()
FRESH = 'id="bn"' not in s
CHANGED = False

def rep(old, new, label):
    global s
    if s.count(old) != 1:
        print('적용 실패: [%s] 위치를 찾지 못했습니다. index.html이 최신 버전인지 확인해 주세요.' % label)
        sys.exit(1)
    s = s.replace(old, new)

CSS = r'''
/* ===== 홈 상단 배너 ===== */
.bn-wrap{background:#f3f5f9;padding:calc(var(--hh) + var(--sat) + 1.3rem) 0 2.2rem;animation:fadeUp .8s cubic-bezier(.2,.7,.2,1) backwards}
.bn-grid{width:min(78rem,100% - 2.5rem);margin-inline:auto;display:grid;grid-template-columns:minmax(0,1fr) 22rem;gap:1.5rem;align-items:stretch}
.bn{position:relative;overflow:hidden;border-radius:1.6rem;min-height:30rem;background:#0f1a33;isolation:isolate}
.bn-s{position:absolute;inset:0;display:block;color:#fff;text-decoration:none;opacity:0;visibility:hidden;transition:opacity .9s ease,visibility .9s}
.bn-s.on{opacity:1;visibility:visible;z-index:1}
.bn-s>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 22%;transform:scale(1.08);transition:transform 7s ease-out}
.bn-s.on>img{transform:scale(1)}
.bn-sh{position:absolute;inset:0;background:linear-gradient(0deg,rgba(10,18,40,.88) 0,rgba(10,18,40,.35) 45%,rgba(10,18,40,0) 70%)}
.bn-t{position:absolute;left:clamp(1.4rem,4vw,3rem);right:clamp(1.4rem,4vw,3rem);bottom:clamp(4.6rem,9vw,5.6rem);display:grid;gap:.7rem;justify-items:start}
.bn-t>*{opacity:0;transform:translateY(20px);transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1)}
.bn-s.on .bn-t>*{opacity:1;transform:none}
.bn-s.on .bn-t>:nth-child(1){transition-delay:.3s}.bn-s.on .bn-t>:nth-child(2){transition-delay:.42s}.bn-s.on .bn-t>:nth-child(3){transition-delay:.56s}.bn-s.on .bn-t>:nth-child(4){transition-delay:.7s}
.kk{display:inline-block;background:var(--red);color:#fff;font-weight:900;font-size:.85rem;padding:.15rem .8rem;border-radius:999px;letter-spacing:.06em}
.hd{font-weight:900;font-size:clamp(1.9rem,5.4vw,3.6rem);line-height:1.2;letter-spacing:-.02em;text-shadow:0 2px 14px rgba(0,0,0,.35)}
.brush{display:inline-block;background:var(--sun);color:var(--ink);padding:0 .35em;margin:.05em 0;transform:rotate(-2deg);text-shadow:none}
.sb{font-weight:500;font-size:clamp(1rem,2.2vw,1.35rem);color:#eef3fb;max-width:36rem;line-height:1.6}
.cap{font-style:normal;font-size:.82rem;color:#cfd9ea}
.pill{display:inline-block;background:var(--sun);color:var(--ink);font-weight:900;padding:.55rem 1.3rem;border-radius:999px;font-size:clamp(.9rem,1.8vw,1.1rem)}
.bn-s.s2{background:linear-gradient(180deg,#2f8fd8 0,#8fd0f5 62%,#bfe6f8 100%)}
.bn-s.s3{background:radial-gradient(circle at 78% 30%,rgba(179,38,30,.75),transparent 46%),linear-gradient(180deg,#1f3157,#0f1a33)}
.bn-s.s4{background:radial-gradient(circle at 20% 20%,rgba(255,255,255,.28),transparent 40%),linear-gradient(135deg,#f2b705,#e08a00)}
.bn-s.s4 .sb,.bn-s.s4 .hd,.bn-s.s4 .cap{color:var(--ink);text-shadow:none}
.bn-s.s4 .brush{background:var(--ink);color:var(--sun)}
.bn-s .big{position:absolute;right:-2%;top:-6%;font-weight:900;font-size:clamp(14rem,30vw,26rem);line-height:1;letter-spacing:-.08em;color:rgba(255,255,255,.13);pointer-events:none;user-select:none}
.bn-s.s4 .big{color:rgba(20,33,61,.1)}
.bn-ctl{position:absolute;right:1.2rem;bottom:1.2rem;z-index:3;display:flex;align-items:center;gap:.2rem;background:rgba(15,26,51,.62);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);color:#fff;border-radius:999px;padding:.35rem .9rem .35rem .5rem}
.bn-ctl button{width:2.2rem;height:2.2rem;border:0;background:none;color:inherit;font:inherit;font-size:1.05rem;cursor:pointer;border-radius:50%;transition:background .15s}
.bn-ctl button:hover{background:rgba(255,255,255,.18)}
.bn-num{display:flex;align-items:center;gap:.6rem;margin-left:.4rem;font-weight:700;font-size:.9rem;font-variant-numeric:tabular-nums}
.bn-num span+span{color:#b8c4dc}
.bn-bar{position:relative;display:inline-block;width:2.6rem;height:2px;background:rgba(255,255,255,.35);overflow:hidden}
.bn-bar i{position:absolute;inset:0;background:#fff;transform:scaleX(0);transform-origin:left}
.bn-bar.run i{animation:bnfill 5.2s linear forwards}
@keyframes bnfill{to{transform:scaleX(1)}}
.nw-card{display:flex;flex-direction:column;gap:1rem;border-radius:1.6rem;padding:1.7rem 1.6rem 1.5rem;color:#fff;background:linear-gradient(180deg,#2a3f6b,#1d2d52);min-height:30rem}
.nw-h{display:flex;justify-content:space-between;align-items:flex-start;gap:1rem}
.nw-k{font-weight:700;font-size:.8rem;letter-spacing:.22em;color:#b6c4e0}
.nw-h h2{font-weight:900;font-size:1.5rem;margin-top:.2rem}
.nw-go{flex:none;width:3.1rem;height:3.1rem;border:1px solid rgba(255,255,255,.45);border-radius:50%;display:grid;place-items:center;color:#fff;text-decoration:none;font-size:1.2rem;transition:background .2s,color .2s}
.nw-go:hover{background:#fff;color:#1d2d52}
.nw-art{flex:1;min-height:0;overflow:auto;padding:1.1rem 1.1rem 1rem;border-radius:1rem;background:rgba(255,255,255,.07)}
.nw-tag{display:inline-block;background:var(--red);font-weight:900;font-size:.75rem;padding:.1rem .65rem;border-radius:999px;margin-bottom:.5rem}
.nw-art h3{font-weight:900;font-size:1.2rem;line-height:1.5;margin-bottom:.6rem}
.nw-art p{font-size:.93rem;line-height:1.75;color:#dfe7f5;margin-bottom:.5rem}
.nw-meta{color:#c4d0e8;font-size:.9rem}
.nw-meta span{margin-left:.6rem}
.nw-date{color:#93a5c6;font-size:.88rem;margin-top:-.7rem}
.nw-note{color:#8fa1c4;font-size:.78rem;margin-top:-.4rem}
.nw-btns{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.nw-btns a{position:relative;display:block;border:1px solid rgba(255,255,255,.28);border-radius:.9rem;padding:.8rem 1rem;color:#fff;text-decoration:none;transition:background .2s}
.nw-btns a:hover{background:rgba(255,255,255,.12)}
.nw-btns small{display:block;color:#b6c4e0;font-size:.74rem}
.nw-btns b{font-weight:700;font-size:.95rem}
.nw-btns i{position:absolute;right:.8rem;top:.8rem;font-style:normal;font-size:.9rem;opacity:.8}
.hero{padding-top:4.5rem}
@media (max-width:1000px){
  .bn-grid{grid-template-columns:minmax(0,1fr)}
  .bn{min-height:0;aspect-ratio:16/11}
  .nw-card{min-height:0}
}
@media (max-width:520px){.bn{aspect-ratio:4/5}.nw-btns{grid-template-columns:1fr}}
'''
REDUCE = '@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}'
if FRESH: rep(REDUCE, CSS + '@media (prefers-reduced-motion:reduce){.bn-s>img{transform:none!important}.bn-wrap{animation:none!important}}\n' + REDUCE, 'CSS')

HTML = r'''<section class="bn-wrap" aria-label="주요 소식">
    <div class="bn-grid">
      <div class="bn" id="bn" role="region" aria-roledescription="슬라이드" aria-label="주요 소식 슬라이드">
        <a class="bn-s s1 on" href="#org" aria-label="속보 저주단 강예솔 노벨문학상 수상">
          <img src="covers/nobel.jpg" alt="시상식 현장 자료 사진">
          <span class="bn-sh"></span>
          <span class="bn-t"><b class="kk">속보</b><strong class="hd">저주단 강예솔,<br><span class="brush">노벨문학상</span> 수상!</strong><span class="sb">54만 줄짜리 저주문이 세계 문단을 뒤흔들었다</span><em class="cap">※ 사진은 시상식 현장 자료 사진입니다.</em></span>
        </a>
        <a class="bn-s s2" href="#prophet" tabindex="-1">
          <span class="big" aria-hidden="true">淘汰</span>
          <span class="bn-t"><strong class="hd">2027년에도<br><span class="brush">홀로 갑니다!!!!</span></strong><span class="sb">2027 도태 순례를 함께할 신도들의 신청을 받습니다.</span><span class="pill">이미지를 누르시면 교단 소개로 이동됩니다</span></span>
        </a>
        <a class="bn-s s3" href="#days" tabindex="-1">
          <span class="big" aria-hidden="true">審判</span>
          <span class="bn-t"><b class="kk">다음 절기</b><strong class="hd"><span id="bnDn">심판의 밤</span>까지<br><span class="brush" id="bnDd">D-0</span></strong><span class="sb">불 켜진 거리의 연인들이 모두 헤어지기를 기도합니다.</span></span>
        </a>
        <a class="bn-s s4" id="bnPray" href="#pray" tabindex="-1">
          <span class="big" aria-hidden="true">祈禱</span>
          <span class="bn-t"><strong class="hd">오늘도<br><span class="brush">기도합시다</span></strong><span class="sb">오늘의 기도 제목과 기도회 시간을 확인하세요.</span></span>
        </a>
        <div class="bn-ctl">
          <button type="button" id="bnPrev" aria-label="이전 슬라이드">&#8592;</button>
          <button type="button" id="bnPause" aria-label="일시정지">&#10074;&#10074;</button>
          <button type="button" id="bnNext" aria-label="다음 슬라이드">&#8594;</button>
          <span class="bn-num"><span id="bnCur">01</span><span class="bn-bar" id="bnBar"><i></i></span><span id="bnTot">04</span></span>
        </div>
      </div>
      <aside class="nw-card" id="nw" aria-label="도태 속보">
        <div class="nw-h">
          <div><p class="nw-k">DOTAE NEWS</p><h2>도태 속보</h2></div>
          <a class="nw-go" href="#org" aria-label="저주단 소개로 이동">&#8599;</a>
        </div>
        <div class="nw-art">
          <span class="nw-tag">속보</span>
          <h3>저주단 강예솔 작성관, 54만 줄짜리 저주문으로 노벨문학상 수상</h3>
          <p>도태교 저주단의 기도문 작성관 강예솔 씨가 54만 줄에 달하는 저주문을 마침내 완성했고, 이 작품으로 노벨문학상을 받았다고 교단이 밝혔다.</p>
          <p>교단은 모든 줄이 서로 다른 저주였다는 점을 높이 평가했다. 강 작성관은 소감으로 손잡고 걷는 모든 분께 이 영광을 돌린다고 전했다.</p>
          <p>저주문 전문은 교단 사이트에서 순차적으로 공개될 예정이다.</p>
        </div>
        <p class="nw-meta">저주단 기도문 작성관 강예솔<span>저주문 54만 줄</span></p>
        <p class="nw-date" id="nwDate"></p>
        <p class="nw-note">※ 도태교 자체 소식입니다.</p>
        <div class="nw-btns">
          <a href="#org"><small>저주단</small><b>조직도 보기</b><i>&#8599;</i></a>
          <a id="nwPray" href="#pray"><small>오늘의 기도</small><b>기도 목록</b><i>&#8599;</i></a>
        </div>
      </aside>
    </div>
  </section>

  '''
if FRESH: rep('<section class="hero sky">', HTML + '<section class="hero sky">', 'HTML')

if FRESH: rep("hdr.classList.toggle('solid',curId!=='home'||window.scrollY>24);", "hdr.classList.toggle('solid',true);", '헤더')

JS = r'''/* ====== 홈 배너 ====== */
(function(){
  var root=$("#bn");if(!root)return;
  var sl=$$(".bn-s",root),N=sl.length,cur=0,timer=0,play=true;
  var cn=$("#bnCur"),tt=$("#bnTot"),bar=$("#bnBar"),pb=$("#bnPause");
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion:reduce)").matches;
  function z(x){return x<10?"0"+x:""+x;}
  var now=new Date(),td=new Date(now.getFullYear(),now.getMonth(),now.getDate());
  var dt=$("#nwDate");if(dt)dt.textContent=now.getFullYear()+"."+z(now.getMonth()+1)+"."+z(now.getDate());
  var FD=[[2,14,"분노의 날"],[11,11,"대축일"],[12,24,"심판의 밤"],[12,25,"재림의 아침"]],best=FD[0],bd=1e9;
  FD.forEach(function(f){
    var t=new Date(td.getFullYear(),f[0]-1,f[1]);
    if(t<td)t=new Date(td.getFullYear()+1,f[0]-1,f[1]);
    var df=Math.round((t-td)/864e5);
    if(df<bd){bd=df;best=f;}
  });
  $("#bnDn").textContent=best[2];
  $("#bnDd").textContent=bd===0?"오늘":"D-"+bd;
  var pl=$("#p-pray")?"#pray":"#prophet";
  $("#bnPray").setAttribute("href",pl);
  $("#nwPray").setAttribute("href",pl);
  tt.textContent=z(N);
  function show(k){
    cur=((k%N)+N)%N;
    sl.forEach(function(el,i){
      el.classList.toggle("on",i===cur);
      el.setAttribute("tabindex",i===cur?"0":"-1");
    });
    cn.textContent=z(cur+1);
    bar.classList.remove("run");
    if(play&&!reduce){void bar.offsetWidth;bar.classList.add("run");}
  }
  function stop(){if(timer){clearInterval(timer);timer=0;}}
  function start(){
    stop();
    if(!play||reduce)return;
    timer=setInterval(function(){show(cur+1);},5200);
    bar.classList.remove("run");void bar.offsetWidth;bar.classList.add("run");
  }
  $("#bnPrev").addEventListener("click",function(){show(cur-1);start();});
  $("#bnNext").addEventListener("click",function(){show(cur+1);start();});
  pb.addEventListener("click",function(){
    play=!play;
    pb.innerHTML=play?"&#10074;&#10074;":"&#9654;";
    pb.setAttribute("aria-label",play?"일시정지":"재생");
    if(play)start();else{stop();bar.classList.remove("run");}
  });
  root.addEventListener("mouseenter",function(){stop();bar.classList.remove("run");});
  root.addEventListener("mouseleave",function(){start();});
  var sx=null;
  root.addEventListener("touchstart",function(e){sx=e.touches[0].clientX;},{passive:true});
  root.addEventListener("touchend",function(e){
    if(sx===null)return;
    var dx=e.changedTouches[0].clientX-sx;sx=null;
    if(Math.abs(dx)>40){show(cur+(dx<0?1:-1));start();}
  });
  show(0);start();
})();
'''
assert "'''" not in JS
if FRESH: rep('\nroute();\n})();', '\n' + JS + '\nroute();\n})();', 'JS')

if FRESH:
    CHANGED = True

# ===== 사진 슬라이드: 2번(홀로 갑니다)과 4번(기도합시다)에 사진 넣기 =====
if 'covers/road.jpg' not in s:
    IMG_CSS = r"""
/* ===== 배너 사진 슬라이드 ===== */
.bn-s.s2,.bn-s.s4{background:#0f1a33}
.bn-s.s2>img{object-position:50% 32%}
.bn-s.s4>img{object-position:60% 40%}
.bn-s.s4 .hd{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.35)}
.bn-s.s4 .sb{color:#eef3fb}
.bn-s.s4 .brush{background:var(--sun);color:var(--ink)}
"""
    rep(REDUCE, IMG_CSS + REDUCE, 'CSS2')
    rep('<span class="big" aria-hidden="true">淘汰</span>',
        '<img src="covers/road.jpg" alt="갈림길에서 홀로 다른 길을 걷는 사람"><span class="bn-sh"></span>', '슬라이드2')
    rep('<span class="big" aria-hidden="true">祈禱</span>',
        '<img src="covers/pray.jpg" alt="성경 위에서 두 손을 모으고 기도하는 모습"><span class="bn-sh"></span>', '슬라이드4')
    CHANGED = True

if not CHANGED:
    print('이미 모두 적용되어 있습니다.'); sys.exit(0)
shutil.copyfile(P, P + '.bak4')
open(P, 'w', encoding='utf-8').write(s)
print('적용 완료! (원본은 index.html.bak4 로 저장됨)')
