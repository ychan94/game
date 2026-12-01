// KILNBORN / handoff 01 / 2026-12-01
// System.Drawing only; integer rasterization, binary alpha, fixed seed.
// Run from repository root: powershell -NoProfile -File work/2026-12-01-그림3종/fx_gen/run.ps1
using System;
using System.IO;
using System.Text;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
using System.Collections.Generic;
using System.Globalization;

public static class KilnFx {
    const int N=96;
    const double PI=Math.PI;
    static readonly int[] Pal={0, unchecked((int)0xff202020), unchecked((int)0xff505050), unchecked((int)0xff909090), unchecked((int)0xffcccccc), unchecked((int)0xffffffff)};
    static readonly string[] Roles="spear archer shield axe cavalry slinger healer cannon twin general sniper haetae cheoyong dragon baekho jujak hyeonmu".Split(' ');
    static readonly int[] Flight={28,25,22,46,60,68,76,84,91,94,96,98};
    static readonly int[] RockX={28,25,22,43,54,64,73,81,86,86,86,86};
    static readonly int[] RockY={57,53,49,34,27,29,38,53,66,66,66,66};
    static int R(double x) { return (int)Math.Round(x); }
    static double Clamp(double x,double a,double b) { return Math.Max(a,Math.Min(b,x)); }
    static double Hash(int n) { uint x=unchecked((uint)(n+20261201)); x^=x<<13;x^=x>>17;x^=x<<5;return (x%10000)/10000.0; }
    struct V { public double x,y; public V(double a,double b){x=a;y=b;} }
    class Canvas {
        public int[] p=new int[N*N];
        public void Dot(int x,int y,int c) { if(x>=2&&x<N-2&&y>=2&&y<N-2) p[y*N+x]= c>=0&&c<Pal.Length ? Pal[c]:c; }
        public void Box(double x,double y,int w,int h,int c) { for(int j=0;j<h;j++)for(int i=0;i<w;i++)Dot(R(x)+i,R(y)+j,c); }
        public void Disk(double x,double y,double rx,double ry,int c) {
            for(int j=R(y-ry);j<=R(y+ry);j++)for(int i=R(x-rx);i<=R(x+rx);i++)
                if((i-x)*(i-x)/(rx*rx)+(j-y)*(j-y)/(ry*ry)<=1)Dot(i,j,c);
        }
        public void Line(double ax,double ay,double bx,double by,double w,int c) {
            int steps=Math.Max(1,R(Math.Max(Math.Abs(bx-ax),Math.Abs(by-ay))*2));
            for(int i=0;i<=steps;i++) { double t=(double)i/steps; if(w<=1)Dot(R(ax+(bx-ax)*t),R(ay+(by-ay)*t),c); else Disk(ax+(bx-ax)*t,ay+(by-ay)*t,w/2,w/2,c); }
        }
        public void Poly(int c,params double[] xy) {
            int n=xy.Length/2; double min=96,max=0;
            for(int i=0;i<n;i++){min=Math.Min(min,xy[2*i+1]);max=Math.Max(max,xy[2*i+1]);}
            for(int y=Math.Max(2,(int)Math.Floor(min));y<=Math.Min(93,(int)Math.Ceiling(max));y++){
                var hits=new List<double>();
                for(int a=0,b=n-1;a<n;b=a++) {
                    double ya=xy[a*2+1],yb=xy[b*2+1];
                    if((ya>y+.01)!=(yb>y+.01))hits.Add(xy[a*2]+(y+.01-ya)*(xy[b*2]-xy[a*2])/(yb-ya));
                }
                hits.Sort();for(int a=0;a+1<hits.Count;a+=2)for(int x=(int)Math.Ceiling(hits[a]);x<=Math.Floor(hits[a+1]);x++)Dot(x,y,c);
            }
        }
        public void Arc(double x,double y,double rx,double ry,double a,double span,double width,int c) {
            int steps=Math.Max(4,R(Math.Abs(span)*Math.Max(rx,ry)/30));
            for(int i=0;i<steps;i++) { double t=(double)i/steps, u=(i+1.0)/steps;
                double aa=(a+span*t)*PI/180,bb=(a+span*u)*PI/180;
                Line(x+Math.Cos(aa)*rx,y+Math.Sin(aa)*ry,x+Math.Cos(bb)*rx,y+Math.Sin(bb)*ry,Math.Max(1,width*(.22+.78*t)),c);
            }
        }
        public void Streak(double x,double y,double len,double width,double angle,int c) {
            double a=angle*PI/180,dx=Math.Cos(a),dy=Math.Sin(a),nx=-dy,ny=dx;
            Poly(c,x,y,x-dx*len*.70+nx*width,y-dy*len*.70+ny*width,x-dx*len,y-dy*len,x-dx*len*.70-nx*width*.42,y-dy*len*.70-ny*width*.42);
        }
        public void Flash(double x,double y,double s,int c) {
            Poly(c,x-s,y,x-3,y-3,x,y-s*.8,x+3,y-3,x+s,y,x+3,y+3,x,y+s*.8,x-3,y+3);
        }
        public Bitmap Finish() {
            int[] outp=(int[])p.Clone();
            // One opaque pixel of the darkest neutral tone around every disconnected fragment.
            for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++)if(p[y*N+x]!=0) {
                if(p[y*N+x-1]==0)outp[y*N+x-1]=Pal[1];
                if(p[y*N+x+1]==0)outp[y*N+x+1]=Pal[1];
                if(p[(y-1)*N+x]==0)outp[(y-1)*N+x]=Pal[1];
                if(p[(y+1)*N+x]==0)outp[(y+1)*N+x]=Pal[1];
            }
            Bitmap b=new Bitmap(N,N,PixelFormat.Format32bppArgb);
            for(int y=0;y<N;y++)for(int x=0;x<N;x++) b.SetPixel(x,y,Color.FromArgb(outp[y*N+x]));
            return b;
        }
    }
    static void Debris(Canvas c,int k,double x,double y,int seed,bool up,bool rock) {
        double t=k-8;
        int count=k==9?13:k==10?9:4;
        for(int i=0;i<count;i++) {
            double a=Hash(seed+i*7)*PI*2, v=2+Hash(seed+i*13)*4;
            double px=x+Math.Cos(a)*(8+t*v),py=y+Math.Sin(a)*(8+t*v)+(up?-t*4:t*t*.7);
            int shade=k==11?2:(i%3)+2;
            double s=k==11?1:2+Hash(i+seed)*2;
            if(rock&&i%3==0)c.Poly(unchecked((int)0xff8d7a62),px-s,py,px,py-s,px+s+1,py+1,px,py+s);
            else c.Streak(px,py,3+s*2,s*.7,a*180/PI,shade);
        }
    }
    static void Dust(Canvas c,int k,double x,double y,int count) {
        for(int i=0;i<count;i++){
            double t=(k+i%3)*.7,px=x-i*7-t*2,py=y-2-Math.Sin(i*2.1)*4-t*(i%2+1);
            c.Poly(2,px-4,py+3,px-5,py,px-2,py-3,px+2,py-4,px+5,py+2);
            c.Line(px-2,py-2,px+1,py-3,1,3);
        }
    }
    static void Arrow(Canvas c,double x,double y,double a,int bright,bool material) {
        c.Streak(x-5,y+2,29,3,a,2);
        double dx=Math.Cos(a*PI/180),dy=Math.Sin(a*PI/180),nx=-dy,ny=dx;
        c.Line(x-dx*24,y-dy*24,x-dx*5,y-dy*5,2,material?unchecked((int)0xff88735b):3);
        c.Poly(bright,x,y,x-dx*10+nx*4,y-dy*10+ny*4,x-dx*8,y-dy*8,x-dx*10-nx*4,y-dy*10-ny*4);
        c.Line(x-dx*22+nx*3,y-dy*22+ny*3,x-dx*18,y-dy*18,2,4);
        c.Line(x-dx*22-nx*3,y-dy*22-ny*3,x-dx*18,y-dy*18,2,4);
    }
    static void Spear(Canvas c,int k,bool cavalry) {
        double x=Flight[k],y=cavalry?43:48;
        if(k<3){
            c.Streak(x,y,12+k*2,2+k,0,2+k/2);
            c.Arc(x-4,y,9-k,12-k,75,200,2,2);
            for(int i=0;i<2;i++)c.Line(x-14-i*5,y-8+i*15,x-7-i*4,y-8+i*15,1,2);
            if(cavalry)Dust(c,k,31,74,2+k);
            return;
        }
        if(k>=9){Debris(c,k,cavalry?73:77,y,11,cavalry,false);if(cavalry)Dust(c,k,52,77,3);return;}
        double w=k==3?12:k==4?9:6-(k-5)*.7;
        double len=k<=4?x-7:40;
        // Two dark displaced smears, narrow bright core, scrolling curled wake.
        c.Streak(x-6,y+5,len, w,0,2); c.Streak(x-12,y-4,len-5,w*.5,0,2);
        c.Streak(x,y,len,w,0,3); c.Streak(x,y,len-4,w*.50,0,k<5?5:4);
        c.Line(x-len+7,y,x-6,y,1,5);
        for(int i=0;i<2;i++){double xx=x-24-i*16; c.Arc(xx,y+(i==0?-7:8),9,6,35+k*26,240,3,3);c.Arc(xx,y+(i==0?-7:8),8,5,85+k*26,150,1,4);}
        if(k==3)c.Flash(x-3,y,24,5);
        if(k==4)c.Flash(x-2,y,13,5);
        if(cavalry){
            Dust(c,k,x-8,78,5);
            for(int i=0;i<3;i++)c.Line(x-46-i*2,23+i*17,x-23+i*2,23+i*17,1,i==1?4:3);
            for(int i=0;i<2;i++){double hx=x-14-i*20; c.Arc(hx,66+(i%2)*7,5,4,10,270,2,3);}
        }
    }
    static void Volley(Canvas c,int k,bool cannon) {
        if(k<3){
            if(!cannon){c.Arc(25-k,48,7,15,260,200,2,2+k/2);
                c.Line(26-k,34,19-k*2,48,1,3);c.Line(19-k*2,48,26-k,62,1,3);}
            else for(int i=0;i<3;i++){c.Line(12,40+i*7,26-k,40+i*7,3,2);c.Box(12-k,40+i*7,2,2,3);}
            for(int i=0;i<(cannon?3:1);i++)Arrow(c,30-k*2,44+i*5,0,3,cannon);
            return;
        }
        if(k>=9){Debris(c,k,75,48,cannon?67:23,false,false);return;}
        if(!cannon)c.Arc(26,48,9+(k-3)*2,18+(k-3)*2,250,210,Math.Max(1,5-(k-3)),k<5?4:2);
        else {Dust(c,k-2,38,61,3);c.Arc(28,48,6+(k-3),12,250,190,2,k<5?4:2);}
        int num=cannon?5:4;
        for(int i=0;i<num;i++){
            double age=k-3-i*.65;
            if(age<0)continue;
            double a=(i-(num-1)*.5)*(cannon?7:10);
            double x=36+age*15, y=48+Math.Sin(a*PI/180)*(x-20);
            if(x>102)continue;
            if(cannon){
                c.Streak(x-17,y,22,5,a,2);c.Streak(x-15,y,17,3,a,3);
                c.Streak(x-15,y,9,2,a,5);
                c.Box(x-38,y+3,2,2,3);
            }
            Arrow(c,x,y,a,k<=4?5:4,cannon);
        }
        if(k<=4){c.Flash(30,48,k==3?25:17,4);c.Flash(30,48,k==3?17:11,5);}
        if(cannon&&k<=6)for(int i=0;i<3;i++)c.Streak(42+i*4,34+i*14,17,4,-25+i*25,3);
    }
    static void Shield(Canvas c,int k) {
        if(k>=9){
            for(int i=0;i<6-(k-9)*2;i++)c.Arc(56,47,25+(k-8)*3,33+(k-8)*2,i*60+k*7,26,2,k==9?3:2);
            Debris(c,k,54,66,47,false,false);return;
        }
        double t=k<3?(k+1)/4.0:1,cy=k<3?74-k*8:46;
        double rx=26*t,ry=33*t;
        c.Disk(56,cy,rx,ry,2);
        c.Arc(56,cy,rx-1,ry-1,0,360,3,k==3?5:4);
        c.Arc(56,cy,rx-6,ry-7,0,360,2,k==3?4:3);
        // Woven rattan shield: curved crossing ribs, offset center boss.
        for(int i=-1;i<=1;i++){
            c.Arc(56+i*6*t,cy,rx*.5,ry*.72,105,150,2,3);
            c.Arc(56+i*6*t,cy,rx*.5,ry*.72,-75,150,1,4);
        }
        c.Arc(56,cy-ry*.25,rx*.78,ry*.25,0,180,2,3);
        c.Arc(56,cy+ry*.16,rx*.78,ry*.25,0,180,2,3);
        c.Disk(56,cy,5*t,7*t,k==3?5:4);c.Disk(57,cy+2,2*t,3*t,2);
        if(k>=3){Dust(c,k-2,75,82,7);c.Arc(55,80,26+(k-3)*2,5+(k-3),10,170,2,k<5?4:2);}
        if(k==3){c.Flash(56,46,24,5);c.Streak(55,17,24,6,-90,4);}
        if(k>=6){c.Line(37,29,44,36,1,4);c.Line(71,48,68,60,2,4);}
    }
    static void Axe(Canvas c,int k) {
        if(k>=9){Debris(c,k,48,48,51,false,false);for(int i=0;i<3;i++)c.Arc(48,48,34+(k-9)*4,28+(k-9)*4,40+i*120+k*14,22,2,2);return;}
        double a=k<3?205-k*18: -90+(k-3)*144; // 720 degrees from frame 3 to frame 8.
        double r=k<3?12+k*3:32;
        c.Arc(48,48,r-5,r-9,a-160,155,k<3?3:8,2);
        c.Arc(48,48,r,r*.85,a-135,125,k<3?4:10,k<3?3:3);
        c.Arc(48,48,r-1,r*.85-1,a-110,100,k<3?2:5,k==3?5:4);
        c.Arc(48,48,r-8,r*.85-7,a+20,110,3,3);
        double angle=a*PI/180,x=48+Math.Cos(angle)*r,y=48+Math.Sin(angle)*r*.85;
        // The blunt axe heel and hooked cutting edge are readable at the arc's head.
        double dx=Math.Cos(angle),dy=Math.Sin(angle);
        c.Poly(4,x-dy*9,y+dx*9,x+dx*7-dy*7,y+dy*7+dx*7,x+dx*10+dy*5,y+dy*10-dx*5,x+dy*9,y-dx*9,x-dx*4,y-dy*4);
        if(k==3)c.Flash(x,y,18,5);
        if(k>=4)for(int i=0;i<4;i++){double b=angle+i*1.7;c.Streak(48+Math.Cos(b)*40,48+Math.Sin(b)*35,6,1,b*180/PI,3);}
    }
    static void Slinger(Canvas c,int k) {
        if(k>=9){Debris(c,k,80,64,101,false,true);return;}
        double x=RockX[k],y=RockY[k];
        if(k<3)c.Arc(28,52,15-k,13,60+k*45,230,2,2+k/2);
        else {
            for(int i=1;i<4;i++){int q=Math.Max(0,k-i);c.Streak(RockX[q]+4,RockY[q],9,3,-20+(q-3)*16,2);}
            c.Streak(x-3,y+2,k==3?32:24,k==3?12:8,-20+(k-3)*16,3);
            c.Streak(x-3,y+1,19,5,-20+(k-3)*16,k<5?5:4);
        }
        if(k==8){
            c.Flash(x-5,y,20,4);c.Flash(x-5,y,10,5);
            for(int i=0;i<6;i++){double a=i*1.1;c.Poly(unchecked((int)0xff8d7a62),x-6+Math.Cos(a)*13,y+Math.Sin(a)*15,x-2+Math.Cos(a)*13,y-4+Math.Sin(a)*15,x+2+Math.Cos(a)*13,y+2+Math.Sin(a)*15);}
        } else {
            // A small actual stone inside a substantially larger neutral speed envelope.
            c.Poly(2,x-8,y-2,x-5,y-8,x+3,y-7,x+8,y-1,x+5,y+6,x-4,y+7);
            c.Poly(unchecked((int)0xff8d7a62),x-6,y-2,x-3,y-6,x+3,y-5,x+6,y,x+3,y+4,x-3,y+5);
            c.Poly(unchecked((int)0xffb6a38a),x-5,y-2,x-2,y-5,x+3,y-4,x+1,y,x-3,y+1);
            c.Line(x-1,y+3,x+3,y+1,1,2);
        }
        if(k==3){c.Flash(x-9,y+2,22,5);c.Arc(x-9,y+2,20,18,80,190,3,4);}
    }
    static void Fan(Canvas c,double x,double y,double a,double size,int shade) {
        var pts=new List<double>();pts.Add(x);pts.Add(y);
        for(int i=0;i<=6;i++){double b=(a-60+i*20)*PI/180;pts.Add(x+Math.Cos(b)*size);pts.Add(y+Math.Sin(b)*size);}
        c.Poly(shade,pts.ToArray());
        for(int i=0;i<=6;i++){double b=(a-60+i*20)*PI/180;c.Line(x,y,x+Math.Cos(b)*(size-2),y+Math.Sin(b)*(size-2),1,i%2==0?4:2);}
    }
    static void Healer(Canvas c,int k) {
        if(k>=9){Debris(c,k,48,30-(k-9)*4,173,true,false);return;}
        double yy=k<3?58-k*3:59-(k-3)*7,sz=k<3?10+k*2:22-(k>5?k-5:0);
        double sway=Math.Sin(k*1.4)*7;
        c.Arc(45,yy+15,15,12,80+k*30,230,3,2);
        Fan(c,42+sway,yy+8,-95+Math.Sin(k*1.5)*25,sz,k==3?5:k<3?2:3);
        // Three hanging shaman bells with visible clappers, all rising together.
        for(int i=0;i<3;i++){
            double x=59+sway+i*7,y=yy-4+i*8;
            c.Line(x-3,y-7,x,y-4,1,3);c.Poly(k==3?5:4,x-3,y-4,x+2,y-5,x+4,y+2,x-5,y+3);
            c.Dot(R(x),R(y+5),3);c.Line(x-3,y+1,x+2,y+1,1,2);
        }
        for(int i=0;i<2;i++){
            double x=35+i*22;
            c.Arc(x,yy+15,9,23,90+k*18+i*180,160,4,k<3?2:3);
            c.Arc(x-1,yy+12,8,22,120+k*18+i*180,100,2,k==3?5:4);
        }
        if(k==3){c.Flash(45,yy,26,5);c.Arc(48,78,30,8,0,360,3,4);}
        if(k>4)c.Streak(29,yy-10,11,2,-90,4);
    }
    static void Twin(Canvas c,int k) {
        if(k>=9){Debris(c,k,50,47,211,false,false);return;}
        if(k<3){c.Streak(29-k*2,40,16,2,-40,2);c.Streak(34-k*2,57,17,2,40,3);return;}
        int pair=(k-3)/2;bool strike=(k-3)%2==0;
        double a=-45+pair*27,sz=strike?64:46,x=50+pair*3,y=47-pair*3;
        c.Streak(x+Math.Cos(a*PI/180)*sz/2-5,y+Math.Sin(a*PI/180)*sz/2+4,sz,8,a,2);
        for(int i=0;i<2;i++){
            double b=(a+i*90)*PI/180,xx=x+Math.Cos(b)*sz/2,yy=y+Math.Sin(b)*sz/2;
            c.Streak(xx,yy,sz,strike?10:5,a+i*90,3);
            c.Streak(xx,yy,sz-5,strike?4:2,a+i*90,strike?5:4);
        }
        c.Arc(x,y,34,30,a+110,100,3,3);
        if(strike)c.Flash(x,y,k==3?20:10,k==3?5:4);
    }
    static void General(Canvas c,int k) {
        if(k>=9){for(int i=0;i<5-(k-9);i++)c.Arc(46,53,36+(k-9)*3,25+(k-9)*3,i*75+k*8,25,2,2);Debris(c,k,57,31,227,true,false);return;}
        double size=k<3?7+k*3:15;
        if(k<=5){
            c.Disk(36,53,size,size*.85,2);c.Arc(36,53,size,size*.85,0,360,3,k==3?5:4);
            c.Arc(36,53,size-4,size*.85-4,0,360,1,3);
            c.Line(25-k%2*3,34,37,49,3,4);c.Line(48+k%2*3,35,38,49,2,3);
        }
        if(k>=3){
            for(int i=0;i<3;i++){
                double radius=13+(k-3)*5-i*8;if(radius<5)continue;
                c.Arc(42,53,radius*1.15,radius*.82,0,360,i==0?3:2,k==3?5:(i==2?4:3));
            }
            // Cloth motion changes its silhouette, rather than scaling a static flag.
            double wave=Math.Sin(k*1.8)*5;
            c.Line(57,22,57,66,2,3);
            c.Poly(3,59,23,70,25+wave,84,22-wave,79,33,85,42+wave,71,39-wave,59,40);
            c.Line(60,25,70,28+wave,2,4);c.Line(70,28+wave,80,25-wave,1,4);
            c.Line(63,32,70,34,1,2);
        }
        if(k==3)c.Flash(36,53,25,5);
    }
    static void Sniper(Canvas c,int k) {
        if(k<3){c.Arc(26-k*2,48,6,15,260,200,2,2);Arrow(c,32-k*3,48,0,3,false);c.Line(34,48,54+k*5,48,1,2);return;}
        if(k>=9){for(int i=0;i<5-(k-9);i++)c.Line(17+i*16+(k-9)*3,48+(i%2==0?-2:2),25+i*16+(k-9)*3,48+(i%2==0?-2:2),1,2+(i%2));Debris(c,k,78,48,239,false,false);return;}
        double x=Flight[k]+5;
        c.Streak(x-3,48,x-8,k==3?8:3,0,3);
        c.Line(15+(k-3)*4,48,Math.Min(92,x),48,k==3?3:1,k<5?5:4);
        Arrow(c,x,48,0,k<6?5:4,false);
        c.Arc(32+(k-3)*9,48,4,14+(k-3)*2,270,180,2,k==3?4:2);
        if(k==3)c.Flash(x-6,48,25,5);
    }
    static void Haetae(Canvas c,int k) {
        if(k>=9){Debris(c,k,73,48,251,false,false);return;}
        if(k<3){c.Arc(25-k,48,7+k*2,8+k*2,20+k*40,260,3,2);c.Streak(32-k,48,14,3,0,3);return;}
        double end=51+(k-3)*8,spread=k<=4?22:20+(k-5)*2;
        double jitter=Math.Sin(k*2)*3;
        c.Poly(2,21,48,end-16,48-spread,end-6,48-spread-5,end-10,44-spread/2,end,35+jitter,end-6,48,end,61+jitter,end-14,56+spread/2,end-4,48+spread,end-19,48+spread-2);
        c.Poly(3,22,48,end-18,40-spread/2,end-11,40-spread,end-13,44,end-2,42+jitter,end-12,49,end-3,58+jitter,end-23,53+spread/2);
        c.Poly(k<=4?5:4,23,48,end-23,43,end-11,45,end-17,48,end-8,52,end-24,53);
        // Curved gaps separate licking flames, keeping the cone from reading as a solid triangle.
        c.Poly(2,end-30,41,end-23,34,end-17,33,end-21,40,end-12,41,end-22,44);
        c.Poly(2,end-27,54,end-17,53,end-12,58,end-18,56,end-20,63,end-25,61);
        c.Arc(end-18,35+jitter,8,6,90,220,3,3);
        c.Arc(end-17,60-jitter,7,6,220,200,3,3);
        c.Line(end-27,45,end-20,43,2,4);
        // Advected flame tongues break away at the moving leading edge.
        for(int i=0;i<3;i++)c.Streak(end+5-i*3,33+i*15+jitter,10,3,-20+i*20,3);
        if(k==3)c.Flash(34,48,26,5);
    }
    static void Cheoyong(Canvas c,int k) {
        if(k>=9){Debris(c,k,48,47,269,true,false);for(int i=0;i<3;i++)c.Arc(48,47,35,32,k*20+i*120,30,3,2);return;}
        double a=k<3?80+k*20:(k-3)*88;
        double r=k<3?10+k*3:32;
        for(int i=0;i<2;i++){
            c.Arc(48,47,r,r*.85,a+i*180-150,140,k<3?4:13,2);
            c.Arc(48,47,r-2,r*.85-2,a+i*180-105,100,k<3?3:10,k==3?5:4);
            c.Arc(48,47,r-7,r*.85-7,a+i*180-80,70,3,3);
            if(k>=3){
                double b=(a+i*180-10)*PI/180,dx=Math.Cos(b),dy=Math.Sin(b),x=48+dx*r,y=47+dy*r*.85;
                c.Poly(k==3?5:4,x-dy*8,y+dx*8,x+dx*6-dy*5,y+dy*6+dx*5,x+dx*4+dy*8,y+dy*4-dx*8,x-dx*8+dy*6,y-dy*8-dx*6);
                c.Line(x-dx*4+dy*3,y-dy*4-dx*3,x+dy*7,y-dx*7,1,2);
            }
        }
        if(k>=3&&k<=5){
            // Round, smiling Cheoyong mask: brows, eyes, broad nose and moustache.
            c.Poly(3,40,31,51,29,58,35,58,48,52,56,43,55,36,46,36,37);
            c.Poly(4,41,32,51,31,55,36,54,45,49,52,41,48,38,39);
            c.Line(40,37,44,36,2,1);c.Line(48,36,52,37,2,1);
            c.Dot(42,40,1);c.Dot(50,40,1);c.Poly(3,45,39,48,43,44,44);
            c.Line(40,46,44,45,2,1);c.Line(48,45,52,46,2,1);c.Line(43,49,49,50,1,2);
        }
        if(k==3){c.Flash(21,44,15,5);c.Flash(73,51,15,5);}
    }
    static void Dragon(Canvas c,int k) {
        if(k>=9){Debris(c,k,53,24,281,true,false);for(int i=0;i<3;i++)c.Arc(48,68-i*18,18,8,20+k*18+i*100,100,2,2);return;}
        double top=k<3?71-k*7:43-(k-3)*4;
        double sway=Math.Sin(k*1.2)*5;
        var left=new List<double>();var right=new List<double>();
        for(int y=81;y>=top;y-=2){double t=(81-y)/(81-top),x=46+Math.Sin(t*7-k*.6)*(10+7*t),w=(k<3?5:10)*(1-.4*t);left.Add(x-w);left.Add(y);right.Insert(0,y);right.Insert(0,x+w);}
        left.AddRange(right);c.Poly(3,left.ToArray());
        double lastx=47,lasty=81;
        for(int y=79;y>=top;y-=2){double t=(81-y)/(81-top),x=44+Math.Sin(t*7-k*.6)*(10+7*t);c.Line(lastx,lasty,x,y,k==3?4:3,k<3?3:4);lastx=x;lasty=y;}
        for(int i=0;i<3;i++){
            double yy=76-i*18-(k%2)*4;if(yy<top)continue;
            c.Arc(48,yy,20-i*2,8,20+k*24+i*110,250,4,k==3?5:3);
            c.Arc(48,yy-2,19-i*2,7,40+k*24+i*110,100,2,4);
        }
        if(k>=3){
            double x=lastx,y=top;
            // Long dragon muzzle, antler forks, swept whiskers; matches s3 dragon.
            c.Poly(3,x-9,y+5,x-10,y-4,x-3,y-9,x+5,y-7,x+11,y-2,x+19,y-2,x+20,y+3,x+11,y+8,x+3,y+7,x-2,y+12);
            c.Poly(4,x-6,y-3,x,y-6,x+6,y-3,x+14,y,x+17,y+1,x+10,y+4,x+3,y+3,x-1,y+7);
            c.Line(x-4,y-6,x-8,y-14,2,3);c.Line(x-7,y-12,x-12,y-12,1,4);
            c.Line(x+2,y-6,x+1,y-14,2,4);c.Line(x+1,y-12,x+5,y-15,1,3);
            c.Line(x+4,y-2,x+7,y-2,2,1);c.Dot(R(x+7),R(y-3),5);
            c.Arc(x+16,y+4,9,4,0,150,1,4);
        }
        c.Arc(46,81,24+(k<3?-10:0),7,0,360,3,k==3?5:3);
        if(k==3){c.Flash(46,76,23,5);c.Streak(53,23,23,5,-90,5);}
    }
    static void Baekho(Canvas c,int k) {
        if(k>=9){Debris(c,k,64,41,307,false,false);for(int i=0;i<2;i++)c.Arc(39,48,41,34,-70+i*70,30,2,2);return;}
        if(k<3){for(int i=0;i<3;i++)c.Streak(24+i*8-k*2,67-i*2,11,2,-48,2+k/2);return;}
        double a=-48,dx=Math.Cos(a*PI/180),dy=Math.Sin(a*PI/180),travel=(k-3)*3;
        for(int i=0;i<3;i++){
            double x=58+i*10+travel*.4,y=22+i*9-travel*.4,len=k==3?58:54-(k-4)*3;
            c.Streak(x-4,y+5,len,7,a,2);c.Streak(x,y,len,6,a,3);c.Streak(x,y,len-4,2.5,a,k<=4?5:4);
        }
        c.Arc(34,51,24+(k-3)*5,26+(k-3)*3,-75,150,k==3?5:3,k==3?5:3);
        if(k==3)c.Flash(51,49,21,5);
    }
    static void Jujak(Canvas c,int k) {
        if(k>=9){Debris(c,k,49,73,331,true,false);return;}
        double y=k<3?20-k*3:33+(k-3)*8;
        double wing=k<3?9+k*3:(k==3?37:33-(k-4)*2),flap=Math.Sin(k*1.3)*4;
        if(k>=7){
            c.Arc(48,81,22+(k-7)*10,6+(k-7)*3,0,360,3,3);
            for(int i=0;i<5;i++)c.Streak(20+i*14,77-Math.Abs(i-2)*3,12,3,-110+i*10,4);
        }
        // Swept broad wings split into three clean feathers; downward beak and tail.
        for(int side=-1;side<=1;side+=2){
            c.Poly(3,48,y,48+side*wing*.40,y-9,48+side*wing,y-21+flap,48+side*wing*.90,y-9+flap,48+side*wing*.68,y-8,48+side*wing*.80,y-4+flap,48+side*wing*.50,y+1,48+side*wing*.60,y+4,48+side*wing*.26,y+8);
            c.Poly(k==3?5:4,48+side*4,y,48+side*wing*.42,y-6,48+side*(wing-4),y-17+flap,48+side*wing*.58,y-4,48+side*wing*.25,y+3);
            c.Line(48+side*wing*.33,y+2,48+side*wing*.58,y-2,1,2);
            if(k>=3)c.Streak(48+side*8,y-10,22,2,90-side*10,3);
        }
        c.Streak(48,y+13,k<3?20:42,k<3?3:7,90,3);
        c.Streak(48,y+13,k<3?17:35,3,90,k==3?5:4);
        c.Poly(k<3?3:4,44,y+4,48,y+1,53,y+5,50,y+11,48,y+16,45,y+10);
        c.Dot(49,R(y+6),1);
        if(k==3)c.Flash(48,y+6,24,5);
        if(k>=4){c.Streak(37,y-22,14,2,90,3);c.Streak(59,y-18,19,3,90,3);}
    }
    static void Hyeonmu(Canvas c,int k) {
        if(k>=9){for(int i=0;i<6-(k-9)*2;i++)c.Arc(48,78,39,57,i*30+185+k*3,17,2,2);Debris(c,k,48,46,347,true,false);return;}
        double rise=k<3?8+k*7:(k==3?40:44+(k-4)*3),rx=k<3?17+k*6:37;
        // Rasterized hollow shell: hex cells clipped by a growing half ellipse.
        for(int y=R(78-rise);y<=78;y++)for(int x=R(48-rx);x<=R(48+rx);x++){
            double q=(x-48)*(x-48)/(rx*rx)+(y-78)*(y-78)/(rise*rise);
            if(q<=1&&q>.87)c.Dot(x,y,k==3?5:3);
        }
        Canvas hex=new Canvas();
        for(int row=0;row<5;row++)for(int col=0;col<5;col++){
            double cx=15+col*17+(row%2)*8.5,cy=28+row*15;
            for(int i=0;i<6;i++){
                double a=(30+i*60)*PI/180,b=(90+i*60)*PI/180;
                hex.Line(cx+Math.Cos(a)*10,cy+Math.Sin(a)*10,cx+Math.Cos(b)*10,cy+Math.Sin(b)*10,1,k==3?5:3);
            }
        }
        for(int y=R(78-rise)+3;y<78;y++)for(int x=10;x<87;x++)
            if((x-48)*(x-48)/(rx*rx)+(y-78)*(y-78)/(rise*rise)<.86&&hex.p[y*N+x]!=0)c.Dot(x,y,hex.p[y*N+x]);
        c.Arc(48,78,rx,6,0,360,2,k==3?5:4);
        if(k>=3){
            double yy=75-(k-3)*5;
            c.Arc(52,yy,30,10,40+k*21,280,4,2);
            c.Arc(52,yy-1,29,10,50+k*21,260,2,4);
            double a=(50+k*21+260)*PI/180,x=52+Math.Cos(a)*29,y=yy-1+Math.Sin(a)*10;
            c.Poly(4,x-4,y-3,x+4,y-3,x+7,y,x+3,y+3,x-3,y+3);c.Dot(R(x+3),R(y-1),1);
        }
        if(k==3){c.Flash(48,39,18,5);c.Flash(21,76,9,5);}
    }
    static Bitmap BreakApart(string role,int k) {
        // Tear the actual outgoing silhouette into moving chunks. No unrelated generic burst.
        Canvas c=new Canvas();int seed=Array.IndexOf(Roles,role)*83+7;
        bool rise=role=="healer"||role=="dragon"||role=="jujak";
        using(Bitmap source=Frame(role,8)){
            double cx=0,cy=0,n=0;
            for(int y=0;y<96;y++)for(int x=0;x<96;x++)if(source.GetPixel(x,y).A>0){cx+=x;cy+=y;n++;}
            cx/=n;cy/=n;
            int t=k-8,block=5;double keep=t==1?.63:t==2?.27:.08;
            var tiles=new List<int>();
            for(int by=0;by<96;by+=block)for(int bx=0;bx<96;bx+=block){
                bool occupied=false;for(int yy=0;yy<block&&by+yy<96;yy++)for(int xx=0;xx<block&&bx+xx<96;xx++){
                    Color q=source.GetPixel(bx+xx,by+yy);if(q.A>0&&q.R>32)occupied=true;
                }if(occupied)tiles.Add(by*96+bx);
            }
            tiles.Sort(delegate(int a,int b){return Hash(a*7+seed).CompareTo(Hash(b*7+seed));});
            int kept=Math.Max(4,R(tiles.Count*keep));
            for(int it=0;it<Math.Min(kept,tiles.Count);it++){
                int by=tiles[it]/96,bx=tiles[it]%96;
                double vx=(bx+2-cx)*.19,vy=(by+2-cy)*.19;
                int ox=R(vx*t+(Hash(tiles[it]+seed)-.5)*4*t),oy=R(vy*t+(rise?-2*t:t*t*.7)+(Hash(tiles[it]+seed+37)-.5)*4*t);
                int extent=t==1?3:t==2?2:1;
                int drawn=0;
                for(int yy=0;yy<extent;yy++)for(int xx=0;xx<extent;xx++){
                    if(bx+xx>=96||by+yy>=96)continue;
                    Color p=source.GetPixel(bx+xx,by+yy);if(p.A==0||p.R==32)continue;
                    int tx=R(Clamp(bx+ox,3,89))+xx,ty=R(Clamp(by+oy,3,89))+yy;
                    if(p.R==p.G&&p.G==p.B){int shade=p.R>180?4:p.R>100?3:2;c.Dot(tx,ty,Math.Max(2,shade-(t>1?1:0)));}
                    else c.Dot(tx,ty,p.ToArgb());drawn++;
                }
                if(drawn==0)c.Box(Clamp(bx+ox,3,89),Clamp(by+oy,3,89),t==3?1:2,t==3?1:2,t==1?3:2);
            }
        }
        return c.Finish();
    }
    static Bitmap Frame(string role,int k) {
        if(k>=9)return BreakApart(role,k);
        Canvas c=new Canvas();
        switch(role){
            case "spear":Spear(c,k,false);break;case "cavalry":Spear(c,k,true);break;
            case "archer":Volley(c,k,false);break;case "cannon":Volley(c,k,true);break;
            case "shield":Shield(c,k);break;case "axe":Axe(c,k);break;case "slinger":Slinger(c,k);break;
            case "healer":Healer(c,k);break;case "twin":Twin(c,k);break;case "general":General(c,k);break;
            case "sniper":Sniper(c,k);break;case "haetae":Haetae(c,k);break;case "cheoyong":Cheoyong(c,k);break;
            case "dragon":Dragon(c,k);break;case "baekho":Baekho(c,k);break;case "jujak":Jujak(c,k);break;
            case "hyeonmu":Hyeonmu(c,k);break;
        }
        if(k<3)for(int i=0;i<c.p.Length;i++)if(c.p[i]==Pal[4]||c.p[i]==Pal[5])c.p[i]=Pal[3];
        return c.Finish();
    }
    static Graphics G(Bitmap b) {
        Graphics g=Graphics.FromImage(b);g.SmoothingMode=SmoothingMode.None;g.PixelOffsetMode=PixelOffsetMode.Half;
        g.InterpolationMode=InterpolationMode.NearestNeighbor;return g;
    }
    static Bitmap Tint(Bitmap b,Color tint) {
        Bitmap o=new Bitmap(b.Width,b.Height,PixelFormat.Format32bppArgb);
        for(int y=0;y<b.Height;y++)for(int x=0;x<b.Width;x++){Color p=b.GetPixel(x,y);if(p.A==0)continue;
            int l=Math.Max(p.R,Math.Max(p.G,p.B));
            o.SetPixel(x,y,Color.FromArgb(255,l*tint.R/255,l*tint.G/255,l*tint.B/255));
        }return o;
    }
    static void Sheet(Bitmap[] strips,string path,Color? tint,int start,int count) {
        using(Bitmap b=new Bitmap(2464,60+count*216))using(Graphics g=G(b))using(Font font=new Font("Consolas",12))using(Font small=new Font("Consolas",10)){
            g.Clear(Color.FromArgb(24,20,28));
            g.DrawString("KILNBORN / SKILL FX / 96px x 12 / 2x nearest",font,Brushes.White,12,8);
            for(int k=0;k<12;k++)g.DrawString(k.ToString("00")+" "+(k<3?"GATHER":k<5?"IMPACT":k<9?"TRAVEL":"BREAK"),small,Brushes.Gray,152+k*192,35);
            for(int r=0;r<count;r++){
                int y=60+r*216;g.DrawString(Roles[start+r],font,Brushes.White,12,y+82);
                for(int k=0;k<12;k++)g.DrawRectangle(Pens.DimGray,152+k*192,y,191,191);
                Bitmap src=strips[start+r];using(Bitmap coloured=tint.HasValue?Tint(src,tint.Value):null){
                    g.DrawImage(coloured??src,new Rectangle(152,y,2304,192),new Rectangle(0,0,1152,96),GraphicsUnit.Pixel);
                }
            }b.Save(path,ImageFormat.Png);
        }
    }
    static void TintedSheet(Bitmap[] strips,string path) {
        Color[] tints={Color.FromArgb(76,198,170),Color.FromArgb(240,122,50),Color.FromArgb(192,144,76)};
        string[] names={"CELADON #4cc6aa","CINNABAR #f07a32","EARTH #c0904c"};
        using(Bitmap b=new Bitmap(2464,60+17*3*204))using(Graphics g=G(b))using(Font font=new Font("Consolas",10)){
            g.Clear(Color.FromArgb(24,20,28));
            g.DrawString("KILNBORN / MULTIPLY TINT PREVIEW / EACH ROLE: CELADON, CINNABAR, EARTH / 2x",font,Brushes.White,12,8);
            for(int k=0;k<12;k++)g.DrawString(k.ToString("00"),font,Brushes.Gray,152+k*192,35);
            for(int r=0;r<17;r++)for(int t=0;t<3;t++){
                int y=60+(r*3+t)*204;
                g.DrawString(Roles[r]+"\n"+names[t].Replace(" ","\n"),font,Brushes.White,10,y+65);
                using(Bitmap src=Tint(strips[r],tints[t]))g.DrawImage(src,new Rectangle(152,y,2304,192),new Rectangle(0,0,1152,96),GraphicsUnit.Pixel);
            }b.Save(path,ImageFormat.Png);
        }
    }
    static void Validate(Bitmap[] strips,string dir) {
        StringBuilder csv=new StringBuilder("role,frame,opaque,grayscale_percent,colors,partial_alpha,min_x,min_y,max_x,max_y,centroid_x,centroid_y,white_pixels\n");
        StringBuilder summary=new StringBuilder();
        for(int r=0;r<Roles.Length;r++){
            Bitmap b=strips[r];var palette=new HashSet<int>();int total=0,gray=0,partial=0;
            for(int k=0;k<12;k++){
                int n=0,ng=0,pa=0,minx=96,miny=96,maxx=0,maxy=0,white=0;long sx=0,sy=0;
                var colors=new HashSet<int>();
                for(int y=0;y<96;y++)for(int x=0;x<96;x++){
                    Color p=b.GetPixel(k*96+x,y);if(p.A==0)continue;
                    n++;sx+=x;sy+=y;if(p.A!=255)pa++;if(p.R==p.G&&p.G==p.B)ng++;if(p.R==255&&p.G==255&&p.B==255)white++;
                    minx=Math.Min(x,minx);miny=Math.Min(y,miny);maxx=Math.Max(x,maxx);maxy=Math.Max(y,maxy);colors.Add(p.ToArgb());palette.Add(p.ToArgb());
                }
                if(n==0||pa!=0||colors.Count>32||minx==0||miny==0||maxx==95||maxy==95)throw new Exception("Invalid frame: "+Roles[r]+"/"+k);
                csv.AppendFormat(CultureInfo.InvariantCulture,"{0},{1},{2},{3:F2},{4},{5},{6},{7},{8},{9},{10:F2},{11:F2},{12}\n",Roles[r],k,n,100.0*ng/n,colors.Count,pa,minx,miny,maxx,maxy,(double)sx/n,(double)sy/n,white);
                total+=n;gray+=ng;partial+=pa;
            }
            if(b.Width!=1152||b.Height!=96||palette.Count>32||gray<total*.8)throw new Exception("Invalid strip "+Roles[r]);
            summary.AppendFormat(CultureInfo.InvariantCulture,"{0}: 1152x96; colors={1}; gray={2:F2}%; alpha=0/255; 12 nonempty frames; margin>=1px\n",Roles[r],palette.Count,100.0*gray/total);
        }
        File.WriteAllText(Path.Combine(dir,"pixel-audit.csv"),csv.ToString(),new UTF8Encoding(false));
        File.WriteAllText(Path.Combine(dir,"pixel-audit.txt"),summary.ToString(),new UTF8Encoding(false));Console.Write(summary.ToString());
    }
    static void Html(Bitmap[] strips,string dir) {
        StringBuilder h=new StringBuilder("<!doctype html><meta charset='utf-8'><title>KILNBORN skill animation review</title><style>body{background:#18141c;color:#ddd;font:15px system-ui;margin:24px}header{position:sticky;top:0;background:#18141cee;padding:12px;z-index:2}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}.card{border:1px solid #39313f;padding:10px;border-radius:8px}.card h3{margin:0 0 6px;font-size:15px}canvas{width:288px;height:288px;image-rendering:pixelated}button,input,select{margin:5px}small{color:#aaa}</style><header><b>KILNBORN · 17 SKILL EFFECTS</b><p>Sprite playback preview only · not a Godot capture</p><button id='play'>Pause</button><input id='frame' type='range' min='0' max='11' value='0'><span id='label'></span><select id='speed'><option value='20'>20 fps (game)</option><option value='12'>12 fps</option><option value='8'>8 fps</option><option value='4'>4 fps</option></select><select id='tint'><option value=''>Neutral</option><option>#4cc6aa</option><option>#f07a32</option><option>#c0904c</option></select><label><input id='flip' type='checkbox'>Left-facing</label><small>0–2 gather · 3–4 impact · 5–8 travel · 9–11 break</small></header><main>");
        for(int i=0;i<Roles.Length;i++){
            using(MemoryStream ms=new MemoryStream()){strips[i].Save(ms,ImageFormat.Png);h.Append("<div class='card'><h3>"+Roles[i]+"</h3><canvas width='96' height='96' data-src='data:image/png;base64,"+Convert.ToBase64String(ms.ToArray())+"'></canvas></div>");}
        }
        h.Append("</main><script>const cards=[...document.querySelectorAll('canvas')].map(c=>{let im=new Image();im.src=c.dataset.src;return {c,im}});let running=true,k=0,last=0;const slider=document.getElementById('frame'),label=document.getElementById('label'),tint=document.getElementById('tint'),flip=document.getElementById('flip'),speed=document.getElementById('speed');document.getElementById('play').onclick=e=>{running=!running;e.target.textContent=running?'Pause':'Play'};slider.oninput=()=>{k=+slider.value;running=false;document.getElementById('play').textContent='Play';draw()};function draw(){label.textContent=String(k).padStart(2,'0');slider.value=k;cards.forEach(({c,im})=>{let g=c.getContext('2d');g.clearRect(0,0,96,96);g.save();g.imageSmoothingEnabled=false;if(flip.checked){g.translate(96,0);g.scale(-1,1)}g.drawImage(im,k*96,0,96,96,0,0,96,96);if(tint.value){g.globalCompositeOperation='multiply';g.fillStyle=tint.value;g.fillRect(0,0,96,96);g.globalCompositeOperation='destination-in';g.drawImage(im,k*96,0,96,96,0,0,96,96)}g.restore();g.globalCompositeOperation='source-over'})}function tick(t){if(t-last>1000/+speed.value){if(running)k=(k+1)%12;draw();last=t}requestAnimationFrame(tick)}requestAnimationFrame(tick);</script>");
        File.WriteAllText(Path.Combine(dir,"preview.html"),h.ToString(),new UTF8Encoding(false));
    }
    public static void References(string root,string dir) {
        using(Bitmap b=new Bitmap(1152,1280))using(Graphics g=G(b))using(Font f=new Font("Consolas",10)){
            g.Clear(Color.FromArgb(24,20,28));
            for(int i=0;i<Roles.Length;i++)using(Bitmap src=new Bitmap(Path.Combine(root,"assets/sprites/unit/"+Roles[i]+"_s3.png"))){int x=i%9*128,y=i/9*150;g.DrawString(Roles[i],f,Brushes.White,x,y);g.DrawImage(src,new Rectangle(x,y+24,120,120),new Rectangle(0,0,src.Height,src.Height),GraphicsUnit.Pixel);}
            int row=0;foreach(string file in Directory.GetFiles(Path.Combine(root,"assets/sprites/fx"),"combo_*.png")){using(Bitmap src=new Bitmap(file)){int y=310+row*120;g.DrawString(Path.GetFileNameWithoutExtension(file),f,Brushes.White,0,y);g.DrawImage(src,new Rectangle(0,y+20,src.Width,src.Height),new Rectangle(0,0,src.Width,src.Height),GraphicsUnit.Pixel);}row++;}
            b.Save(Path.Combine(dir,"reference-contact.png"),ImageFormat.Png);
        }
    }
    public static void Run(string root,string dir) {
        string work=Directory.GetParent(dir).FullName;
        Bitmap[] strips=new Bitmap[Roles.Length];
        try{
            for(int r=0;r<Roles.Length;r++){
                strips[r]=new Bitmap(1152,96,PixelFormat.Format32bppArgb);
                using(Graphics g=G(strips[r]))for(int k=0;k<12;k++)using(Bitmap frame=Frame(Roles[r],k))g.DrawImageUnscaled(frame,k*96,0);
            }
            Validate(strips,dir);
            for(int r=0;r<Roles.Length;r++)strips[r].Save(Path.Combine(root,"assets/sprites/fx/skill_"+Roles[r]+".png"),ImageFormat.Png);
            Sheet(strips,Path.Combine(work,"sheet-01.png"),null,0,17);
            TintedSheet(strips,Path.Combine(work,"sheet-01-tint.png"));
            for(int start=0;start<17;start+=4)Sheet(strips,Path.Combine(dir,"detail-"+(start/4+1)+".png"),null,start,Math.Min(4,17-start));
            Html(strips,dir);
            Console.WriteLine("Saved 17 strips, 2 sheets, 5 detail sheets, pixel audit and animation preview.");
        }finally{foreach(Bitmap b in strips)if(b!=null)b.Dispose();}
    }
}
