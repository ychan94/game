// KILNBORN UI v2. Run from any directory: node tools/ui_art/make_ui_v2.cjs
// Dependency-free, integer pixels only. No game code or import metadata is touched.
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../..');
const out = path.join(root, 'assets/sprites/ui');
const sheetPath = path.join(root, 'work/2026-12-02-UI다듬기/ui_v2_sheet.png');
const C = {
  ink:'#0a070c', lacquer:'#1d1622', deep:'#120d14', gold:'#d9a441',
  goldShade:'#8a6420', brass:'#a8803c', brown:'#6b4a2a', woodHi:'#5a4430',
  red:'#a3302a', redHi:'#d8584a', redLo:'#6a1a16', wood:'#3a2a20', woodLo:'#22180f',
  paper:'#e8dcc4', paperHi:'#fff6e4', jade:'#7fb8a4', jadeHi:'#c8ecd8', jadeLo:'#4a7a6a',
  jadeDeep:'#35574d', lock:'#2a2228', lockHi:'#4a4058', muted:'#6b6478',
  off:'#26212c', offEdge:'#3a3346', white:'#f6f0e4', silver:'#d1ccd4', silverHi:'#f6f4f8',
};
function rgba(hex) { return hex ? [...hex.match(/[a-f\d]{2}/gi).map(x=>parseInt(x,16)),255] : [0,0,0,0]; }
class Raster {
  constructor(w,h) { this.w=w; this.h=h; this.data=Buffer.alloc(w*h*4); }
  pixel(x,y,color) {
    if(x<0||y<0||x>=this.w||y>=this.h)return;
    const c=Array.isArray(color)?color:rgba(color); const p=(y*this.w+x)*4;
    for(let i=0;i<4;i++)this.data[p+i]=c[i];
  }
  get(x,y) { return [...this.data.subarray((y*this.w+x)*4,(y*this.w+x)*4+4)]; }
  rect(x,y,w,h,color) { const c=rgba(color); for(let j=y;j<y+h;j++)for(let i=x;i<x+w;i++)this.pixel(i,j,c); }
  box(x,y,w,h,color,cut=1) {
    const c=rgba(color);
    for(let j=0;j<h;j++)for(let i=0;i<w;i++) {
      const dx=Math.min(i,w-1-i),dy=Math.min(j,h-1-j);
      if(dx+dy>=cut)this.pixel(x+i,y+j,c);
    }
  }
  line(x0,y0,x1,y1,color) {
    const dx=Math.abs(x1-x0),sx=x0<x1?1:-1,dy=-Math.abs(y1-y0),sy=y0<y1?1:-1;
    let e=dx+dy;
    for(;;){this.pixel(x0,y0,color);if(x0===x1&&y0===y1)break;const e2=2*e;if(e2>=dy){e+=dy;x0+=sx;}if(e2<=dx){e+=dx;y0+=sy;}}
  }
  circle(cx,cy,r,color) { const c=rgba(color);for(let y=0;y<this.h;y++)for(let x=0;x<this.w;x++)if((x-cx)**2+(y-cy)**2<=r*r)this.pixel(x,y,c); }
  polygon(points,color) {
    for(let y=0;y<this.h;y++)for(let x=0;x<this.w;x++){
      let inside=false;
      for(let i=0,j=points.length-1;i<points.length;j=i++){
        const [xi,yi]=points[i],[xj,yj]=points[j];
        if(((yi>y)!==(yj>y)) && x<(xj-xi)*(y-yi)/(yj-yi)+xi)inside=!inside;
      }
      if(inside)this.pixel(x,y,color);
    }
  }
  paste(src,x,y,scale=1) { for(let j=0;j<src.h;j++)for(let i=0;i<src.w;i++){const c=src.get(i,j);if(c[3])for(let v=0;v<scale;v++)for(let u=0;u<scale;u++)this.pixel(x+i*scale+u,y+j*scale+v,c);} }
}
function inset(im,n,color,cut=1){im.box(n,n,im.w-2*n,im.h-2*n,color,cut);}
function board(w,h,edge,fill){const im=new Raster(w,h);inset(im,0,C.ink);inset(im,1,edge);inset(im,3,fill,0);return im;}
const sprites=[];
function add(name,im,m=0){sprites.push({name,im,m});return im;}

