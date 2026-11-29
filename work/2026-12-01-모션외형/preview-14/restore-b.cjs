// Exact B GIF -> RGBA PNG restoration. No external packages or Python.
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const crypto = require('node:crypto');
const root = path.resolve(__dirname, '../../..');
const task = path.dirname(__dirname);
const roles = ['healer','cannon','twin','general','sniper'];
const keys = new Set(['4a0f42','8a1a7a','c62aa8','f27ae0']);
const assert = (ok, message) => { if (!ok) throw new Error(message); };
const hash = b => crypto.createHash('sha256').update(b).digest('hex');

function decodeGif(b) {
  assert(['GIF87a','GIF89a'].includes(b.toString('ascii',0,6)), 'GIF signature');
  let p=6;
  const u16=()=>{let n=b.readUInt16LE(p);p+=2;return n;};
  const w=u16(),h=u16(),packed=b[p++],background=b[p++]; p++;
  const palette=n=>{let a=b.subarray(p,p+n*3);p+=n*3;return a;};
  const global=(packed&128)?palette(1<<((packed&7)+1)):null;
  const blocks=()=>{let parts=[];while(true){let n=b[p++];if(!n)break;parts.push(b.subarray(p,p+n));p+=n;}return Buffer.concat(parts);};
  let gce=null,frames=[];
  while(p<b.length) {
    let tag=b[p++];
    if(tag===0x3b) break;
    if(tag===0x21) {
      const type=b[p++];
      if(type===0xf9){assert(b[p++]===4,'GCE size');let flags=b[p++],delay=u16(),transparent=b[p++];assert(b[p++]===0,'GCE end');gce={disposal:(flags>>2)&7,transparent:(flags&1)?transparent:null,delay};}
      else blocks();
      continue;
    }
    assert(tag===0x2c,'GIF image tag');
    const x=u16(),y=u16(),fw=u16(),fh=u16(),flags=b[p++];
    const pal=(flags&128)?palette(1<<((flags&7)+1)):global;
    assert(w===256&&h===256&&x===0&&y===0&&fw===w&&fh===h,'Expected full 256x256 GIF frames');
    assert(gce&&gce.transparent!==null&&gce.disposal===2,'Expected explicit transparent full frames with disposal 2');
    const min=b[p++],data=blocks(),clear=1<<min,end=clear+1;
    let bit=0,size=min+1,next=end+1,dict=[],prev=null,out=[];
    const reset=()=>{dict=Array.from({length:clear},(_,i)=>[i]);size=min+1;next=end+1;prev=null;};
    reset(); let ended=false;
    while(bit+size<=data.length*8){
      let code=0;for(let k=0;k<size;k++)code|=((data[(bit+k)>>3]>>((bit+k)&7))&1)<<k;bit+=size;
      if(code===clear){reset();continue;} if(code===end){ended=true;break;}
      let entry=dict[code];if(!entry&&code===next&&prev)entry=prev.concat(prev[0]);
      assert(entry,'Invalid LZW code');for(const v of entry)out.push(v);
      if(prev&&next<4096){dict[next++]=prev.concat(entry[0]);if(next===(1<<size)&&size<12)size++;}prev=entry;
    }
    assert(ended&&out.length===w*h,'LZW output length');
    if(flags&64){let deinterlaced=new Array(out.length),src=0;for(const [start,step] of [[0,8],[4,8],[2,4],[1,2]])for(let yy=start;yy<h;yy+=step)for(let xx=0;xx<w;xx++)deinterlaced[yy*w+xx]=out[src++];out=deinterlaced;}
    let rgba=Buffer.alloc(w*h*4),transparentPixels=0;
    out.forEach((index,i)=>{if(index===gce.transparent){transparentPixels++;return;}assert(index*3+2<pal.length,'Palette index');pal.copy(rgba,i*4,index*3,index*3+3);rgba[i*4+3]=255;});
    frames.push({rgba,transparentPixels,...gce});gce=null;
  }
  assert(frames.length===12,'Expected 12 GIF frames');
  return {w,h,background,frames};
}

