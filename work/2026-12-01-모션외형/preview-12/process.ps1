$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$source = @'
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Collections.Generic;
using System.Linq;
public static class SpriteBuild {
 static Bitmap Hurt(string file,int size,int targetHeight,Color[] pal){using(var raw=new Bitmap(file)){int l=raw.Width,r=0,t=raw.Height,b=0;for(int y=0;y<raw.Height;y++)for(int x=0;x<raw.Width;x++)if(raw.GetPixel(x,y).A>=230){l=Math.Min(l,x);r=Math.Max(r,x);t=Math.Min(t,y);b=Math.Max(b,y);}double scale=Math.Min((targetHeight-1.0)/(b-t),(size-9.0)/(r-l));var result=new Bitmap(size,size,PixelFormat.Format32bppArgb);for(int y=0;y<size;y++)for(int x=0;x<size;x++){int xx=(int)Math.Round((l+r)/2.0+(x-size/2.0)/scale),yy=(int)Math.Round(b+(y-(size-5))/scale);if(xx>=0&&xx<raw.Width&&yy>=0&&yy<raw.Height){var c=raw.GetPixel(xx,yy);if(c.A>=230)result.SetPixel(x,y,Near(c,pal));}}return result;}}
 static int[] dx={-1,0,1,-1,1,-1,0,1},dy={-1,-1,-1,0,0,1,1,1};
 static Color Near(Color c, Color[] p) { int best=0; double d=1e20; for(int i=0;i<p.Length;i++){double v=2*Math.Pow(c.R-p[i].R,2)+3*Math.Pow(c.G-p[i].G,2)+2*Math.Pow(c.B-p[i].B,2);if(v<d){d=v;best=i;}}return p[best]; }
 public static string Run(string src,string original,string name,int size,string folder,string dest) {
  using(var old=new Bitmap(original)) using(var raw=new Bitmap(src)) {
   var hist=new Dictionary<int,int>(); for(int y=0;y<old.Height;y++)for(int x=0;x<old.Width;x++){var c=old.GetPixel(x,y);if(c.A>200){int k=Color.FromArgb(255,c.R,c.G,c.B).ToArgb();if(!hist.ContainsKey(k))hist[k]=0;hist[k]++;}}
   Color[] pal=hist.OrderByDescending(k=>k.Value).Take(24).Select(k=>Color.FromArgb(k.Key)).ToArray();
   int w=raw.Width,h=raw.Height; var pix=new Color[w*h]; var mask=new bool[w*h];
   for(int y=0;y<h;y++)for(int x=0;x<w;x++){var c=raw.GetPixel(x,y);pix[y*w+x]=c;bool valid=c.A>=230;
    if(c.R>c.G*1.65 && c.R>c.B*1.6)valid=false;
    if(name=="king" && Math.Min(c.R,Math.Min(c.G,c.B))>155)valid=false;
    if(name=="goblin" && (x%(w/4)<3 || y%(h/3)<3))valid=false;
    mask[y*w+x]=valid;
   }
   var groups=new List<int>[12]; var visited=new bool[w*h];
   for(int q=0;q<mask.Length;q++)if(mask[q]&&!visited[q]){var cc=new List<int>();var queue=new Queue<int>();queue.Enqueue(q);visited[q]=true;long sx=0,sy=0;
    while(queue.Count>0){int v=queue.Dequeue();cc.Add(v);int x=v%w,y=v/w;sx+=x;sy+=y;for(int n=0;n<8;n++){int xx=x+dx[n],yy=y+dy[n];if(xx<0||xx>=w||yy<0||yy>=h)continue;int j=yy*w+xx;if(mask[j]&&!visited[j]){visited[j]=true;queue.Enqueue(j);}}}
    if(cc.Count<100)continue;int col=Math.Min(3,(int)((sx/(double)cc.Count)/(w/4.0)));int row=Math.Min(2,(int)((sy/(double)cc.Count)/(h/3.0)));int f=row*4+col;if(groups[f]==null||groups[f].Count<cc.Count)groups[f]=cc;
   }
   int[] minX=new int[12],maxX=new int[12],minY=new int[12],maxY=new int[12];double left=1e9,right=-1e9;int high=0;
   for(int f=0;f<12;f++){if(groups[f]==null)throw new Exception(name+" missing frame "+f);minX[f]=groups[f].Min(v=>v%w);maxX[f]=groups[f].Max(v=>v%w);minY[f]=groups[f].Min(v=>v/w);maxY[f]=groups[f].Max(v=>v/w);double center=(f%4+.5)*w/4.0;left=Math.Min(left,minX[f]-center);right=Math.Max(right,maxX[f]-center);high=Math.Max(high,maxY[f]-minY[f]+1);}
   double scale=Math.Min((size-8)/(right-left+1),(size-10.0)/high);var frames=new Bitmap[12];
   using(var sheet=new Bitmap(size*12,size,PixelFormat.Format32bppArgb)) {
    for(int f=0;f<12;f++){var frame=new Bitmap(size,size,PixelFormat.Format32bppArgb);frames[f]=frame;var good=new HashSet<int>(groups[f]);double center=(f%4+.5)*w/4.0;
     for(int y=0;y<size;y++)for(int x=0;x<size;x++){int xx=(int)Math.Round(center+(x-size/2.0)/scale+(left+right)/2);int yy=(int)Math.Round(maxY[f]-(size-5-y)/scale);if(xx<0||xx>=w||yy<0||yy>=h||!good.Contains(yy*w+xx))continue;frame.SetPixel(x,y,Near(pix[yy*w+xx],pal));}
     string hurt=Path.Combine(folder,name+"-hurt-generated.png");if(f==11&&File.Exists(hurt)){int top=size;for(int yy=0;yy<size;yy++)for(int xx=0;xx<size;xx++)if(frames[0].GetPixel(xx,yy).A>0)top=Math.Min(top,yy);frame.Dispose();frame=Hurt(hurt,size,size-4-top,pal);frames[f]=frame;}
     // Remove isolated one- or two-pixel islands after downsampling.
     var seen=new bool[size*size];for(int a=0;a<size*size;a++)if(!seen[a]&&frame.GetPixel(a%size,a/size).A>0){var cc=new List<int>();var qu=new Queue<int>();qu.Enqueue(a);seen[a]=true;while(qu.Count>0){int v=qu.Dequeue();cc.Add(v);for(int n=0;n<8;n++){int xx=v%size+dx[n],yy=v/size+dy[n];if(xx<0||xx>=size||yy<0||yy>=size)continue;int z=yy*size+xx;if(!seen[z]&&frame.GetPixel(xx,yy).A>0){seen[z]=true;qu.Enqueue(z);}}}if(cc.Count<=2)foreach(int v in cc)frame.SetPixel(v%size,v/size,Color.Transparent);}
     int bottom=-1;for(int y=0;y<size;y++)for(int x=0;x<size;x++)if(frame.GetPixel(x,y).A>0)bottom=Math.Max(bottom,y);
     if(bottom!=size-5){int shift=size-5-bottom;var moved=new Bitmap(size,size,PixelFormat.Format32bppArgb);for(int y=0;y<size;y++)for(int x=0;x<size;x++)if(y+shift>=0&&y+shift<size)moved.SetPixel(x,y+shift,frame.GetPixel(x,y));frame.Dispose();frame=moved;frames[f]=frame;}
     for(int y=0;y<size;y++)for(int x=0;x<size;x++)sheet.SetPixel(f*size+x,y,frame.GetPixel(x,y));
     frame.Save(Path.Combine(folder,name+"-"+f.ToString("00")+".png"),ImageFormat.Png);
    }
    sheet.Save(dest,ImageFormat.Png);
    Gif(Path.Combine(folder,name+".gif"),frames,pal,Enumerable.Range(0,12).ToArray(),3);
    Gif(Path.Combine(folder,name+"-walk.gif"),frames,pal,new int[]{2,3,4,5,6,7},3);
    var used=new HashSet<int>();int semi=0;for(int y=0;y<size;y++)for(int x=0;x<size*12;x++){var c=sheet.GetPixel(x,y);if(c.A>0)used.Add(c.ToArgb());if(c.A>0&&c.A<255)semi++;}
    foreach(var frame in frames)frame.Dispose();
    return name+","+(size*12)+","+size+",12,"+used.Count+","+semi+","+(size-5)+",4";
   }
  }
 }
 static void Gif(string file,Bitmap[] frames,Color[] pal,int[] order,int zoom){using(var st=File.Create(file))using(var b=new BinaryWriter(st)){
  int size=frames[0].Width*zoom;b.Write(System.Text.Encoding.ASCII.GetBytes("GIF89a"));b.Write((ushort)size);b.Write((ushort)size);b.Write((byte)247);b.Write((byte)0);b.Write((byte)0);
  for(int i=0;i<256;i++){Color c=i==0?Color.FromArgb(25,26,32):(i<=pal.Length?pal[i-1]:Color.Black);b.Write(c.R);b.Write(c.G);b.Write(c.B);}
  b.Write(new byte[]{33,255,11});b.Write(System.Text.Encoding.ASCII.GetBytes("NETSCAPE2.0"));b.Write(new byte[]{3,1,0,0,0});
  foreach(int f in order){b.Write(new byte[]{33,249,4,4});b.Write((ushort)(f==9?14:f==11?24:f<2?30:12));b.Write(new byte[]{0,0,44});b.Write((ushort)0);b.Write((ushort)0);b.Write((ushort)size);b.Write((ushort)size);b.Write((byte)0);b.Write((byte)8);
   var bytes=new List<byte>();int bits=0,acc=0,count=0;Action<int> emit=code=>{acc|=code<<bits;bits+=9;while(bits>=8){bytes.Add((byte)(acc&255));acc>>=8;bits-=8;}};emit(256);
   for(int y=0;y<size;y++)for(int x=0;x<size;x++){var c=frames[f].GetPixel(x/zoom,y/zoom);int idx=0;if(c.A>0)for(int i=0;i<pal.Length;i++)if(c.ToArgb()==pal[i].ToArgb()){idx=i+1;break;}emit(idx);if(++count==200){emit(256);count=0;}}
   emit(257);if(bits>0)bytes.Add((byte)acc);for(int i=0;i<bytes.Count;i+=255){int n=Math.Min(255,bytes.Count-i);b.Write((byte)n);b.Write(bytes.GetRange(i,n).ToArray());}b.Write((byte)0);
  }b.Write((byte)59);
 }}
 public static void Contact(string root,string file,string[] names){int rowH=210;using(var bmp=new Bitmap(2440,rowH*names.Length+40))using(var g=Graphics.FromImage(bmp))using(var font=new Font("Arial",12)){
  g.Clear(Color.FromArgb(25,26,32));for(int f=0;f<12;f++)g.DrawString(f.ToString()+" "+(f<2?"IDLE":f<8?"WALK":f<11?"ATTACK":"HURT"),font,Brushes.White,130+f*192,8);
  for(int i=0;i<names.Length;i++){g.DrawString(names[i],font,Brushes.White,5,48+i*rowH);using(var s=new Bitmap(Path.Combine(root,"assets/sprites/enemy/"+names[i]+"_sheet.png"))){int size=s.Height;for(int f=0;f<12;f++){int ox=130+f*192+(192-size*2)/2,oy=40+i*rowH+192-size*2;for(int y=0;y<size;y++)for(int x=0;x<size;x++){var c=s.GetPixel(f*size+x,y);if(c.A>0)using(var br=new SolidBrush(c))g.FillRectangle(br,ox+x*2,oy+y*2,2,2);}g.DrawLine(Pens.DimGray,130+f*192,40+i*rowH+192,320+f*192,40+i*rowH+192);}}}
  bmp.Save(file,ImageFormat.Png);
 }}
}
'@
Add-Type -TypeDefinition $source -ReferencedAssemblies System.Drawing
$root = (Resolve-Path '.').Path
$folder = Join-Path $root 'work/2026-12-01-모션외형/preview-12'
$manifest = Get-Content -Raw -Encoding UTF8 (Join-Path $folder 'generation-manifest.json') | ConvertFrom-Json
$rows = @('name,width,height,frames,opaque_colors,partial_alpha,bottom_y,bottom_empty_rows')
foreach ($item in $manifest) {
 Copy-Item -LiteralPath $item.source -Destination (Join-Path $folder ($item.name+'-generated.png'))
 $rows += [SpriteBuild]::Run($item.source,(Join-Path $root ('assets/sprites/enemy/'+$item.name+'.png')),$item.name,$item.size,$folder,(Join-Path $root ('assets/sprites/enemy/'+$item.name+'_sheet.png')))
}
[SpriteBuild]::Contact($root,(Join-Path $root 'work/2026-12-01-모션외형/sheet-12.png'),[string[]]$manifest.name)
$rows | Set-Content -Encoding UTF8 (Join-Path $folder 'measurements.csv')
$rows
