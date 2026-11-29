using System;
using System.IO;
using System.Drawing;
using System.Linq;
using System.Collections.Generic;
using System.Security.Cryptography;
public static class Verify16b {
 public static void Run(string root){
  var rows=new List<string>();
  foreach(string n in new[]{"tide","blaze","quake","march","fortress","rite","volley","guardians"}){
   string path=Path.Combine(root,"assets/sprites/fx/cutin_"+n+".png");
   using(var b=new Bitmap(path)){
    var colors=new HashSet<int>();int transparent=0,partial=0,isolated=0;
    for(int y=0;y<b.Height;y++)for(int x=0;x<b.Width;x++){
     var c=b.GetPixel(x,y);colors.Add(c.ToArgb());if(c.A==0)transparent++;else if(c.A!=255)partial++;
     bool match=false;
     for(int yy=Math.Max(0,y-1);yy<=Math.Min(b.Height-1,y+1);yy++)for(int xx=Math.Max(0,x-1);xx<=Math.Min(b.Width-1,x+1);xx++)if((x!=xx||y!=yy)&&b.GetPixel(xx,yy).ToArgb()==c.ToArgb())match=true;
     if(!match)isolated++;
    }
    if(b.Width!=560||b.Height!=220||colors.Count>24||transparent!=0||partial!=0||isolated!=0)throw new Exception("File constraints failed: "+n);
    string hash;using(var sha=SHA256.Create())using(var f=File.OpenRead(path)){hash=BitConverter.ToString(sha.ComputeHash(f)).Replace("-","");}
    rows.Add("{\"name\":\""+n+"\",\"width\":"+b.Width+",\"height\":"+b.Height+",\"colors\":"+colors.Count+",\"transparent_pixels\":"+transparent+",\"partial_alpha_pixels\":"+partial+",\"isolated_8_neighbor_pixels\":"+isolated+",\"sha256\":\""+hash+"\"}");
   }
  }
  string json="["+string.Join(",\n",rows)+"]";
  File.WriteAllText(Path.Combine(root,"work/2026-12-01-모션외형/preview-16b/verification.json"),json);
  Console.WriteLine(json);
 }
}