// The middle strips are constant across their stretch direction. Detail stays inside m.
let im=board(32,32,C.gold,C.red);
im.rect(3,3,26,2,C.redHi);im.rect(3,26,26,3,C.redLo);
im.rect(3,29,26,2,C.goldShade);
add('btn_main_9',im,8);
let down=new Raster(32,32);
const downPlate=board(32,31,C.gold,C.red);
downPlate.rect(3,1,26,1,C.goldShade);downPlate.rect(3,3,26,3,C.redLo);
downPlate.rect(3,27,26,2,C.redHi);
down.rect(1,0,30,1,C.ink);down.paste(downPlate,0,1);
add('btn_main_down_9',down,8);
im=board(32,32,C.brass,C.wood);im.rect(3,3,26,2,C.woodHi);im.rect(3,27,26,2,C.woodLo);
add('btn_sub_9',im,8);
add('btn_off_9',board(32,32,C.offEdge,C.off),8);
im=board(32,32,C.brass,C.paper);
// Open bottom, with side rails continuing to the baseline (no protruding feet).
im.rect(0,29,32,3,C.ink);im.rect(1,29,30,3,C.brass);im.rect(3,29,26,3,C.paper);
im.rect(3,3,26,1,C.paperHi);
im.line(27,3,28,4,C.brass);im.line(26,3,28,5,C.brass);
im.pixel(26,3,C.paperHi);im.line(27,3,27,4,C.paperHi);im.line(28,3,28,5,C.paperHi);
add('tab_on_9',im,8);
im=board(32,32,C.brown,'#2a2030');im.rect(3,3,26,1,'#4a3544');
add('tab_off_9',im,8);
im=board(24,24,C.brown,C.deep);im.rect(3,3,18,2,C.ink);im.rect(3,21,18,1,C.goldShade);
add('chip_slot_9',im,8);
im=new Raster(18,18);im.circle(8.5,8.5,8.5,C.ink);im.circle(8.5,8.5,7.5,C.brass);im.circle(8.5,8.5,5.5,null);
for(let y=0;y<8;y++)for(let x=0;x<18;x++){const d=Math.hypot(x-8.5,y-8.5);if(d>6.5&&d<=7.5)im.pixel(x,y,C.gold);}
add('medal',im);
im=new Raster(48,48);inset(im,0,C.ink);inset(im,2,C.brown);inset(im,3,C.lacquer);inset(im,5,C.brass);inset(im,6,C.lacquer,0);
add('panel_lacquer_9',im,12);
im=new Raster(12,12);
im.rect(1,1,11,2,C.goldShade);im.rect(1,1,2,11,C.goldShade);
im.rect(0,0,11,1,C.gold);im.rect(0,0,1,11,C.gold);
im.line(3,3,8,3,C.brass);im.line(3,3,3,8,C.brass);
im.line(6,7,8,9,C.goldShade);im.line(8,9,10,7,C.goldShade);
im.line(7,4,10,7,C.gold);im.line(10,7,7,10,C.gold);im.line(7,10,4,7,C.gold);im.line(4,7,7,4,C.gold);
im.pixel(7,7,C.gold);add('panel_corner_gold',im);
im=board(24,16,C.brass,C.paper);im.rect(3,3,18,1,C.paperHi);im.rect(0,14,24,2,C.ink);
add('name_tag_9',im,6);
im=board(32,40,C.silver,C.lacquer);im.rect(3,1,26,1,C.silverHi);im.rect(3,3,26,3,C.silver);
im.rect(3,34,26,2,C.silver);im.rect(3,36,26,3,C.ink);add('card_frame_9',im,8);
im=board(32,40,C.gold,C.lacquer);inset(im,3,C.goldShade,0);inset(im,4,C.lacquer,0);
im.rect(4,4,24,3,C.gold);im.rect(4,33,24,1,C.goldShade);im.rect(3,34,26,2,C.gold);
im.rect(3,36,26,3,C.ink);add('card_yobyeon_9',im,8);
im=new Raster(32,40);inset(im,0,C.offEdge,1);inset(im,2,C.white,1);inset(im,4,null,0);
add('card_pick_9',im,8);
im=board(32,20,C.brown,C.deep);im.rect(3,3,26,2,C.ink);add('toggle_track_9',im,7);
im=new Raster(24,16);inset(im,0,C.ink,1);inset(im,1,C.jade,0);
im.rect(1,1,22,2,C.jadeHi);im.rect(1,13,22,2,C.jadeLo);add('toggle_knob_9',im,6);

