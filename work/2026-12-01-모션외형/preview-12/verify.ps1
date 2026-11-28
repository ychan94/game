$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;using System.Drawing;using System.Drawing.Imaging;using System.IO;using System.Linq;using System.Collections.Generic;
public static class VerifyMotion {
 public static string Check(string root,string folder,string name,int size){using(var s=new Bitmap(Path.Combine(root,"assets/sprites/enemy/"+name+"_sheet.png")))using(var original=new Bitmap(Path.Combine(root,"assets/sprites/enemy/"+name+".png"))){
 if(s.Width!=size*12||s.Height!=size)throw new Exception(name+" dimensions");var pal=new HashSet<int>();for(int y=0;y<original.Height;y++)for(int x=0;x<original.Width;x++){var c=original.GetPixel(x,y);if(c.A>200)pal.Add(Color.FromArgb(255,c.R,c.G,c.B).ToArgb());}
 var colors=new HashSet<int>();var hashes=new HashSet<string>();var sha=System.Security.Cryptography.SHA256.Create();
 for(int f=0;f<12;f++){int bottom=-1,opaque=0;var bytes=new List<byte>();for(int y=0;y<size;y++)for(int x=0;x<size;x++){var c=s.GetPixel(f*size+x,y);bytes.AddRange(BitConverter.GetBytes(c.ToArgb()));if(c.A!=0&&c.A!=255)throw new Exception(name+" partial alpha");if(c.A==255){if(!pal.Contains(c.ToArgb()))throw new Exception(name+" palette");colors.Add(c.ToArgb());opaque++;bottom=Math.Max(bottom,y);if(x==0||x==size-1||y==0)throw new Exception(name+" border");}}if(bottom!=size-5||opaque<20)throw new Exception(name+" baseline/empty "+f);if(f>=2&&f<=7)hashes.Add(Convert.ToBase64String(sha.ComputeHash(bytes.ToArray())));}
 if(colors.Count>24||hashes.Count!=6)throw new Exception(name+" colors/unique walk");
 foreach(bool walk in new bool[]{false,true})using(var gif=new Bitmap(Path.Combine(folder,name+(walk?"-walk":"")+".gif"))){var dim=FrameDimension.Time;int count=walk?6:12;if(gif.GetFrameCount(dim)!=count)throw new Exception(name+" gif count");for(int f=0;f<count;f++){gif.SelectActiveFrame(dim,f);int src=walk?f+2:f;for(int y=0;y<size;y++)for(int x=0;x<size;x++){var wanted=s.GetPixel(src*size+x,y);if(wanted.A==0)wanted=Color.FromArgb(25,26,32);var actual=gif.GetPixel(x*3+1,y*3+1);if(actual.ToArgb()!=wanted.ToArgb())throw new Exception(name+" gif mismatch "+f);}}}
 return name+",PASS,"+s.Width+"x"+s.Height+",12,"+colors.Count+",0,"+(size-5)+",6,12/6,exact";
 }}
 public static void OneX(string root,string folder,string[] names){using(var b=new Bitmap(1280,1220))using(var g=Graphics.FromImage(b))using(var font=new Font("Arial",10)){g.Clear(Color.FromArgb(120,120,120));for(int i=0;i<names.Length;i++){g.DrawString(names[i],font,Brushes.White,2,i*100);using(var s=new Bitmap(Path.Combine(root,"assets/sprites/enemy/"+names[i]+"_sheet.png")))g.DrawImageUnscaled(s,120,i*100);}b.Save(Path.Combine(folder,"sheet-1x.png"));}}
}
'@
$root=(Resolve-Path '.').Path
$folder=Join-Path $root 'work/2026-12-01-모션외형/preview-12'
$manifest=Get-Content -Raw -Encoding UTF8 (Join-Path $folder 'generation-manifest.json') | ConvertFrom-Json
$rows=@('name,result,dimensions,frames,opaque_colors,partial_alpha,bottom_y,unique_walk_frames,gif_frame_counts,gif_vs_png')
foreach($item in $manifest){$rows += [VerifyMotion]::Check($root,$folder,$item.name,$item.size)}
[VerifyMotion]::OneX($root,$folder,[string[]]$manifest.name)
$rows | Set-Content -Encoding UTF8 (Join-Path $folder 'verified.csv')
$rows
