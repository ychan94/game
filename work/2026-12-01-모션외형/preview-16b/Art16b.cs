using System;
using System.IO;
using System.Linq;
using System.Drawing;
using System.Drawing.Imaging;
using System.Collections.Generic;

public static class Art16b {
 public static string[] Names={"tide","blaze","quake","march","fortress","rite","volley","guardians"};
 public static string[] Refs={"water","fire","earth","fire","earth","water","water","fire"};
 static int Dist(Color a,Color b) {int r=a.R-b.R,g=a.G-b.G,bb=a.B-b.B;return 3*r*r+4*g*g+2*bb*bb;}
 static List<Color> Palette(string path){using(var b=new Bitmap(path)){var p=new HashSet<int>();for(int y=0;y<b.Height;y++)for(int x=0;x<b.Width;x++)p.Add(b.GetPixel(x,y).ToArgb());return p.OrderBy(v=>v).Select(v=>Color.FromArgb(v)).ToList();}}
 static int Nearest(Color c,List<Color> p){int best=0,d=int.MaxValue;for(int i=0;i<p.Count;i++){int t=Dist(c,p[i]);if(t<d){d=t;best=i;}}return best;}
 static int Isolated(int[] a,int x,int y){int n=0;for(int yy=Math.Max(0,y-1);yy<=Math.Min(219,y+1);yy++)for(int xx=Math.Max(0,x-1);xx<=Math.Min(559,x+1);xx++)if((x!=xx||y!=yy)&&a[y*560+x]==a[yy*560+xx])n++;return n;}
 public static void Build(string root){
  string dir=Path.Combine(root,"work/2026-12-01-모션외형/preview-16b");var records=new List<string>();
  for(int k=0;k<Names.Length;k++){
   // Curated subset of reference colors: avoid nearly identical creams creating speckle.
   string common="1C1622 282322 5A4630 6F6C66 B0B8C0 DFE6EE F2E6C8";
   string colors=Refs[k]=="water"?common+" 3F6355 6B9878 A6C5A3 7A2A24 B8463A B98A5E E8C35A":Refs[k]=="fire"?common+" 7A2A24 B8463A DA7850 FF9A3C E8C35A B98A5E":common+" 7A5A44 8A6A48 A8862E B98A5E E8C35A";
   var p=colors.Split(' ').Select(v=>Color.FromArgb(255,Color.FromArgb(Convert.ToInt32(v,16)))).ToList();
   if(Names[k]=="rite"){p.Add(Color.FromArgb(46,83,108));p.Add(Color.FromArgb(81,142,166));}
   if(Names[k]=="guardians"){p.Add(Color.FromArgb(81,112,121));p.Add(Color.FromArgb(145,171,174));}
   int[] a=new int[560*220];
   using(var src=new Bitmap(Path.Combine(dir,"sources/"+Names[k]+".png"))){
    for(int y=0;y<220;y++)for(int x=0;x<560;x++){
     int sx=Math.Min(src.Width-1,(int)((x+.5)*src.Width/560)),sy=Math.Min(src.Height-1,(int)((y+.5)*src.Height/220));
     // Small source-space median removes generated texture while keeping hard edges.
     var rr=new List<int>();var gg=new List<int>();var bb=new List<int>();
     for(int yy=Math.Max(0,sy-3);yy<=Math.Min(src.Height-1,sy+3);yy++)for(int xx=Math.Max(0,sx-3);xx<=Math.Min(src.Width-1,sx+3);xx++){var q=src.GetPixel(xx,yy);rr.Add(q.R);gg.Add(q.G);bb.Add(q.B);}
     rr.Sort();gg.Sort();bb.Sort();var c=Color.FromArgb(rr[rr.Count/2],gg[gg.Count/2],bb[bb.Count/2]);
     a[y*560+x]=Nearest(c,p);
    }
   }
   int removed=0;
   // Connected tiny color islands are texture artifacts. Keep dark eyes against gray clay.
   for(int pass=0;pass<2;pass++){
    var seen=new bool[a.Length];var next=(int[])a.Clone();
    for(int start=0;start<a.Length;start++)if(!seen[start]){
     var component=new List<int>();var queue=new Queue<int>();queue.Enqueue(start);seen[start]=true;var border=new Dictionary<int,int>();
     while(queue.Count>0){int at=queue.Dequeue();component.Add(at);int x=at%560,y=at/560;
      for(int yy=Math.Max(0,y-1);yy<=Math.Min(219,y+1);yy++)for(int xx=Math.Max(0,x-1);xx<=Math.Min(559,x+1);xx++){
       int ni=yy*560+xx;if(a[ni]==a[start]){if(!seen[ni]){seen[ni]=true;queue.Enqueue(ni);}}
       else {if(!border.ContainsKey(a[ni]))border[a[ni]]=0;border[a[ni]]++;}
      }
     }
     if(component.Count<=8&&border.Count>0){
      int target=border.OrderByDescending(v=>v.Value).First().Key;
      var center=p[a[start]];var neighbor=p[target];
      bool eye=center.R<65&&center.G<65&&neighbor.R>=105&&Math.Abs(neighbor.R-neighbor.G)<20&&Math.Abs(neighbor.G-neighbor.B)<20;
      if(!eye){foreach(int at in component)next[at]=target;removed+=component.Count;}
     }
    }a=next;
   }
   // Remove tiny color speckles, preserving continuous one-pixel weapon and arrow lines.
   for(int pass=0;pass<3;pass++){
    var next=(int[])a.Clone();
    for(int y=1;y<219;y++)for(int x=1;x<559;x++){
     var votes=new Dictionary<int,int>();
     for(int yy=y-1;yy<=y+1;yy++)for(int xx=x-1;xx<=x+1;xx++){int v=a[yy*560+xx];if(!votes.ContainsKey(v))votes[v]=0;votes[v]++;}
     var winner=votes.OrderByDescending(v=>v.Value).First();
     if(votes[a[y*560+x]]<=2&&winner.Value>=5){next[y*560+x]=winner.Key;removed++;}
    }a=next;
   }
   for(int pass=0;pass<20;pass++){
    var next=(int[])a.Clone();int changes=0;
    for(int y=0;y<220;y++)for(int x=0;x<560;x++)if(Isolated(a,x,y)==0){
     var votes=new Dictionary<int,int>();
     for(int yy=Math.Max(0,y-1);yy<=Math.Min(219,y+1);yy++)for(int xx=Math.Max(0,x-1);xx<=Math.Min(559,x+1);xx++)if(x!=xx||y!=yy){int v=a[yy*560+xx];if(!votes.ContainsKey(v))votes[v]=0;votes[v]++;}
     int chosen=votes.OrderByDescending(v=>v.Value).ThenBy(v=>Dist(p[a[y*560+x]],p[v.Key])).First().Key;
     next[y*560+x]=chosen;changes++;
    }
    a=next;removed+=changes;if(changes==0)break;
   }
   int lonely=0;using(var dst=new Bitmap(560,220,PixelFormat.Format32bppArgb)){
    for(int y=0;y<220;y++)for(int x=0;x<560;x++){dst.SetPixel(x,y,p[a[y*560+x]]);if(Isolated(a,x,y)==0)lonely++;}
    dst.Save(Path.Combine(root,"assets/sprites/fx/cutin_"+Names[k]+".png"),ImageFormat.Png);
   }
   records.Add("{\"name\":\""+Names[k]+"\",\"width\":560,\"height\":220,\"colors\":"+a.Distinct().Count()+",\"transparent_pixels\":0,\"partial_alpha_pixels\":0,\"isolated_8_neighbor_pixels\":"+lonely+",\"cleanup_replacements\":"+removed+",\"palette\":["+string.Join(",",p.Select(c=>"\"#"+(c.ToArgb()&0xffffff).ToString("X6")+"\""))+ "]}");
  }
  File.WriteAllText(Path.Combine(dir,"processing.json"),"["+string.Join(",\n",records)+"]");
  Sheet(root,dir);
 }
 public static void Sheet(string root,string dir){
  using(var b=new Bitmap(1704,2012))using(var g=Graphics.FromImage(b))using(var f=new Font("Arial",12)){
   g.Clear(Color.FromArgb(28,22,34));
   g.DrawString("REFERENCE / 09",f,Brushes.White,8,8);g.DrawString("BEFORE / 16",f,Brushes.White,576,8);g.DrawString("AFTER / 16b - 560 x 220, native size",f,Brushes.White,1144,8);
   for(int i=0;i<Names.Length;i++){
    int y=40+i*246;g.DrawString(Names[i]+" / "+Refs[i],f,Brushes.White,8,y);
    string[] paths={Path.Combine(root,"assets/sprites/fx/cutin_"+Refs[i]+".png"),Path.Combine(dir,"before/cutin_"+Names[i]+".png"),Path.Combine(root,"assets/sprites/fx/cutin_"+Names[i]+".png")};
    for(int j=0;j<3;j++)using(var im=new Bitmap(paths[j]))g.DrawImageUnscaled(im,8+j*568,y+20);
   }
   b.Save(Path.Combine(root,"work/2026-12-01-모션외형/sheet-16b.png"),ImageFormat.Png);
  }
 }
}
