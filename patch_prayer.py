# -*- coding: utf-8 -*-
# 사용법: index.html과 같은 폴더에서  python3 patch_prayer.py
import sys, shutil

P = 'index.html'
s = open(P, encoding='utf-8').read()
if '/* ====== 기도 ====== */' in s:
    if 'function doy(d){' in s:
        s = s.replace('function doy(d){', 'function doyOf(d){').replace("올해 '+doy(d)+'번째", "올해 '+doyOf(d)+'번째")
        shutil.copyfile(P, P + '.bak2')
        open(P, 'w', encoding='utf-8').write(s)
        print('이전에 적용된 패치의 오류를 고쳤습니다.')
    else:
        print('이미 적용되어 있습니다.')
    sys.exit(0)

def rep(old, new, label):
    global s
    if s.count(old) != 1:
        print('적용 실패: [%s] 위치를 찾지 못했습니다. index.html이 최신 버전인지 확인해 주세요.' % label)
        sys.exit(1)
    s = s.replace(old, new)

CSS = r'''
/* ===== 애니메이션 ===== */
@keyframes fadeUp{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes pgIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes drift{0%,100%{translate:0 0}50%{translate:-2% 3%}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(242,183,5,.65)}100%{box-shadow:0 0 0 20px rgba(242,183,5,0)}}
.page:not([hidden]){animation:pgIn .5s cubic-bezier(.2,.7,.2,1) backwards}
.hero .light,.hero h1,.hero .lead,.hero .cta,.hero .by{animation:fadeUp .9s cubic-bezier(.2,.7,.2,1) backwards}
.hero .light{animation-delay:.05s}.hero h1{animation-delay:.18s}.hero .lead{animation-delay:.34s}.hero .cta{animation-delay:.48s}.hero .by{animation-delay:.6s}
.hero .mark{transform:translate3d(0,var(--py,0px),0);will-change:transform;animation:drift 18s ease-in-out infinite}
.rvon .rv{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
.rvon .rv.in{opacity:1;transform:none}
.dd li{opacity:0;transform:translateY(8px);transition:opacity .25s ease,transform .25s ease}
.menu>li:hover .dd li,.menu>li:focus-within .dd li{opacity:1;transform:none}
@media (max-width:900px){.dd li{opacity:1;transform:none}}
details[open]>.bd{animation:fadeUp .4s backwards}

/* ===== 기도 ===== */
.pr-date{display:flex;flex-wrap:wrap;align-items:baseline;gap:.3rem 1rem;margin-bottom:1rem}
.pr-date b{font-weight:900;font-size:clamp(1.5rem,5vw,2.1rem);letter-spacing:-.01em}
.pr-date span{color:var(--soft);font-size:.95rem}
.badge{display:inline-block;background:var(--sun);color:var(--ink);font-weight:900;font-size:.75rem;padding:.08rem .65rem;border-radius:999px;white-space:nowrap}
.badge.b{background:var(--blue);color:#fff}.badge.g{background:var(--line);color:var(--soft)}.badge.r{background:var(--red);color:#fff}
.pr-card{padding:1.8rem;background:var(--sky);border:1px solid var(--line);border-top:4px solid var(--sun)}
.pr-card .th{color:var(--blue-d);font-weight:700;font-size:.9rem}
.pr-card h3{font-weight:900;font-size:1.45rem;line-height:1.4;margin:.2rem 0 .8rem}
.pr-card .bd{font-family:var(--serif);font-size:1.1rem;line-height:2}
.pr-act{display:flex;flex-wrap:wrap;align-items:center;gap:1rem;margin-top:1.3rem}
.pr-btn{font:inherit;font-weight:900;background:var(--ink);color:#fff;border:0;padding:.75rem 1.8rem;border-radius:2px;cursor:pointer;transition:background .15s,transform .15s}
.pr-btn:hover{background:var(--blue-d)}
.pr-btn:active{transform:translateY(2px)}
.pr-btn.pulse{animation:pulse .7s ease-out}
.pr-stat{color:var(--soft);font-size:.92rem}
.h-sub{font-weight:900;font-size:1.25rem;margin:2.2rem 0 .9rem}
.steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:.6rem}
.steps li{counter-increment:s;display:grid;grid-template-columns:2rem minmax(0,1fr);gap:.8rem;align-items:start;padding:.85rem 1rem;border:1px solid var(--line)}
.steps li::before{content:counter(s);width:1.7rem;height:1.7rem;background:var(--ink);color:#fff;border-radius:50%;display:grid;place-items:center;font-size:.8rem;font-weight:700}
.steps b{font-weight:700}.steps span{display:block;color:var(--soft);font-size:.93rem}
.slots{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem}
.slot{padding:1.1rem 1.2rem;border:1px solid var(--line);background:#fff;transition:opacity .3s,border-color .3s,box-shadow .3s}
.slot.now{border-color:var(--sun);box-shadow:inset 0 3px 0 var(--sun)}
.slot.past{opacity:.5}
.slot .tm{font-weight:900;font-size:1.25rem;display:flex;justify-content:space-between;gap:.5rem;align-items:center}
.slot .nm{font-weight:700;margin-top:.15rem}
.slot .ds{color:var(--soft);font-size:.9rem;margin-top:.2rem}
.up{list-style:none;padding:0;display:grid;gap:.6rem}
.up li{display:grid;grid-template-columns:9rem minmax(0,1fr);gap:1rem;padding:.8rem 1rem;border:1px solid var(--line)}
.up small{display:block;color:var(--blue-d);font-weight:700;font-size:.8rem}
@media (max-width:560px){.up li{grid-template-columns:1fr;gap:.2rem}}
.wk-top{display:flex;align-items:center;justify-content:space-between;gap:.8rem 1rem;flex-wrap:wrap;margin-bottom:1rem}
.wk-top b{font-weight:900;font-size:1.2rem}
.nv2{font:inherit;font-size:.9rem;border:1px solid var(--ink);background:#fff;color:var(--ink);padding:.4rem 1rem;cursor:pointer;border-radius:2px;transition:background .15s,color .15s}
.nv2:hover{background:var(--ink);color:#fff}
.wk{list-style:none;padding:0;display:grid;gap:.7rem}
.wk-row{border:1px solid var(--line);background:#fff}
.wk-row.today{border-color:var(--sun);box-shadow:inset 4px 0 var(--sun)}
.wk-row summary{display:grid;grid-template-columns:6.5rem minmax(0,1fr) auto;gap:1rem;align-items:center;padding:1rem 1.2rem;cursor:pointer;list-style:none}
.wk-row summary::-webkit-details-marker{display:none}
.wk-row .dt b{display:block;font-weight:900;font-size:1.05rem}
.wk-row .dt span{color:var(--soft);font-size:.85rem}
.wk-row .tt small{color:var(--blue-d);font-weight:700;font-size:.8rem;display:block}
.wk-row .tt b{font-weight:700}
.wk-row .bd{padding:0 1.2rem 1.2rem;font-family:var(--serif);line-height:1.95;color:#2a3856}
@media (max-width:560px){.wk-row summary{grid-template-columns:minmax(0,1fr) auto}.wk-row .dt{grid-column:1/-1}}
.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}
.cal .hd{text-align:center;font-weight:700;font-size:.85rem;color:var(--soft);padding:.3rem 0}
.cal button{font:inherit;text-align:left;min-height:4.4rem;padding:.4rem .5rem;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;display:grid;align-content:space-between;transition:background .15s,border-color .15s,transform .15s}
.cal button:hover{background:var(--sky);transform:translateY(-2px)}
.cal button.today{border-color:var(--sun);box-shadow:inset 0 3px 0 var(--sun)}
.cal button.sel{background:var(--ink);color:#fff;border-color:var(--ink)}
.cal .n{font-weight:900}
.cal .t{font-size:.72rem;color:var(--soft);line-height:1.3}
.cal button.sel .t{color:#c9d8ea}
.cal button.sp .n::after{content:"";display:inline-block;width:.45rem;height:.45rem;background:var(--red);border-radius:50%;margin-left:.3rem;vertical-align:middle}
.cal-det{margin-top:1.4rem}
@media (max-width:560px){.cal button{min-height:3.2rem;padding:.3rem}.cal .t{display:none}}
.tp-h{font-weight:900;font-size:1.15rem;margin:1.8rem 0 .7rem;display:flex;align-items:center;gap:.6rem}
.tp{display:grid;gap:.6rem}
.tp details{border:1px solid var(--line);background:#fff}
.tp summary{padding:.9rem 1.2rem;cursor:pointer;font-weight:700;display:flex;justify-content:space-between;gap:1rem;list-style:none}
.tp summary::-webkit-details-marker{display:none}
.tp summary small{color:var(--blue-d);font-weight:500;white-space:nowrap}
.tp .bd{padding:0 1.2rem 1.1rem;font-family:var(--serif);line-height:1.95}
.lit{display:grid;gap:1.2rem}
.lit .pr-card .bd{font-size:1.08rem}
.hp-slot{margin-top:1rem;color:var(--soft);font-size:.95rem}
'''

