using System;
using System.IO;
using System.Linq;
using System.Text;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
public static class Art16 {
 public static int AlphaThreshold = 228;
 static Color[] P(string s){return s.Split(' ').Select(h=>Color.FromArgb(255,Convert.ToInt32(h.Substring(0,2),16),Convert.ToInt32(h.Substring(2,2),16),Convert.ToInt32(h.Substring(4,2),16))).ToArray();}
 static Color[] Palette(string n) {
  if(n=="star_aura_3")return P("6b8d84 88afa3 a6c5bd c6e2d9 e5f5ec");
  if(n=="star_aura_4")return P("5d9489 75b6a6 95d5c5 b7eee0 cceff0 e4fcf5 f7fffc");
  if(n=="star_aura_5")return P("a8862e c99c36 e8c35a f3d783 ffe4a0 fff1c4 fff9e4");
  if(n.EndsWith("tide")||n.EndsWith("water")||n.EndsWith("volley"))return P("387d79 4a9b8c 6baf94 80c7af a6d5b3 b9ebd1 cff6e9 e5faf4 f6fffc 9db9b5 d2ded8 fff1c4");
  if(n.EndsWith("quake")||n.EndsWith("earth")||n.EndsWith("fortress"))return P("7a5a44 9e7952 b98a5e cda26e e5bb84 e8dcb8 f2e6c8 fff1d5 fffaf0 8d8e80 bbc0ac");
  if(n.EndsWith("blaze")||n.EndsWith("fire")||n.EndsWith("march")||n.EndsWith("blade"))return P("a32931 b8463a d94c38 f16d3d ff9a3c ffb34c ffd275 ffe6a5 fff1c4 fffcf0 ffffff b0b8c0 dfe6ee");
  if(n.EndsWith("arrow")||n.EndsWith("blunt"))return P("777a78 969c98 b0b8b0 d1d4c7 e8dcb8 f2e6c8 fff1c4 fffcf0 ffffff b98a5e e4ac65 ffce7b");
  return P("477d78 6b9878 8bb59c a6c5a3 c7ead1 71bec1 b2e7e5 dfe6ee fff1c4 fffff1 b8463a e46648 ff9a3c e8c35a b98a5e e8dcb8 8f80ad b8a2c8 646f72 9ea6a0 d5dbcf 3f93a5 7b9daf");
 }
 static Color Near(Color c,Color[] p){int best=0,dist=int.MaxValue;for(int i=0;i<p.Length;i++){int r=c.R-p[i].R,g=c.G-p[i].G,b=c.B-p[i].B;int d=2*r*r+3*g*g+2*b*b;if(d<dist){dist=d;best=i;}}return p[best];}
 static void Clean(Bitmap b,int max=1) {
  int w=b.Width,h=b.Height;bool[] seen=new bool[w*h];
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){
   int pos=y*w+x;if(seen[pos]||b.GetPixel(x,y).A==0)continue;
   var list=new List<int>();var q=new Queue<int>();q.Enqueue(pos);seen[pos]=true;
   while(q.Count>0){int v=q.Dequeue();list.Add(v);int xx=v%w,yy=v/w;for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++){int nx=xx+dx,ny=yy+dy;if(nx<0||ny<0||nx>=w||ny>=h)continue;int k=ny*w+nx;if(!seen[k]&&b.GetPixel(nx,ny).A>0){seen[k]=true;q.Enqueue(k);}}}
   if(list.Count<=max)foreach(int v in list)b.SetPixel(v%w,v/w,Color.FromArgb(0,0,0,0));
  }
 }
 public static void Effect(string src,string output,string name) {
  bool combo=name.StartsWith("combo"),hit=name.StartsWith("hit");
  int count=combo?12:hit?6:8,size=combo?128:hit?64:96,cols=hit?3:4,rows=count/cols;
  Color[] pal=Palette(name);
  using(var original=new Bitmap(src))using(var sheet=new Bitmap(size*count,size,PixelFormat.Format32bppArgb)){
   double sw=(double)original.Width/cols,sh=(double)original.Height/rows;
   for(int f=0;f<count;f++){
    if(!name.StartsWith("star")&&f==count-1)continue;
    int sf=f;
    if(name=="combo_quake"){int[] map={0,1,2,3,4,5,7,8,9,10,11,11};sf=map[f];}
    double scale=1;
    if(combo){double[] scales={.7,.84,.96,1,1,1,1,1,.9,.72,.48,0};scale=scales[f];}
    double pad=combo?5:hit?3:4;
    double span=(size-2*pad)*scale;
    double anchorX=size*.5,anchorY=combo?size*.82:hit?size*.5:size*.72;
    double sourceAX=.5,sourceAY=combo?.82:hit?.5:.72;
    if(name=="star_aura_5")sourceAY=.63;
    using(var frame=new Bitmap(size,size,PixelFormat.Format32bppArgb)){
     for(int y=(int)pad;y<size-pad;y++)for(int x=(int)pad;x<size-pad;x++){
      double ux=(x+.5-anchorX)/span+sourceAX,uy=(y+.5-anchorY)/span+sourceAY;
      if(ux<0||ux>=1||uy<0||uy>=1)continue;
      int sx=Math.Min(original.Width-1,(int)((sf%cols+ux)*sw)),sy=Math.Min(original.Height-1,(int)((sf/cols+uy)*sh));
      Color c=original.GetPixel(sx,sy);
      if(c.A<AlphaThreshold)continue;
      // Haze removal is alpha thresholding, never painted replacement artwork.
      frame.SetPixel(x,y,Near(c,pal));
     }
     Clean(frame,1);
     for(int y=0;y<size;y++)for(int x=0;x<size;x++)sheet.SetPixel(f*size+x,y,frame.GetPixel(x,y));
    }
   }
   sheet.Save(output,ImageFormat.Png);
  }
 }
 class Swatch {public int R,G,B,N;}
 static Color[] Median(Bitmap b,int limit){
  var hist=new Dictionary<int,Swatch>();
  for(int y=0;y<b.Height;y++)for(int x=0;x<b.Width;x++){Color c=b.GetPixel(x,y);int key=((c.R>>3)<<10)|((c.G>>3)<<5)|(c.B>>3);Swatch s;if(!hist.TryGetValue(key,out s)){s=new Swatch();hist[key]=s;}s.R+=c.R;s.G+=c.G;s.B+=c.B;s.N++;}
  foreach(var s in hist.Values){s.R/=s.N;s.G/=s.N;s.B/=s.N;}
  var boxes=new List<List<Swatch>>{hist.Values.ToList()};
  while(boxes.Count<limit){
   int index=-1;long score=-1;
   for(int i=0;i<boxes.Count;i++){var box=boxes[i];if(box.Count<2)continue;int range=Math.Max(box.Max(s=>s.R)-box.Min(s=>s.R),Math.Max(box.Max(s=>s.G)-box.Min(s=>s.G),box.Max(s=>s.B)-box.Min(s=>s.B)));long v=(long)range*box.Sum(s=>s.N);if(v>score){score=v;index=i;}}
   if(index<0)break;var chosen=boxes[index];int rr=chosen.Max(s=>s.R)-chosen.Min(s=>s.R),gg=chosen.Max(s=>s.G)-chosen.Min(s=>s.G),bb=chosen.Max(s=>s.B)-chosen.Min(s=>s.B);
   chosen=rr>=gg&&rr>=bb?chosen.OrderBy(s=>s.R).ToList():gg>=bb?chosen.OrderBy(s=>s.G).ToList():chosen.OrderBy(s=>s.B).ToList();
   int total=chosen.Sum(s=>s.N),sum=0,split=1;for(int i=0;i<chosen.Count-1;i++){sum+=chosen[i].N;split=i+1;if(sum>=total/2)break;}
   boxes[index]=chosen.Take(split).ToList();boxes.Add(chosen.Skip(split).ToList());
  }
  return boxes.Select(box=>{long n=box.Sum(s=>(long)s.N);return Color.FromArgb(255,(int)(box.Sum(s=>(long)s.R*s.N)/n),(int)(box.Sum(s=>(long)s.G*s.N)/n),(int)(box.Sum(s=>(long)s.B*s.N)/n));}).ToArray();
 }
 public static void Cutin(string src,string output){
  using(var orig=new Bitmap(src))using(var dst=new Bitmap(560,220,PixelFormat.Format32bppArgb)){
   for(int y=0;y<220;y++)for(int x=0;x<560;x++)dst.SetPixel(x,y,orig.GetPixel((int)((x+.5)*orig.Width/560),(int)((y+.5)*orig.Height/220)));
   Color[] p=Median(dst,64);var cache=new Dictionary<int,Color>();
   for(int y=0;y<220;y++)for(int x=0;x<560;x++){var c=dst.GetPixel(x,y);Color q;if(!cache.TryGetValue(c.ToArgb(),out q)){q=Near(c,p);cache[c.ToArgb()]=q;}dst.SetPixel(x,y,q);}
   // Remove one-pixel colour flecks only when four orthogonal neighbours agree.
   using(var cp=(Bitmap)dst.Clone()){for(int y=1;y<219;y++)for(int x=1;x<559;x++){int a=cp.GetPixel(x-1,y).ToArgb();if(a==cp.GetPixel(x+1,y).ToArgb()&&a==cp.GetPixel(x,y-1).ToArgb()&&a==cp.GetPixel(x,y+1).ToArgb())dst.SetPixel(x,y,Color.FromArgb(a));}}
   dst.Save(output,ImageFormat.Png);
  }
 }
 static void U16(BinaryWriter w,int v){w.Write((byte)(v&255));w.Write((byte)(v>>8));}
 static byte[] Lzw(byte[] px){
  var bytes=new List<byte>();int bits=0,acc=0;
  Action<int> emit=(code)=>{acc|=code<<bits;bits+=9;while(bits>=8){bytes.Add((byte)(acc&255));acc>>=8;bits-=8;}};
  // Clear before 9-bit dictionary could grow; valid literal LZW stream.
  for(int at=0;at<px.Length;){emit(256);int end=Math.Min(px.Length,at+200);while(at<end)emit(px[at++]);}
  emit(257);if(bits>0)bytes.Add((byte)acc);return bytes.ToArray();
 }
 public static void Gif(string png,string dest){
  using(var b=new Bitmap(png)){
   int n=b.Width/b.Height,s=b.Height,zoom=s==64?4:3,w=s*zoom;
   Color bg=Color.FromArgb(24,28,35);var pal=new List<Color>{bg};
   for(int y=0;y<s;y++)for(int x=0;x<b.Width;x++){Color c=b.GetPixel(x,y);if(c.A>0&&!pal.Any(p=>p.ToArgb()==c.ToArgb()))pal.Add(c);}
   var lookup=new Dictionary<int,byte>();for(int i=0;i<pal.Count;i++)lookup[pal[i].ToArgb()]=(byte)i;
   using(var output=File.Create(dest))using(var bw=new BinaryWriter(output)){
    bw.Write(Encoding.ASCII.GetBytes("GIF89a"));U16(bw,w);U16(bw,w);bw.Write((byte)247);bw.Write((byte)0);bw.Write((byte)0);
    for(int i=0;i<256;i++){Color c=i<pal.Count?pal[i]:bg;bw.Write(c.R);bw.Write(c.G);bw.Write(c.B);}
    bw.Write(new byte[]{33,255,11});bw.Write(Encoding.ASCII.GetBytes("NETSCAPE2.0"));bw.Write(new byte[]{3,1,0,0,0});
    for(int f=0;f<n;f++){
     int delay=n==8?14:n==6?7:9;if(f==n-1&&n!=8)delay=50;
     bw.Write(new byte[]{33,249,4,4});U16(bw,delay);bw.Write(new byte[]{0,0,44});U16(bw,0);U16(bw,0);U16(bw,w);U16(bw,w);bw.Write((byte)0);bw.Write((byte)8);
     byte[] px=new byte[w*w];for(int y=0;y<w;y++)for(int x=0;x<w;x++){Color c=b.GetPixel(f*s+x/zoom,y/zoom);px[y*w+x]=c.A>0?lookup[c.ToArgb()]:(byte)0;}
     byte[] packed=Lzw(px);for(int k=0;k<packed.Length;k+=255){int len=Math.Min(255,packed.Length-k);bw.Write((byte)len);bw.Write(packed,k,len);}bw.Write((byte)0);
    }bw.Write((byte)59);
   }
  }
 }
 public static string Inspect(string png){
  using(var b=new Bitmap(png)){
   bool cut=Path.GetFileName(png).StartsWith("cutin");int s=b.Height,n=cut?1:b.Width/s,partial=0,zero=0;var colors=new HashSet<int>();var frames=new List<string>();
   for(int f=0;f<n;f++){int count=0,minx=s,miny=s,maxx=-1,maxy=-1;int end=cut?b.Width:s;
    for(int y=0;y<s;y++)for(int x=0;x<end;x++){Color c=b.GetPixel((cut?0:f*s)+x,y);colors.Add(c.ToArgb());if(c.A==0){zero++;continue;}if(c.A!=255)partial++;count++;minx=Math.Min(minx,x);maxx=Math.Max(maxx,x);miny=Math.Min(miny,y);maxy=Math.Max(maxy,y);}
    frames.Add("{\"frame\":"+(f+1)+",\"pixels\":"+count+",\"bounds\":["+minx+","+miny+","+maxx+","+maxy+"]}");
   }
   return "{\"file\":\""+Path.GetFileName(png)+"\",\"width\":"+b.Width+",\"height\":"+b.Height+",\"frames\":"+n+",\"rgbaColors\":"+colors.Count+",\"partialAlphaPixels\":"+partial+",\"transparentPixels\":"+zero+",\"frameDetails\":["+String.Join(",",frames)+"]}";
  }
 }
 public static void CombineVolley(string arrows,string splashes,string output){
  using(var a=new Bitmap(arrows))using(var b=new Bitmap(splashes))using(var dst=new Bitmap(1536,128,PixelFormat.Format32bppArgb)){
   for(int f=0;f<11;f++){
    int dy=-12+f*2,dx=6-f;
    for(int y=5;y<123;y++)for(int x=5;x<123;x++){
     int sx=x-dx,sy=y-dy;
     if(sx>=5&&sx<123&&sy>=5&&sy<123){Color c=a.GetPixel(f*128+sx,sy);if(c.A>0)dst.SetPixel(f*128+x,y,c);}
     if(y>=88){Color c=b.GetPixel(f*128+x,y);if(c.A>0)dst.SetPixel(f*128+x,y,c);}
    }
   }
   dst.Save(output,ImageFormat.Png);
  }
 }
 public static void Contact(string dir,string dest,string detail){
  string[] ids={"tide","blaze","quake","march","fortress","rite","volley","guardians"};
  Color bg=Color.FromArgb(24,28,35);
  using(var sheet=new Bitmap(1200,1810))using(var g=Graphics.FromImage(sheet))using(var font=new Font("Arial",12))using(var title=new Font("Arial",20,FontStyle.Bold)){
   g.Clear(bg);g.InterpolationMode=InterpolationMode.NearestNeighbor;g.PixelOffsetMode=PixelOffsetMode.Half;
   g.DrawString("KILNBORN / HANDOFF 16 / 25 ASSETS",title,Brushes.White,20,16);
   for(int i=0;i<8;i++){int col=i%2,row=i/2,x=20+col*590,y=60+row*350;g.DrawString(ids[i].ToUpper()+" / CUT-IN + 12 FRAME FX",font,Brushes.LightGray,x,y);
    using(var cut=new Bitmap(Path.Combine(dir,"cutin_"+ids[i]+".png")))g.DrawImageUnscaled(cut,x,y+24);
    using(var fx=new Bitmap(Path.Combine(dir,"combo_"+ids[i]+".png"))){int[] sel={1,3,5,7,9};for(int j=0;j<5;j++){g.DrawImage(fx,new Rectangle(x+j*112,y+245,110,110),new Rectangle(sel[j]*128,0,128,128),GraphicsUnit.Pixel);}}
   }
   string[] hits={"blade","arrow","blunt","fire","water","earth"};
   for(int i=0;i<6;i++){int x=20+i*195,y=1475;g.DrawString("HIT "+hits[i].ToUpper(),font,Brushes.LightGray,x,y);using(var b=new Bitmap(Path.Combine(dir,"hit_"+hits[i]+".png")))g.DrawImage(b,new Rectangle(x,y+24,128,128),new Rectangle(0,0,64,64),GraphicsUnit.Pixel);}
   for(int i=3;i<=5;i++){int x=20+(i-3)*390,y=1645;g.DrawString("STAR "+i+" / 8 FRAME LOOP",font,Brushes.LightGray,x,y);using(var b=new Bitmap(Path.Combine(dir,"star_aura_"+i+".png")))g.DrawImage(b,new Rectangle(x+180,y-10,144,144),new Rectangle(0,0,96,96),GraphicsUnit.Pixel);}
   sheet.Save(dest,ImageFormat.Png);
  }
  using(var sheet=new Bitmap(1568,2190))using(var g=Graphics.FromImage(sheet))using(var font=new Font("Arial",12)){
   g.Clear(bg);g.InterpolationMode=InterpolationMode.NearestNeighbor;g.PixelOffsetMode=PixelOffsetMode.Half;int y=10;
   foreach(string id in ids){g.DrawString("combo_"+id+" | 1-3 charge / 4-8 burst / 9-12 decay",font,Brushes.White,16,y);using(var b=new Bitmap(Path.Combine(dir,"combo_"+id+".png")))g.DrawImageUnscaled(b,16,y+26);y+=164;}
   foreach(string id in new[]{"blade","arrow","blunt","fire","water","earth"}){g.DrawString("hit_"+id,font,Brushes.White,16,y+20);using(var b=new Bitmap(Path.Combine(dir,"hit_"+id+".png")))g.DrawImage(b,new Rectangle(200,y,768,128),new Rectangle(0,0,384,64),GraphicsUnit.Pixel);y+=130;}
   sheet.Save(detail,ImageFormat.Png);
  }
 }
}
