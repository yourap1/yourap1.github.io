# -*- coding: utf-8 -*-
# 사용법: index.html과 같은 폴더에서  python3 patch_nogate.py
import re, sys, shutil

P = 'index.html'
s = open(P, encoding='utf-8').read()

if 'id="gate"' not in s:
    print('이미 입교 화면이 없는 상태입니다.'); sys.exit(0)

# 1) 입교 화면 HTML 제거
s2, n = re.subn(r'<div class="gate" id="gate".*?</div>\s*</div>\s*', '', s, count=1, flags=re.S)
if n != 1:
    print('적용 실패: 입교 화면 HTML을 찾지 못했습니다.'); sys.exit(1)

# 2) 음악 스크립트 교체
OLD = """var bgm=$('#bgm'),mu=$('#mute');
$('#enter').addEventListener('click',function(){
  $('#gate').classList.add('off');
  bgm.volume=.5;bgm.play().then(function(){mu.hidden=false;}).catch(function(){});
});
mu.addEventListener('click',function(){"""
NEW = """var bgm=$('#bgm'),mu=$('#mute');
bgm.volume=.5;mu.hidden=false;mu.textContent='음악 켜기';
var gev=['pointerdown','keydown','touchend'];
function stopWait(){gev.forEach(function(x){document.removeEventListener(x,startBgm,true);});}
function startBgm(e){
  if(e&&e.target&&e.target.closest&&e.target.closest('#mute'))return;
  bgm.play().then(function(){mu.textContent='음악 끄기';stopWait();}).catch(function(){});
}
gev.forEach(function(x){document.addEventListener(x,startBgm,true);});
startBgm();
mu.addEventListener('click',function(){"""
if s2.count(OLD) != 1:
    print('적용 실패: 음악 스크립트 위치를 찾지 못했습니다.'); sys.exit(1)
s2 = s2.replace(OLD, NEW)

shutil.copyfile(P, P + '.bak3')
open(P, 'w', encoding='utf-8').write(s2)
print('적용 완료! 이제 입교 화면 없이 바로 본 화면이 열립니다. (원본은 index.html.bak3)')