REDUCE = '@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}'
rep(REDUCE,
    CSS + '@media (prefers-reduced-motion:reduce){.rvon .rv{opacity:1!important;transform:none!important}.hero *,.page,.hero .mark{animation:none!important}}\n' + REDUCE,
    'CSS')

rep("{id:'new',label:'신약성서'},", "{id:'new',label:'신약성서'},\n  {id:'prayer',label:'기도'},", '메뉴')

HTML = r'''<!-- ===== 기도 ===== -->
<article class="page" id="p-pray" data-group="prayer" data-nav="오늘의 기도" data-title="오늘의 기도" hidden>
  <div id="prToday"></div>
</article>

<article class="page" id="p-week" data-group="prayer" data-nav="이번 주 기도 목록" data-title="이번 주 기도 목록" hidden>
  <div id="prWeek"></div>
</article>

<article class="page" id="p-cal" data-group="prayer" data-nav="기도 달력" data-title="기도 달력" hidden>
  <p class="intro" style="margin-bottom:1.2rem">날짜를 누르면 그날의 기도 제목과 기도문을 볼 수 있습니다. 빨간 점은 도태력 절기입니다.</p>
  <div id="prCal"></div>
</article>

<article class="page" id="p-topics" data-group="prayer" data-nav="기도제목 모음" data-title="기도제목 모음" hidden>
  <p class="intro">요일마다 기도 주제가 정해져 있고, 한 주제 안에서 네 가지 제목이 매주 돌아가며 올라옵니다. 각 제목 옆에는 다음 기도일이 표시됩니다.</p>
  <div id="prTopics"></div>
</article>

<article class="page" id="p-liturgy" data-group="prayer" data-nav="도태 기도문" data-title="도태 기도문" hidden>
  <div class="lit">
    <div class="pr-card"><p class="th">시작 선언</p><h3>함께 외치는 구호</h3><p class="bd">도태신이시여, 오늘도 홀로 서 있습니다. 홀로 서 있어도 온전합니다.</p></div>
    <div class="pr-card"><p class="th">아침 기도</p><h3>아침 기도문</h3><p class="bd">도태신이시여, 새 아침을 홀로 맞게 하심에 감사합니다. 오늘 마주칠 모든 커플 앞에서 평정을 잃지 않게 하시고, 혼자라는 이유로 스스로를 낮추지 않게 하소서. 하루의 끝에 오늘도 살아 있음에 감사하며 잠들게 하소서. 아멘.</p></div>
    <div class="pr-card"><p class="th">저녁 기도</p><h3>저녁 기도문</h3><p class="bd">도태신이시여, 오늘 하루도 홀로 걸었으나 온전했음에 감사합니다. 닿지 못한 연락과 이루지 못한 만남을 마음에 담아 두지 않게 하소서. 내일도 같은 자리에서 같은 평화를 누리게 하소서. 아멘.</p></div>
    <div class="pr-card"><p class="th">마침</p><h3>마침 선언</h3><p class="bd">혼자여도 온전하다. 도태는 영원하리라. 아멘.</p></div>
  </div>
</article>

<!-- ===== 게송 ===== -->'''
rep('<!-- ===== 게송 ===== -->', HTML, 'HTML')