// Medallions: radial bands are discrete pixel colors, never antialiased gradients.
im=new Raster(40,40);im.circle(19.5,19.5,19.5,C.ink);im.circle(19.5,19.5,18.5,C.gold);
im.circle(19.5,19.5,16.5,C.jadeDeep);im.circle(19.5,18.5,15.5,C.jadeLo);im.circle(19.5,17.5,13.5,C.jade);
// Glaze highlight and two perimeter-only crazing lines; the number field remains plain.
im.line(10,9,14,7,C.jadeHi);im.line(9,10,9,12,C.jadeHi);
im.line(30,12,29,16,C.jadeLo);im.line(29,16,32,18,C.jadeLo);
im.line(10,29,14,31,C.jadeDeep);im.line(14,31,15,34,C.jadeDeep);
add('stage_node',im);
im=new Raster(40,40);im.circle(19.5,19.5,19.5,C.ink);im.circle(19.5,19.5,18.5,C.lockHi);im.circle(19.5,19.5,16.5,C.lock);
im.line(11,5,13,9,C.ink);im.line(13,9,10,13,C.ink);im.line(13,9,16,10,C.lockHi);
im.line(31,31,28,28,C.ink);im.line(28,28,30,24,C.ink);
im.box(16,14,8,10,C.muted,2);im.box(18,16,4,7,C.lock,1);
im.box(14,21,12,10,C.ink,1);im.box(15,21,10,9,C.lockHi,1);im.rect(16,21,8,1,C.muted);
im.rect(19,24,2,3,C.deep);im.rect(19,27,2,1,C.deep);add('stage_node_lock',im);
im=new Raster(56,56);
im.circle(27.5,30,24.5,C.ink);im.circle(27.5,30,23.5,C.gold);im.circle(27.5,30,21.5,'#5a1a16');im.circle(27.5,29,18.5,C.red);
// Compact horn silhouette, mirrored deliberately; central boss illustration area stays clear.
const horn=[[9,2],[13,5],[15,11],[20,14],[18,20],[12,17],[9,11]];
const inner=[[10,4],[12,6],[13,12],[17,15],[16,17],[12,14],[10,10]];
for(const pts of [horn,horn.map(([x,y])=>[55-x,y])])im.polygon(pts,C.ink);
for(const pts of [inner,inner.map(([x,y])=>[55-x,y])])im.polygon(pts,C.gold);
im.line(10,5,11,10,C.brass);im.line(44,5,43,10,C.brass);
im.line(10,26,11,22,C.redHi);im.line(43,38,41,42,C.redLo);add('stage_node_boss',im);
im=new Raster(48,48);im.circle(23.5,23.5,23.5,C.ink);im.circle(23.5,23.5,22.5,C.white);
im.circle(23.5,23.5,20.5,C.ink);im.circle(23.5,23.5,19.5,null);add('stage_node_ring',im);

// Minimal RGBA PNG encoder, standard zlib + CRC32; no packages or external renderers.
const crcTable=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n>>>0;});
function crc32(b){let c=0xffffffff;for(const v of b)c=crcTable[(c^v)&255]^(c>>>8);return(c^0xffffffff)>>>0;}
function chunk(type,data){const t=Buffer.from(type),n=Buffer.alloc(4),c=Buffer.alloc(4);n.writeUInt32BE(data.length);c.writeUInt32BE(crc32(Buffer.concat([t,data])));return Buffer.concat([n,t,data,c]);}
function png(im){
  const head=Buffer.alloc(13);head.writeUInt32BE(im.w);head.writeUInt32BE(im.h,4);head[8]=8;head[9]=6;
  const raw=Buffer.alloc((im.w*4+1)*im.h);
  for(let y=0;y<im.h;y++)im.data.copy(raw,y*(im.w*4+1)+1,y*im.w*4,(y+1)*im.w*4);
  return Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',head),chunk('IDAT',zlib.deflateSync(raw,{level:9})),chunk('IEND',Buffer.alloc(0))]);
}
function slice(src,w,h,m){
  assert(w>=m*2&&h>=m*2);
  const dst=new Raster(w,h);
  const coord=(v,size,source)=>v<m?v:v>=size-m?source-(size-v):m+Math.floor((v-m)*(source-2*m)/(size-2*m));
  for(let y=0;y<h;y++)for(let x=0;x<w;x++)dst.pixel(x,y,src.get(coord(x,w,src.w),coord(y,h,src.h)));
  return dst;
}
// Human-readable contact-sheet lettering is also hard-edged pixel art.
const glyph={
 A:['01110','10001','10001','11111','10001','10001','10001'],B:['11110','10001','10001','11110','10001','10001','11110'],C:['01111','10000','10000','10000','10000','10000','01111'],
 D:['11110','10001','10001','10001','10001','10001','11110'],E:['11111','10000','10000','11110','10000','10000','11111'],F:['11111','10000','10000','11110','10000','10000','10000'],
 G:['01111','10000','10000','10111','10001','10001','01111'],H:['10001','10001','10001','11111','10001','10001','10001'],I:['111','010','010','010','010','010','111'],
 J:['00111','00010','00010','00010','10010','10010','01100'],K:['10001','10010','10100','11000','10100','10010','10001'],L:['10000','10000','10000','10000','10000','10000','11111'],
 M:['10001','11011','10101','10101','10001','10001','10001'],N:['10001','11001','10101','10011','10001','10001','10001'],O:['01110','10001','10001','10001','10001','10001','01110'],
 P:['11110','10001','10001','11110','10000','10000','10000'],Q:['01110','10001','10001','10001','10101','10010','01101'],R:['11110','10001','10001','11110','10100','10010','10001'],
 S:['01111','10000','10000','01110','00001','00001','11110'],T:['11111','00100','00100','00100','00100','00100','00100'],U:['10001','10001','10001','10001','10001','10001','01110'],
 V:['10001','10001','10001','10001','10001','01010','00100'],W:['10001','10001','10001','10101','10101','10101','01010'],X:['10001','10001','01010','00100','01010','10001','10001'],
 Y:['10001','10001','01010','00100','00100','00100','00100'],Z:['11111','00001','00010','00100','01000','10000','11111'],
 0:['01110','10001','10011','10101','11001','10001','01110'],1:['010','110','010','010','010','010','111'],2:['01110','10001','00001','00010','00100','01000','11111'],
 3:['11110','00001','00001','01110','00001','00001','11110'],4:['00010','00110','01010','10010','11111','00010','00010'],5:['11111','10000','10000','11110','00001','00001','11110'],
 6:['01110','10000','10000','11110','10001','10001','01110'],7:['11111','00001','00010','00100','01000','01000','01000'],8:['01110','10001','10001','01110','10001','10001','01110'],9:['01110','10001','10001','01111','00001','00001','01110'],
 '_':['00000','00000','00000','00000','00000','00000','11111'],'.':['0','0','0','0','0','0','1'],'/':['00001','00001','00010','00100','01000','10000','10000'],
 '-':['00000','00000','00000','11111','00000','00000','00000'],' ':['000','000','000','000','000','000','000'],
};
function text(im,s,x,y,color=C.paper,scale=2){for(const ch of s.toUpperCase()){const g=glyph[ch];assert(g,`Missing glyph ${ch}`);g.forEach((row,j)=>[...row].forEach((v,i)=>{if(v==='1')im.rect(x+i*scale,y+j*scale,scale,scale,color);}));x+=(g[0].length+1)*scale;}}