let crcTable=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=(n&1)?0xedb88320^(n>>>1):n>>>1;return n>>>0;});
function crc(b){let c=0xffffffff;for(const v of b)c=crcTable[(c^v)&255]^(c>>>8);return(c^0xffffffff)>>>0;}
function chunk(type,data){let t=Buffer.from(type),out=Buffer.alloc(data.length+12);out.writeUInt32BE(data.length);t.copy(out,4);data.copy(out,8);out.writeUInt32BE(crc(Buffer.concat([t,data])),out.length-4);return out;}
function encodePng(w,h,rgba){let hdr=Buffer.alloc(13);hdr.writeUInt32BE(w);hdr.writeUInt32BE(h,4);hdr[8]=8;hdr[9]=6;let scan=Buffer.alloc((w*4+1)*h);for(let y=0;y<h;y++)rgba.copy(scan,y*(w*4+1)+1,y*w*4,(y+1)*w*4);return Buffer.concat([Buffer.from('89504e470d0a1a0a','hex'),chunk('IHDR',hdr),chunk('IDAT',zlib.deflateSync(scan)),chunk('IEND',Buffer.alloc(0))]);}
function decodePng(b){
  assert(b.subarray(0,8).toString('hex')==='89504e470d0a1a0a','PNG signature');let p=8,hdr,idat=[];
  while(p<b.length){let n=b.readUInt32BE(p),type=b.toString('ascii',p+4,p+8),d=b.subarray(p+8,p+8+n);assert(crc(b.subarray(p+4,p+8+n))===b.readUInt32BE(p+8+n),'PNG CRC');if(type==='IHDR')hdr=d;if(type==='IDAT')idat.push(d);p+=n+12;}
  const w=hdr.readUInt32BE(0),h=hdr.readUInt32BE(4);assert(hdr[8]===8&&hdr[9]===6&&hdr[12]===0,'PNG RGBA8 noninterlaced');
  let raw=zlib.inflateSync(Buffer.concat(idat)),rgba=Buffer.alloc(w*h*4),stride=w*4;assert(raw.length===(stride+1)*h,'PNG length');
  for(let y=0;y<h;y++){let f=raw[y*(stride+1)];assert(f<=4,'PNG filter');for(let x=0;x<stride;x++){let a=x>=4?rgba[y*stride+x-4]:0,b=y?rgba[(y-1)*stride+x]:0,c=y&&x>=4?rgba[(y-1)*stride+x-4]:0,q=a+b-c,pa=Math.abs(q-a),pb=Math.abs(q-b),pc=Math.abs(q-c),predict=f===0?0:f===1?a:f===2?b:f===3?Math.floor((a+b)/2):pa<=pb&&pa<=pc?a:pb<=pc?b:c;rgba[y*stride+x]=(raw[y*(stride+1)+1+x]+predict)&255;}}
  return {w,h,rgba};
}
function hsv(r,g,b){r/=255;g/=255;b/=255;let max=Math.max(r,g,b),min=Math.min(r,g,b),d=max-min,h=0;if(d){h=max===r?(g-b)/d+(g<b?6:0):max===g?(b-r)/d+2:(r-g)/d+4;h/=6;}return[h,max?d/max:0,max];}
function classify(r,g,b){let[h,s,v]=hsv(r,g,b),glaze=s>=0.35&&h>=0.76&&h<=0.96;return{glaze,gold:!glaze&&h>=0.08&&h<=0.17&&s>0.4&&v>0.55};}
function reduce(gif){let sheet=Buffer.alloc(768*64*4),unequal=0;for(let f=0;f<12;f++)for(let y=0;y<64;y++)for(let x=0;x<64;x++){let src=(y*4*256+x*4)*4,dst=(y*768+f*64+x)*4;gif.frames[f].rgba.copy(sheet,dst,src,src+4);for(let dy=0;dy<4;dy++)for(let dx=0;dx<4;dx++){let at=((y*4+dy)*256+x*4+dx)*4;for(let c=0;c<4;c++)if(gif.frames[f].rgba[at+c]!==sheet[dst+c])unequal++;}}assert(unequal===0,'Nonuniform 4x4 block');return sheet;}
function inspect(name,png,gif){
  assert(png.w===768&&png.h===64,'PNG dimensions');let colors=new Set(),usedKeys=new Set(),invalidKeys=new Set(),semi=0,empty=0,diff=0,alphaMismatch=0,transparent=0,borderOpaque=0,frames=[],idle={opaque:0,glaze:0,gold:0};
  for(let f=0;f<12;f++){let count=0,minX=64,minY=64,maxX=-1,maxY=-1,bodyMaxY=-1;
    for(let y=0;y<64;y++)for(let x=0;x<64;x++){let at=(y*768+f*64+x)*4,[r,g,b,a]=png.rgba.subarray(at,at+4);if(a!==0&&a!==255)semi++;
      if(a){if(!name.startsWith('cannon_')||x<29)bodyMaxY=Math.max(bodyMaxY,y);count++;minX=Math.min(minX,x);minY=Math.min(minY,y);maxX=Math.max(maxX,x);maxY=Math.max(maxY,y);let hex=png.rgba.subarray(at,at+3).toString('hex');if(keys.has(hex))usedKeys.add(hex);else colors.add(hex);let c=classify(r,g,b);if(c.glaze&&!keys.has(hex))invalidKeys.add(hex);if(f===0){idle.opaque++;idle.glaze+=+c.glaze;idle.gold+=+c.gold;}if(x===0||x===63||y===0||y===63)borderOpaque++;}else transparent++;
      for(let dy=0;dy<4;dy++)for(let dx=0;dx<4;dx++){let src=((y*4+dy)*256+x*4+dx)*4,source=gif.frames[f].rgba;if(source[src+3]===0&&a!==0)alphaMismatch++;let same=true;for(let c=0;c<4;c++)if(source[src+c]!==png.rgba[at+c])same=false;if(!same)diff++;}
    }if(!count)empty++;frames.push({frame:f,opaque:count,minX,minY,maxX,maxY,bottomPadding:63-maxY,bodyMaxY,bodyBottomPadding:63-bodyMaxY,gifTransparent:gif.frames[f].transparentPixels});
  }
  let result={name,width:png.w,height:png.h,frameCount:12,emptyFrames:empty,semiTransparent:semi,transparentPixels:transparent,borderOpaquePixels:borderOpaque,nonKeyColors:colors.size,keyColors:[...usedKeys],invalidKeyColors:[...invalidKeys],upscaledPixelDifferences:diff,transparentToOpaque:alphaMismatch,frames,idle:{...idle,glazePct:idle.glaze/idle.opaque*100,goldPct:idle.gold/idle.opaque*100}};
  result.conversionPass=empty===0&&semi===0&&colors.size<=32&&invalidKeys.size===0&&diff===0&&alphaMismatch===0&&borderOpaque===0&&frames.every(f=>f.bottomPadding===4);
  result.footAlignmentPass=frames.every(f=>f.bodyBottomPadding===4);
  result.pass=result.conversionPass&&result.footAlignmentPass;
  return result;
}
function main(){
  const write=process.argv.includes('--write'),entries=[];
  for(const role of roles)for(let star=1;star<=5;star++){let name=role+'_s'+star,source=fs.readFileSync(path.join(__dirname,'candidate-'+name+'.gif')),gif=decodeGif(source),rgba=reduce(gif),png=encodePng(768,64,rgba),check=inspect(name,decodePng(png),gif);assert(check.conversionPass,JSON.stringify(check));entries.push({name,source,gif,png,check});}
  console.log('Foot alignment is separate from exact conversion; cannon body uses x=0..28.');
  console.log('Preflight: 25 GIFs, 300 frames, 1,228,800 uniform 4x4 blocks; exact conversion checks passed.');
  if(!write){console.log(JSON.stringify(entries.map(e=>e.check),null,2));return;}
  let sheet=Buffer.alloc(1280*1280*4),results=[];
  for(let n=0;n<entries.length;n++){
    let e=entries[n],file=path.join(root,'assets/sprites/unit',e.name+'.png'),old=fs.readFileSync(file);fs.writeFileSync(file,e.png);
    let saved=fs.readFileSync(file),png=decodePng(saved),source=fs.readFileSync(path.join(__dirname,'candidate-'+e.name+'.gif')),gif=decodeGif(source),check=inspect(e.name,png,gif);assert(hash(source)===hash(e.source),'GIF changed');assert(check.conversionPass,'Saved PNG verification failed');
    check.sourceSha256=hash(source);check.previousPngSha256=hash(old);check.pngSha256=hash(saved);check.changed=hash(old)!==hash(saved);results.push(check);
    let row=Math.floor(n/5),col=n%5;for(let y=0;y<256;y++)for(let x=0;x<256;x++){let src=(Math.floor(y/4)*768+Math.floor(x/4))*4,dst=((row*256+y)*1280+col*256+x)*4;png.rgba.copy(sheet,dst,src,src+4);}
  }
  fs.writeFileSync(path.join(task,'sheet-14.png'),encodePng(1280,1280,sheet));
  let reread=decodePng(fs.readFileSync(path.join(task,'sheet-14.png')));assert(reread.rgba.equals(sheet),'Comparison sheet readback');
  for(const bg of [0,255]){let review=Buffer.from(sheet);for(let p=0;p<review.length;p+=4){if(!review[p+3])review.fill(bg,p,p+3);review[p+3]=255;}fs.writeFileSync(path.join(__dirname,bg?'B-on-white.png':'B-on-black.png'),encodePng(1280,1280,review));}
  fs.writeFileSync(path.join(__dirname,'B-verification.json'),JSON.stringify({source:'B candidates (Recommended)',method:'Explicit GIF transparency index; LZW; exact 4x4 inverse; RGBA PNG readback; full 4x upsample comparison',frames:300,uniformBlocks:1228800,comparedUpscaledPixels:19660800,results},null,2)+'\n');
  console.log(JSON.stringify(results.map(({name,nonKeyColors,idle,pass,changed})=>({name,nonKeyColors,idle,pass,changed})),null,2));
}
module.exports={decodeGif,decodePng,inspect,hash};
if(require.main===module)main();