JS = r'''/* ====== 기도 ====== */
var WK=["일","월","화","수","목","금","토"];
var TH=["주일 감사","교단과 교주","솔로 위로","저주단","선교와 전도","금요 심야","독락의 날"];
var PT=[
["홀로 있음에 감사하는 기도","도태신이시여, 오늘도 연락 한 통 없는 휴대폰을 지켜 주심에 감사합니다. 방해받지 않는 일요일 오후가 곧 은혜임을 알게 하소서."],
["늦잠의 은혜를 구하는 기도","누가 깨우지도 않고 누구를 만날 약속도 없는 아침을 주신 도태신께 감사합니다. 이불 속에서 맞는 이 평화가 오래 이어지게 하소서."],
["주일 저녁의 불안을 이기는 기도","월요일이 다가오는 저녁, 마음이 가라앉는 신도들과 함께하소서. 혼자라는 사실이 아니라 혼자여도 괜찮다는 사실을 기억하게 하소서."],
["한 주를 돌아보는 감사 기도","지난 한 주 동안 커플을 보고도 눈을 흘기는 데 그친 절제에 감사합니다. 다음 주에도 마음의 평정을 잃지 않게 하소서."],
["교주 김이준을 위한 기도","재림하신 도태신, 교주 김이준의 걸음을 지켜 주소서. 그의 곁에서 맞잡은 손이 저절로 떨어지는 표징이 오늘도 나타나게 하소서."],
["사도단과 단장들을 위한 기도","교단을 섬기는 일곱 단의 단장과 단원들에게 지혜와 인내를 주소서. 회의가 길어져도 서로를 미워하지 않게 하소서."],
["교단의 하나됨을 구하는 기도","교단이 나뉘지 않게 하소서. 어느 신도가 먼저 연애를 시작하더라도 정죄하지 않고 조용히 파문하게 하소서."],
["새로 입교한 신도를 위한 기도","오늘 처음 입교하기를 누른 신도들에게 복을 주소서. 이곳이 외로움이 줄어드는 자리임을 깨닫게 하소서."],
["연애로 슬퍼하는 자를 위한 기도","마음이 무너진 이들의 곁에 계셔 주소서. 슬픔이 깊어도 자신의 가치는 그대로임을 잊지 않게 하소서."],
["밤을 지새우는 자를 위한 기도","잠들지 못하고 지난 대화창을 올려보는 이들을 위로하소서. 내일 아침에는 새로운 희망이 있게 하소서."],
["고백을 앞둔 신도를 위한 기도","고백을 준비하는 신도에게 용기와 함께 각오를 주소서. 결과가 어떠하든 그의 가치는 변하지 않음을 알게 하소서."],
["차인 자를 위한 기도","오늘 거절당한 모든 이들의 곁에 계셔 주소서. 이름을 틀리게 불린 자, 읽고도 답을 받지 못한 자에게도 평안을 주소서."],
["손잡고 걷는 자들을 위한 기도","거리에서 팔짱을 끼고 걷는 이들이 오늘따라 보폭이 맞지 않게 하소서. 한 사람만 신호를 놓쳐 잠시 떨어져 걷게 하소서."],
["데이트 코스를 위한 기도","약속 장소에 도착했으나 주차할 자리가 없게 하소서. 예약한 시간이 하필 한 시간 어긋나게 하소서."],
["닭살 멘트를 하는 자들을 위한 기도","공공장소에서 애칭을 부르는 이들의 목이 갑자기 간지럽게 하소서. 그 소리가 신도들의 귀에 닿지 않게 하소서."],
["기념일을 앞둔 커플을 위한 기도","기념일 선물이 서로 겹치게 하소서. 같은 시각에 같은 서프라이즈를 준비하여 둘 다 놀라지 못하게 하소서."],
["길거리 전도사를 위한 기도","번화가에서 도태의 복음을 전하는 전도사에게 힘을 주소서. 전단을 받아 주는 단 한 사람이 있게 하소서."],
["온라인 전도사를 위한 기도","댓글창에서 복음을 전하는 이들에게 평정을 주소서. 차단당해도 낙심하지 않게 하소서."],
["아직 연애 중인 이웃을 위한 기도","아직 커플인 이웃에게도 도태의 빛이 비치게 하소서. 언젠가 스스로 이 교단을 찾아오게 하소서."],
["도태교의 확장을 위한 기도","이 사이트가 더 많은 외로운 이들에게 닿게 하소서. 링크를 받은 친구가 읽고 그냥 넘기지 않게 하소서."],
["약속 없는 금요일 밤을 위한 기도","모두가 어딘가로 향하는 금요일 저녁에 집에 있는 이들과 함께하소서. 이 밤이 쓸쓸함이 아니라 자유로 기억되게 하소서."],
["단톡방의 침묵을 위한 기도","아무도 말하지 않는 단톡방을 보며 마음 쓰는 이들을 위로하소서. 울리지 않는 알림이 곧 평화임을 알게 하소서."],
["타인의 사진을 넘겨 보는 손을 위한 기도","남의 행복한 사진을 스크롤하는 손가락이 멈추게 하소서. 비교하는 마음이 올라올 때마다 휴대폰을 내려놓게 하소서."],
["심야 기도회의 졸음을 이기는 기도","자정이 가까워도 깨어 기도하는 신도들에게 힘을 주소서. 졸더라도 아멘만은 놓치지 않게 하소서."],
["나를 위한 하루를 구하는 기도","누구의 눈치도 보지 않고 쓰는 토요일이 되게 하소서. 하고 싶은 것을 하고 싶은 시간에 하게 하소서."],
["취미와 독락을 위한 기도","혼자서도 충분히 즐거운 시간을 주소서. 취미가 곧 나의 동반자임을 깨닫게 하소서."],
["혼자 떠나는 여행을 위한 기도","혼자 길을 나서는 신도들의 걸음을 지켜 주소서. 낯선 곳에서도 외롭지 않고 자유롭게 하소서."],
["자신을 사랑하는 기도","스스로를 미워하던 마음을 내려놓게 하소서. 거울 속의 얼굴이 가장 오래 함께할 벗임을 알게 하소서."]
];
var SPD={
"2-14":["분노의 날 특별 기도","거리를 가득 채운 연인들 앞에서도 평정을 잃지 않게 하소서. 오늘 하루 우리의 눈흘김이 너무 오래 가지 않게 하소서.","분노의 날"],
"11-11":["대축일 감사 기도","숫자 1이 네 개 늘어선 오늘, 홀로 서 있는 모든 신도의 위엄을 지켜 주소서. 오늘만큼은 외롭지 않고 당당하게 하소서.","대축일"],
"12-24":["심판의 밤 특별 기도","불 켜진 거리마다 연인들이 가득한 이 밤, 신도들이 집 안에서 평안하게 하소서. 문 밖의 소음이 창문을 넘지 않게 하소서.","심판의 밤"],
"12-25":["재림의 아침 감사 기도","늦잠을 자고 일어난 이 아침에 홀로 있음을 감사합니다. 지난밤을 무사히 견딘 모든 신도를 축복하소서.","재림의 아침"]
};
var SL=[
["05:30","06:00","새벽 도태기도회","교주와 교단을 위한 합심 기도"],
["12:30","13:00","점심 중보기도","오늘의 기도 제목으로 드리는 중보"],
["19:30","20:30","저녁 기도회","성가단의 게송과 함께하는 기도회"],
["23:00","23:30","심야 기도회","불 꺼진 방에서 홀로 드리는 기도"]
];
function p2(n){return n<10?"0"+n:""+n;}
function key(d){return d.getFullYear()+"-"+p2(d.getMonth()+1)+"-"+p2(d.getDate());}
function day0(d){return new Date(d.getFullYear(),d.getMonth(),d.getDate());}
function addD(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);}
function mon(d){var x=day0(d);return addD(x,-((x.getDay()+6)%7));}
function ds(d){return d.getFullYear()+"년 "+(d.getMonth()+1)+"월 "+d.getDate()+"일 "+WK[d.getDay()]+"요일";}
function md(d){return (d.getMonth()+1)+"월 "+d.getDate()+"일";}
function doyOf(d){return Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())-Date.UTC(d.getFullYear(),0,0))/864e5);}
function tf(d){
  var w=d.getDay(),u=Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()),k=Math.floor((u-Date.UTC(2023,0,2))/6048e5)%4;
  if(k<0)k+=4;
  var sp=SPD[(d.getMonth()+1)+"-"+d.getDate()];
  if(sp)return {sp:1,th:"도태력 절기 · "+sp[2],title:sp[0],body:sp[1],id:-1};
  var t=PT[w*4+k];
  return {sp:0,th:TH[w],title:t[0],body:t[1],id:w*4+k};
}
function ld(){try{return JSON.parse(localStorage.getItem("dtPray")||"{}");}catch(e){return {};}}
function sv(o){try{localStorage.setItem("dtPray",JSON.stringify(o));}catch(e){}}
function streak(){var o=ld(),d=day0(new Date()),n=0;if(!o[key(d)])d=addD(d,-1);while(o[key(d)]){n++;d=addD(d,-1);}return n;}
function hm(s){var a=s.split(":");return +a[0]*60+(+a[1]);}
function leftTxt(m){return m>=60?Math.floor(m/60)+"시간 "+(m%60?m%60+"분 ":"")+"뒤":m+"분 뒤";}
function slotList(now){
  var m=now.getHours()*60+now.getMinutes();
  return SL.map(function(s){var a=hm(s[0]),b=hm(s[1]);return {s:s,st:(m>=a&&m<b)?"now":(m<a?"next":"past"),left:a-m};});
}
/*DOM*/
var prLast=key(new Date()),wo=0,nowD=day0(new Date()),cy=nowD.getFullYear(),cm=nowD.getMonth(),cd=nowD;
function cardH(d){var t=tf(d);return '<div class="pr-card"><p class="th">'+(t.sp?'<span class="badge r">절기</span> ':'')+t.th+'</p><h3>'+t.title+'</h3><p class="bd">'+t.body+'</p></div>';}
function statTxt(){var c=ld()[key(new Date())]||0,s=streak();return c?"오늘 "+c+"번 기도했습니다. 연속 "+s+"일째입니다.":(s?"연속 "+s+"일째 기도 중입니다. 오늘도 이어가세요.":"아직 오늘의 기도를 드리지 않았습니다.");}
function slotsH(){
  return slotList(new Date()).map(function(x){
    var b=x.st==="now"?'<span class="badge">진행 중</span>':(x.st==="past"?'<span class="badge g">종료</span>':'<span class="badge b">'+leftTxt(x.left)+'</span>');
    return '<div class="slot '+x.st+'"><p class="tm">'+x.s[0]+' ~ '+x.s[1]+b+'</p><p class="nm">'+x.s[2]+'</p><p class="ds">'+x.s[3]+'</p></div>';
  }).join("");
}
function slotTxt(){
  var l=slotList(new Date()),i;
  for(i=0;i<l.length;i++)if(l[i].st==="now")return "지금은 "+l[i].s[2]+" 시간입니다.";
  for(i=0;i<l.length;i++)if(l[i].st==="next")return "다음 기도회는 "+l[i].s[0]+" "+l[i].s[2]+"입니다. "+leftTxt(l[i].left)+" 시작합니다.";
  return "오늘의 기도회가 모두 끝났습니다. 내일 05:30 새벽 도태기도회에서 만나요.";
}
function renderToday(){
  var d=day0(new Date()),up="",i,e,u;
  for(i=1;i<=3;i++){e=addD(d,i);u=tf(e);up+='<li><span><b>'+md(e)+" "+WK[e.getDay()]+'요일</b></span><span><small>'+u.th+'</small>'+u.title+'</span></li>';}
  $("#prToday").innerHTML=
    '<div class="pr-date"><b>'+ds(d)+'</b><span>올해 '+doyOf(d)+'번째 기도일</span></div>'+cardH(d)+
    '<div class="pr-act"><button type="button" class="pr-btn" id="prBtn">오늘의 기도 드리기</button><span class="pr-stat" id="prStat">'+statTxt()+'</span></div>'+
    '<h3 class="h-sub">기도 순서</h3><ol class="steps">'+
    '<li><div><b>시작 선언</b><span>도태신이시여, 오늘도 홀로 서 있습니다.</span></div></li>'+
    '<li><div><b>감사 기도</b><span>홀로 있음에 감사하는 한 문장을 말합니다.</span></div></li>'+
    '<li><div><b>오늘의 기도 제목</b><span>위의 기도문을 소리 내어 읽습니다.</span></div></li>'+
    '<li><div><b>중보 기도</b><span>교주 김이준과 동료 신도를 위해 한 줄씩 기도합니다.</span></div></li>'+
    '<li><div><b>마침</b><span>도태는 영원하리라. 아멘.</span></div></li></ol>'+
    '<h3 class="h-sub">오늘의 기도회</h3><div class="slots" id="prSlots">'+slotsH()+'</div>'+
    '<h3 class="h-sub">다가오는 기도</h3><ul class="up">'+up+'</ul>';
}
function renderWeek(){
  var td=day0(new Date()),b=addD(mon(td),wo*7),e=addD(b,6),rows="",i,d,t,bd,isT;
  for(i=0;i<7;i++){
    d=addD(b,i);t=tf(d);isT=key(d)===key(td);
    bd=isT?'<span class="badge">오늘</span>':(d<td?'<span class="badge g">완료</span>':'<span class="badge b">예정</span>');
    rows+='<li class="wk-row'+(isT?" today":"")+'"><details'+(isT?" open":"")+'><summary><span class="dt"><b>'+md(d)+'</b><span>'+WK[d.getDay()]+'요일</span></span><span class="tt"><small>'+t.th+'</small><b>'+t.title+'</b></span>'+bd+'</summary><p class="bd">'+t.body+'</p></details></li>';
  }
  $("#prWeek").innerHTML='<div class="wk-top"><b>'+md(b)+' ~ '+md(e)+'</b><span><button type="button" class="nv2" data-a="p">이전 주</button> <button type="button" class="nv2" data-a="t">이번 주</button> <button type="button" class="nv2" data-a="n">다음 주</button></span></div><ul class="wk">'+rows+'</ul>';
}
function renderCal(){
  var first=new Date(cy,cm,1),n=new Date(cy,cm+1,0).getDate(),h="",i,d,t,k,tk=key(new Date());
  WK.forEach(function(w){h+='<span class="hd">'+w+'</span>';});
  for(i=0;i<first.getDay();i++)h+="<span></span>";
  for(i=1;i<=n;i++){
    d=new Date(cy,cm,i);t=tf(d);k=key(d);
    h+='<button type="button" data-k="'+k+'" class="'+(k===tk?"today ":"")+(key(cd)===k?"sel ":"")+(t.sp?"sp":"")+'"><span class="n">'+i+'</span><span class="t">'+(t.sp?"절기":t.th)+'</span></button>';
  }
  $("#prCal").innerHTML='<div class="wk-top"><b>'+cy+'년 '+(cm+1)+'월</b><span><button type="button" class="nv2" data-a="p">이전 달</button> <button type="button" class="nv2" data-a="t">이번 달</button> <button type="button" class="nv2" data-a="n">다음 달</button></span></div><div class="cal">'+h+'</div><div class="cal-det"><p class="pr-date"><b>'+ds(cd)+'</b></p>'+cardH(cd)+'</div>';
}
function nextOf(id){var td=day0(new Date()),i,d;for(i=0;i<=84;i++){d=addD(td,i);if(tf(d).id===id)return {d:d,i:i};}return null;}
function renderTopics(){
  var h="",w,k,id,t,nx;
  for(w=0;w<7;w++){
    h+='<h3 class="tp-h">'+WK[w]+'요일<span class="badge b">'+TH[w]+'</span></h3><div class="tp">';
    for(k=0;k<4;k++){
      id=w*4+k;t=PT[id];nx=nextOf(id);
      h+='<details><summary><span>'+t[0]+'</span><small>'+(nx?(nx.i===0?"오늘 기도":"다음 "+md(nx.d)+" ("+WK[nx.d.getDay()]+")"):"")+'</small></summary><p class="bd">'+t[1]+'</p></details>';
    }
    h+="</div>";
  }
  $("#prTopics").innerHTML=h;
}
function renderHome(){
  var el=$("#hPrayBody");if(!el)return;
  el.innerHTML=cardH(day0(new Date()))+'<p class="hp-slot" id="hpSlot">'+slotTxt()+'</p>';
}
function renderAll(){renderToday();renderWeek();renderCal();renderTopics();renderHome();}

$("#p-home .verse").insertAdjacentHTML("afterend",'<section class="wrap sec" id="hPray"><div class="sec-h"><h2>오늘의 기도</h2><a href="#pray">기도 전체 보기 +</a></div><div id="hPrayBody"></div></section>');
var fn=$(".foot nav");if(fn)fn.insertAdjacentHTML("beforeend",'<a href="#pray">기도</a>');
renderAll();

$("#prToday").addEventListener("click",function(e){
  var b=e.target.closest("#prBtn");if(!b)return;
  var o=ld(),k=key(new Date());o[k]=(o[k]||0)+1;sv(o);
  $("#prStat").textContent=statTxt();
  b.classList.remove("pulse");void b.offsetWidth;b.classList.add("pulse");
});
$("#prWeek").addEventListener("click",function(e){
  var b=e.target.closest("[data-a]");if(!b)return;
  var a=b.dataset.a;wo=a==="p"?wo-1:(a==="n"?wo+1:0);renderWeek();
});
$("#prCal").addEventListener("click",function(e){
  var b=e.target.closest("button");if(!b)return;
  if(b.dataset.a){
    var a=b.dataset.a;
    if(a==="t"){var t=day0(new Date());cy=t.getFullYear();cm=t.getMonth();cd=t;}
    else{cm+=a==="p"?-1:1;var f=new Date(cy,cm,1);cy=f.getFullYear();cm=f.getMonth();cd=f;var t2=day0(new Date());if(t2.getFullYear()===cy&&t2.getMonth()===cm)cd=t2;}
    renderCal();return;
  }
  if(b.dataset.k){var p=b.dataset.k.split("-");cd=new Date(+p[0],+p[1]-1,+p[2]);renderCal();}
});
setInterval(function(){
  var k=key(new Date());
  if(k!==prLast){prLast=k;renderAll();return;}
  var s=$("#prSlots");if(s)s.innerHTML=slotsH();
  var h=$("#hpSlot");if(h)h.textContent=slotTxt();
},30000);

/* ====== 부드러운 애니메이션 ====== */
var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion:reduce)").matches;
if("IntersectionObserver" in window&&!reduce){
  document.documentElement.classList.add("rvon");
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(!e.isIntersecting)return;
      var el=e.target;io.unobserve(el);el.classList.add("in");
      var dl=parseFloat(el.style.getPropertyValue("--d"))||0;
      setTimeout(function(){el.classList.remove("rv","in");el.style.removeProperty("--d");},(.95+dl)*1000);
    });
  },{threshold:.12,rootMargin:"0px 0px -6% 0px"});
  var seen=[];
  $$(".tile,.sec-h,.day,.strip a,.verse .wrap>*,.p-card,.tri article,.quotes blockquote,.creed article,.orgtop,.orgs article,.gs li,.verses>p,.note,.pr-card,.steps li,.slot,.wk-row,.tp details,.up li,#hPray .sec-h").forEach(function(el){
    var par=el.parentNode,i=seen.indexOf(par);
    if(i<0){seen.push(par);i=seen.length-1;par._rv=0;}
    el.classList.add("rv");
    el.style.setProperty("--d",(Math.min(par._rv++,8)*.07)+"s");
    io.observe(el);
  });
}
var mk=$(".hero .mark"),raf=0;
if(mk&&!reduce)window.addEventListener("scroll",function(){
  if(raf)return;
  raf=requestAnimationFrame(function(){raf=0;mk.style.setProperty("--py",(Math.min(window.scrollY,900)*.14)+"px");});
},{passive:true});
var dst=document.createElement("style"),dcs="";
for(var q=1;q<=14;q++)dcs+=".dd li:nth-child("+q+"){transition-delay:"+(q*.025)+"s}";
dst.textContent=dcs;document.head.appendChild(dst);
'''
assert "'''" not in JS
rep('\nroute();\n})();', '\n' + JS + '\nroute();\n})();', 'JS')

shutil.copyfile(P, P + '.bak')
open(P, 'w', encoding='utf-8').write(s)
print('적용 완료! (원본은 index.html.bak 으로 저장됨)')
