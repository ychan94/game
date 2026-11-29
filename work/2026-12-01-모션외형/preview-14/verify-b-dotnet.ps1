$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
using System.Collections.Generic;
public class VerifyB {
  static byte[] Pixels(Bitmap bitmap) {
    var data=bitmap.LockBits(new Rectangle(0,0,bitmap.Width,bitmap.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
    try { var result=new byte[bitmap.Width*bitmap.Height*4];for(int y=0;y<bitmap.Height;y++)Marshal.Copy(IntPtr.Add(data.Scan0,y*data.Stride),result,y*bitmap.Width*4,bitmap.Width*4);return result; }
    finally { bitmap.UnlockBits(data); }
  }
  public static string Run(string root,string task) {
    var lines=new List<string>();lines.Add("name,frames,rgba_differences,transparent_to_opaque,semi_transparent,cannon_left28_bottom_min,cannon_left28_bottom_max");
    long total=0,transparent=0;
    foreach(string role in new[]{"healer","cannon","twin","general","sniper"}) {
      using(var contact=new Bitmap(1536,640,PixelFormat.Format32bppArgb)) {
        for(int star=1;star<=5;star++) {
          string name=role+"_s"+star;long diff=0,alpha=0,semi=0;int feetMin=64,feetMax=-1;
          using(var png=new Bitmap(Path.Combine(root,"assets/sprites/unit",name+".png")))
          using(var gif=(Bitmap)Image.FromFile(Path.Combine(task,"preview-14","candidate-"+name+".gif"))) {
            if(png.Width!=768||png.Height!=64||gif.Width!=256||gif.Height!=256||gif.GetFrameCount(FrameDimension.Time)!=12)throw new Exception("dimensions/frames "+name);
            var output=Pixels(png);
            for(int f=0;f<12;f++) {
              gif.SelectActiveFrame(FrameDimension.Time,f);var source=Pixels(gif);int foot=-1;
              for(int y=0;y<256;y++)for(int x=0;x<256;x++) {
                int s=(y*256+x)*4,d=((y/4)*768+f*64+x/4)*4;
                if(source[s+3]==0){transparent++;if(output[d+3]!=0)alpha++;}
                bool same=source[s+3]==output[d+3];
                if(source[s+3]>0)for(int c=0;c<3;c++)if(source[s+c]!=output[d+c])same=false;
                if(!same)diff++;total++;
              }
              for(int y=0;y<64;y++)for(int x=0;x<64;x++) {
                int d=(y*768+f*64+x)*4;byte a=output[d+3];if(a!=0&&a!=255)semi++;
                if(x<29&&a>0)foot=Math.Max(foot,y);
                int bg=((x/4+y/4)%2==0)?235:205;
                var c=a==0?Color.FromArgb(bg,bg,bg):Color.FromArgb(a,output[d+2],output[d+1],output[d]);
                for(int yy=0;yy<2;yy++)for(int xx=0;xx<2;xx++)contact.SetPixel(f*128+x*2+xx,(star-1)*128+y*2+yy,c);
              }
              feetMin=Math.Min(feetMin,foot);feetMax=Math.Max(feetMax,foot);
            }
            if(diff!=0||alpha!=0||semi!=0)throw new Exception("pixel verification "+name);
            lines.Add(name+",12,"+diff+","+alpha+","+semi+","+(role=="cannon"?feetMin.ToString():"NA")+","+(role=="cannon"?feetMax.ToString():"NA"));
          }
        }
        contact.Save(Path.Combine(task,"preview-14","B-all-frames-"+role+".png"),ImageFormat.Png);
      }
    }
    File.WriteAllLines(Path.Combine(task,"preview-14","B-dotnet-verification.csv"),lines);
    return "Independent System.Drawing decode: 25 GIFs / 25 PNGs / 300 frames / "+total+" enlarged pixels; RGBA-visible mismatches=0; GIF transparent to PNG opaque=0; transparent source pixels="+transparent+"; semi-transparent PNG pixels=0.";
  }
}
'@
$taskDir = Split-Path -Parent $PSScriptRoot
$repoDir = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
[VerifyB]::Run($repoDir,$taskDir)
