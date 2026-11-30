/* BuildBin Christmas theme: lights, snow, holly, ornaments, trees, walking robot + penguin, dismissable banner. Remove with the CHRISTMAS THEME snippets. All drawings are original. */
(function(){
var R=window.ROOT||'';
var A='aria-hidden="true" focusable="false"';
var hd=document.querySelector('header');
if(hd){
 // Holly sprig (two leaves + three berries), original drawing
 function holly(cls){return '<svg class="xm-deco xm-holly '+cls+'" '+A+' viewBox="0 0 64 44">'+
  '<path d="M30 24C24 14 14 9 2 10c3 3 2 6 6 7-3 2-2 5 1 7 3 0 5 2 6 5 2-2 5-2 7 0 1-3 4-5 8-5z" fill="#15803d"/><path d="M30 24C21 18 12 14 5 12" stroke="#0b4f26" stroke-width="1.2" fill="none"/>'+
  '<path d="M34 24c6-10 16-15 28-14-3 3-2 6-6 7 3 2 2 5-1 7-3 0-5 2-6 5-2-2-5-2-7 0-1-3-4-5-8-5z" fill="#16a34a"/><path d="M34 24c9-6 18-10 25-12" stroke="#0b4f26" stroke-width="1.2" fill="none"/>'+
  '<circle cx="28" cy="29" r="5" fill="#dc2626"/><circle cx="37" cy="29.5" r="5" fill="#c8102e"/><circle cx="32.5" cy="36" r="5" fill="#ef4444"/>'+
  '<circle cx="26.6" cy="27.6" r="1.3" fill="#fff" opacity=".7"/><circle cx="35.6" cy="28" r="1.3" fill="#fff" opacity=".7"/><circle cx="31.1" cy="34.6" r="1.3" fill="#fff" opacity=".7"/></svg>';}
 // Bauble on a string (string length L), sways from the top of the header
 function orn(cls,c,L){return '<svg class="xm-deco xm-orn '+cls+'" '+A+' viewBox="0 0 24 '+(L+26)+'" style="height:'+(L+26)+'px"><path d="M12 0v'+L+'" stroke="#e2e8f0" stroke-opacity=".7" stroke-width="1"/>'+
  '<rect x="9" y="'+L+'" width="6" height="4" rx="1" fill="#f2c14e"/><circle cx="12" cy="'+(L+13)+'" r="10" fill="'+c+'"/>'+
  '<path d="M3 '+(L+11)+'q9 5 18 0" stroke="#fff" stroke-opacity=".55" stroke-width="2" fill="none"/><circle cx="8" cy="'+(L+9)+'" r="2.6" fill="#fff" opacity=".55"/></svg>';}
 // Little decorated Christmas tree with a star and twinkling lights
 function tree(x,s,g){var t='<g transform="translate('+x+','+(80-80*s)+') scale('+s+')"><rect x="25" y="66" width="10" height="12" rx="2" fill="#7c4a1e"/>'+
  '<path d="M30 14L6 46h12L2 68h56L42 46h12z" fill="'+g+'"/><path d="M30 14L6 46h12L2 68h28z" fill="#000" opacity=".12"/>'+
  '<path d="M14 40q16 8 32-2M9 60q22 9 42-2" stroke="#f2c14e" stroke-width="1.6" fill="none"/>';
  [[20,42,'#ef4444'],[38,38,'#60a5fa'],[30,50,'#facc15'],[16,62,'#e879f9'],[44,59,'#ef4444'],[29,64,'#60a5fa']].forEach(function(o,k){t+='<circle class="xm-tl k'+(k%3)+'" cx="'+o[0]+'" cy="'+o[1]+'" r="2.8" fill="'+o[2]+'"/>';});
  return t+'<path class="xm-star" d="M30 3l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z" fill="#facc15"/></g>';}
 var tr='<svg class="xm-deco xm-trees %c" '+A+' viewBox="0 0 104 80">'+tree(0,1,'#15803d')+tree(56,.7,'#166534')+'</svg>';
 var h=holly('hl')+holly('hr')+orn('o1','#c8102e',26)+orn('o2','#f2c14e',48)+orn('o3','#2563eb',14)+orn('o4','#16a34a',40)+orn('o5','#c8102e',22)+orn('o6','#a855f7',52)+
  tr.replace('%c','tl')+tr.replace('%c','tr');
 h+='<div class="xm-deco xm-snow" aria-hidden="true">';
 for(var i=0;i<24;i++){var x=(i*41+7)%100,d=(-(i*1.37)%11).toFixed(2),du=(9+(i%5)*1.6).toFixed(1),c=i%3==0?' s':(i%4==0?' b':'');
  h+='<span class="xm-flake'+c+'" style="left:'+x+'%;animation-delay:'+d+'s;animation-duration:'+du+'s;top:'+(-12-(i%4)*6)+'px"></span>';}
 h+='</div>';
 var cols=['#ef4444','#22c55e','#facc15','#3b82f6','#f97316','#e879f9'];
 h+='<div class="xm-deco xm-lights" aria-hidden="true">';
 for(var j=0;j<70;j++){var c2=cols[j%cols.length];
  h+='<svg class="xm-bulb" '+A+' viewBox="0 0 34 26"><path d="M0 4q17 9 34 0" stroke="#1f3a2a" stroke-width="1.6" fill="none"/>'+
   '<rect x="14" y="7" width="6" height="5" rx="1" fill="#475569"/><g class="g"><ellipse cx="17" cy="17" rx="8" ry="9" fill="'+c2+'" opacity=".35"/>'+
   '<ellipse cx="17" cy="17" rx="4.6" ry="6.4" fill="'+c2+'"/><ellipse cx="15.6" cy="15" rx="1.3" ry="2.2" fill="#fff" opacity=".6"/></g></svg>';}
 h+='</div>';
 // Little BuildBin robot in a Santa hat (faces right)
 h+='<div class="xm-deco xm-walker w1"><svg '+A+' viewBox="0 0 50 56">'+
  '<g class="xm-leg a"><rect x="17" y="44" width="5" height="9" rx="2" fill="#64748b"/><rect x="15" y="51" width="9" height="4" rx="2" fill="#334155"/></g>'+
  '<g class="xm-leg b"><rect x="28" y="44" width="5" height="9" rx="2" fill="#64748b"/><rect x="26" y="51" width="9" height="4" rx="2" fill="#334155"/></g>'+
  '<rect x="9" y="33" width="5" height="10" rx="2.5" fill="#94a3b8" transform="rotate(14 11 34)"/><rect x="37" y="33" width="5" height="10" rx="2.5" fill="#94a3b8" transform="rotate(-24 39 34)"/>'+
  '<rect x="13" y="31" width="25" height="15" rx="4" fill="#cbd5e1"/><rect x="18" y="35" width="15" height="7" rx="2" fill="#15803d"/><circle cx="22" cy="38.5" r="1.6" fill="#facc15"/><circle cx="28" cy="38.5" r="1.6" fill="#ef4444"/>'+
  '<rect x="10" y="13" width="31" height="19" rx="6" fill="#e2e8f0"/><rect x="14" y="17" width="23" height="11" rx="3.5" fill="#0f172a"/>'+
  '<ellipse class="xm-eye" cx="21" cy="21.5" rx="2.2" ry="2.4" fill="#67e8f9"/><ellipse class="xm-eye" cx="30" cy="21.5" rx="2.2" ry="2.4" fill="#67e8f9"/>'+
  '<path d="M22 25.2q3.5 2.3 7 0" stroke="#67e8f9" stroke-width="1.4" fill="none" stroke-linecap="round"/><circle cx="15.5" cy="27" r="1.5" fill="#f472b6" opacity=".6"/><circle cx="35.5" cy="27" r="1.5" fill="#f472b6" opacity=".6"/>'+
  '<path d="M12 14q4-13 20-11q8 2 11 9" fill="#c8102e"/><path d="M42 12q4 3 3 8" stroke="#c8102e" stroke-width="5" stroke-linecap="round" fill="none"/>'+
  '<rect x="9" y="11" width="33" height="5.5" rx="2.7" fill="#fff"/><circle class="xm-pom" cx="45" cy="21" r="3.6" fill="#fff"/></svg></div>';
 // Penguin in a red scarf (faces right)
 h+='<div class="xm-deco xm-walker w2"><svg '+A+' viewBox="0 0 44 50">'+
  '<g class="xm-leg a"><path d="M15 44l-1 4h6z" fill="#f59e0b"/></g><g class="xm-leg b"><path d="M25 44l-1 4h6z" fill="#f59e0b"/></g>'+
  '<ellipse cx="21" cy="29" rx="15" ry="17" fill="#1e293b"/><ellipse cx="24" cy="32" rx="10" ry="13" fill="#f8fafc"/>'+
  '<path d="M8 26q-6 8-2 14q3-6 4-12z" fill="#0f172a"/><path d="M34 26q6 8 2 14q-3-6-4-12z" fill="#0f172a"/>'+
  '<circle cx="22" cy="12" r="10" fill="#1e293b"/><ellipse cx="25" cy="13.5" rx="6.5" ry="6" fill="#f8fafc"/>'+
  '<circle class="xm-eye" cx="27" cy="11.5" r="1.7" fill="#0f172a"/><circle cx="27.6" cy="11" r=".6" fill="#fff"/><circle cx="25" cy="16.5" r="1.4" fill="#f472b6" opacity=".6"/>'+
  '<path d="M30 13l6 1.5-6 2z" fill="#f59e0b"/>'+
  '<path d="M11 20q11 5 22 0v4q-11 5-22 0z" fill="#c8102e"/><path d="M14 22l-3 10 5-1 1-8z" fill="#c8102e"/><path d="M12 24h4M11.5 27h4.5" stroke="#fff" stroke-width="1"/></svg></div>';
 hd.insertAdjacentHTML('afterbegin',h);}
var K='bb-xmas-2026-dismissed';
try{if(localStorage.getItem(K))return;}catch(e){}
var b=document.createElement('div');b.className='xm-banner';b.setAttribute('role','region');b.setAttribute('aria-label','Merry Christmas');
b.innerHTML='<span>'+holly('bh')+' <strong>Merry Christmas from BuildBin.</strong> Looking for a gift you can build together? '+holly('bh')+'</span><a href="'+R+'category/kids.html">Kids projects</a><a href="'+R+'category/led-lighting.html">LED &amp; lighting</a><a href="'+R+'category/robotics.html">Robotics</a><button type="button" aria-label="Dismiss Christmas banner">×</button>';
b.querySelector('button').onclick=function(){b.remove();try{localStorage.setItem(K,'1')}catch(e){}};
document.body.insertBefore(b,document.body.firstChild);
})();
