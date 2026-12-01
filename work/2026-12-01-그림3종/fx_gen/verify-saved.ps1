$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Collections.Generic;
public static class SavedFxAudit {
    public static void Run(string root, string dir) {
        string[] roles = {"spear","archer","shield","axe","cavalry","slinger","healer","cannon","twin","general","sniper","haetae","cheoyong","dragon","baekho","jujak","hyeonmu"};
        foreach(string role in roles) using(Bitmap b = new Bitmap(Path.Combine(root,"assets/sprites/fx/skill_"+role+".png"))) {
            if(b.Width!=1152 || b.Height!=96) throw new Exception(role+": dimensions");
            var colors = new HashSet<int>(); int opaque=0,gray=0; int[] frames=new int[12];
            for(int y=0;y<b.Height;y++) for(int x=0;x<b.Width;x++) {
                Color p=b.GetPixel(x,y); if(p.A==0)continue;
                if(p.A!=255)throw new Exception(role+": partial alpha");
                if(x%96==0 || x%96==95 || y==0 || y==95)throw new Exception(role+": frame edge");
                colors.Add(p.ToArgb());opaque++;frames[x/96]++;if(p.R==p.G&&p.G==p.B)gray++;
            }
            if(colors.Count>32 || gray<opaque*.8)throw new Exception(role+": palette");
            foreach(int n in frames)if(n==0)throw new Exception(role+": blank frame");
            Console.WriteLine(role+": saved PNG decoded and checked");
        }
        // Contact crop of the delivered multiplication sheet: all roles, frame 3 / frame 6, three tints.
        using(Bitmap src=new Bitmap(Path.Combine(Directory.GetParent(dir).FullName,"sheet-01-tint.png")))
        using(Bitmap dst=new Bitmap(1304,17*204+44)) using(Graphics g=Graphics.FromImage(dst)) using(Font f=new Font("Consolas",12)) {
            g.Clear(Color.FromArgb(24,20,28));g.SmoothingMode=System.Drawing.Drawing2D.SmoothingMode.None;
            g.PixelOffsetMode=System.Drawing.Drawing2D.PixelOffsetMode.Half;
            g.InterpolationMode=System.Drawing.Drawing2D.InterpolationMode.NearestNeighbor;
            g.DrawString("Delivered tint sheet / each tint: impact 03 and travel 06",f,Brushes.White,12,8);
            for(int r=0;r<17;r++) {
                g.DrawString(roles[r],f,Brushes.White,8,44+r*204+80);
                for(int t=0;t<3;t++) for(int a=0;a<2;a++) {
                    int frame=a==0?3:6;
                    g.DrawImage(src,new Rectangle(152+(t*2+a)*192,44+r*204,192,192),new Rectangle(152+frame*192,60+(r*3+t)*204,192,192),GraphicsUnit.Pixel);
                }
            }
            dst.Save(Path.Combine(dir,"tint-detail.png"),ImageFormat.Png);
        }
    }
}
'@
$repoRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../..'))
[SavedFxAudit]::Run($repoRoot, $PSScriptRoot)