assert.equal(sprites.length,20);
const sheet=new Raster(1920,2548);sheet.rect(0,0,sheet.w,sheet.h,'#0d0a10');
text(sheet,'KILNBORN / LACQUER - GOLD - PAPER - CELADON',24,18,C.gold,3);
text(sheet,'UI V2 / ALL SPRITES 4X / LOWER EXAMPLES 9-SLICE 104PX WIDE / M IS SLICE MARGIN',24,54,C.paper,2);
const report=[];
for(let n=0;n<sprites.length;n++){
  const {name,im,m}=sprites[n];const colors=new Set();const alphas=new Set();
  for(let p=0;p<im.data.length;p+=4){alphas.add(im.data[p+3]);if(im.data[p+3])colors.add(im.data.subarray(p,p+3).toString('hex'));}
  assert([...alphas].every(a=>a===0||a===255),`${name}: partial alpha`);assert(colors.size<=24,`${name}: palette overflow`);
  if(m){
    // A stretched edge must not smear decoration or introduce a seam.
    for(let y=0;y<im.h;y++)for(let x=m+1;x<im.w-m;x++)assert.deepEqual(im.get(x,y),im.get(m,y),`${name}: horizontal stretch seam`);
    for(let x=0;x<im.w;x++)for(let y=m+1;y<im.h-m;y++)assert.deepEqual(im.get(x,y),im.get(x,m),`${name}: vertical stretch seam`);
  }
  const x=(n%4)*480,y=88+Math.floor(n/4)*490;
  sheet.rect(x+16,y,448,1,C.woodHi);
  text(sheet,name+'.png',x+24,y+12,C.paper,2);
  text(sheet,`${im.w}X${im.h}${m?' / M '+m:''} / ${colors.size} COLORS`,x+24,y+35,C.muted,2);
  sheet.paste(im,x+Math.floor((480-im.w*4)/2),y+62,4);
  if(m){const wide=slice(im,104,im.h,m);text(sheet,'9-SLICE / 4X',x+32,y+262,C.brass,2);sheet.paste(wide,x+32,y+284,4);}
  report.push(`${name}.png ${im.w}x${im.h} m=${m} colors=${colors.size} alpha=${[...alphas].sort().join('/')} ${m?'stretch seams OK':''}`);
}
// Finish validation before writing any outputs. Explicit allowlist above determines all writes.
fs.mkdirSync(out,{recursive:true});
for(const {name,im} of sprites)fs.writeFileSync(path.join(out,name+'.png'),png(im));
fs.writeFileSync(sheetPath,png(sheet));
console.log(report.join('\n'));
console.log('Wrote 20 sprites and contact sheet. Technical checks passed; art approval belongs to the user.');
