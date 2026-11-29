using System;
using System.IO;
using System.Linq;
using System.Drawing;
using System.Drawing.Imaging;
using System.Collections.Generic;
public static class Verify16 {
 public static string Run(string assetDir,string previewDir){
  var names=new List<string>();
  foreach(string id in new[]{"tide","blaze","quake","march","fortress","rite","volley","guardians"}){names.Add("combo_"+id);names.Add("cutin_"+id);}
  foreach(string id in new[]{"blade","arrow","blunt","fire","water","earth"})names.Add("hit_"+id);
  foreach(int i in new[]{3,4,5})names.Add("star_aura_"+i);
  var lines=new List<string>();bool all=true;
  using(var montage=new Bitmap(1584,17*170+30))using(var graphics=Graphics.FromImage(montage))using(var font=new Font("Arial",11)){
   graphics.Clear(Color.FromArgb(24,28,35));int row=0;
   foreach(string name in names){
    bool cut=name.StartsWith("cutin"),hit=name.StartsWith("hit"),aura=name.StartsWith("star");int size=cut?220:hit?64:aura?96:128,n=cut?1:hit?6:aura?8:12,w=cut?560:n*size;
    bool pass=true;var faults=new List<string>();int colorsCount=0,partial=0,minMargin=10000,mismatch=0,gifN=0;var counts=new List<int>();
    using(var png=new Bitmap(Path.Combine(assetDir,name+".png"))){
     if(png.Width!=w||png.Height!=size){pass=false;faults.Add("dimensions");}
     var colors=new HashSet<int>();
     for(int f=0;f<n;f++){int pixels=0;for(int y=0;y<size;y++)for(int x=0;x<(cut?w:size);x++){
      var c=png.GetPixel(cut?x:f*size+x,y);colors.Add(c.ToArgb());
      if(c.A!=0&&c.A!=255)partial++;
      if(c.A>0){pixels++;if(!cut)minMargin=Math.Min(minMargin,Math.Min(Math.Min(x,size-1-x),Math.Min(y,size-1-y)));}
      else if(c.R!=0||c.G!=0||c.B!=0){pass=false;faults.Add("hiddenRGB");}
     }counts.Add(pixels);}
     colorsCount=colors.Count;
     if(colorsCount>(cut?64:24)){pass=false;faults.Add("palette");}
     if(partial!=0){pass=false;faults.Add("partial-alpha");}
     if(!cut&&minMargin<3){pass=false;faults.Add("cell-edge");}
     if(!cut&&!aura&&counts[n-1]!=0){pass=false;faults.Add("end-not-clear");}
     if(counts.Take(aura?n:n-1).Any(c=>c==0)){pass=false;faults.Add("empty-action-frame");}
     int peak=counts.IndexOf(counts.Max());
     if(hit&&peak>1){pass=false;faults.Add("hit-peak-late");}
     if(name.StartsWith("combo")&&(peak<3||peak>7)){pass=false;faults.Add("combo-peak-outside-4-to-8");}
     if(aura&&(name.EndsWith("3")||name.EndsWith("4"))&&colors.Any(v=>{Color c=Color.FromArgb(v);return c.A>0&&c.R>c.B+25&&c.G>c.B+12;})){pass=false;faults.Add("warm-gold-low-rank");}
     if(!cut){
      graphics.DrawString(name+" / decoded GIF frames",font,Brushes.White,12,row*170+4);
      using(var gif=Image.FromFile(Path.Combine(previewDir,name+".gif"))){
       gifN=gif.GetFrameCount(FrameDimension.Time);if(gifN!=n){pass=false;faults.Add("gif-frame-count");}
       for(int f=0;f<gifN;f++){
        gif.SelectActiveFrame(FrameDimension.Time,f);using(var decoded=new Bitmap(gif)){
         int zoom=decoded.Width/size;
         for(int y=0;y<size;y++)for(int x=0;x<size;x++){
          Color expected=png.GetPixel(f*size+x,y);if(expected.A==0)expected=Color.FromArgb(24,28,35);
          if(decoded.GetPixel(x*zoom+zoom/2,y*zoom+zoom/2).ToArgb()!=expected.ToArgb())mismatch++;
         }
         graphics.InterpolationMode=System.Drawing.Drawing2D.InterpolationMode.NearestNeighbor;graphics.PixelOffsetMode=System.Drawing.Drawing2D.PixelOffsetMode.Half;
         graphics.DrawImage(decoded,new Rectangle(12+f*130,row*170+28,128,128),new Rectangle(0,0,decoded.Width,decoded.Height),GraphicsUnit.Pixel);
        }
       }
      }
      if(mismatch>0){pass=false;faults.Add("gif-content-mismatch");}row++;
     }
    }
    all&=pass;
    lines.Add("{\"name\":\""+name+"\",\"pass\":"+pass.ToString().ToLower()+",\"size\":["+w+","+size+"],\"frames\":"+n+",\"colors\":"+colorsCount+",\"partialAlpha\":"+partial+",\"minMargin\":"+(cut?-1:minMargin)+",\"gifFrames\":"+gifN+",\"gifPixelMismatches\":"+mismatch+",\"opaquePixelCounts\":["+String.Join(",",counts)+"],\"faults\":[\""+String.Join("\",\"",faults)+"\"]}");
   }
   montage.Save(Path.Combine(previewDir,"decoded-gif-frames.png"),ImageFormat.Png);
  }
  return "{\"pass\":"+all.ToString().ToLower()+",\"assets\":["+String.Join(",",lines)+"]}";
 }
}
