#pragma once
#include "spectral.hpp"
#include "../bulk/transport.hpp"
namespace five {
constexpr int N=28;
struct Segment {
    const Net& net;
    int l=0,op[L][K]={},res[L]={};
    Poly a[K];
    void scale(int j,B x,B h){
        if(h.zero())return;
        if(x.zero()){
            for(int i=0;i<net.l;i++)res[i]+=op[i][j];
        }else a[j].factor(x,h);
    }
    Segment(const Region& c,Point x,Point h):net(c.net),l(c.count){
        std::memcpy(op,c.op,sizeof(op));
        for(int u=0;u<c.count;u++){
            for(auto m:c.pol[u]){
                Poly t;
                t.c[0]=m.mult;
                for(int j=0;j<net.nd;j++)for(int v=0;v<m.v[j];v++)t.factor(x[j],h[j]);
                a[u].add(t);
            }
        }
        // Keep the monomial factors separate from the unit polynomials.
        for(int j=0;j<net.nd;j++)if(!h[j].zero()){
            a[l].c[0]=1;
            for(int i=0;i<net.l;i++)op[i][l]=-c.shift[j][i];
            scale(l,x[j],h[j]);l++;
        }
    }
    Segment(const Net& n,B x,B h):net(n) {
        if(n.nd==2){
            l=5;
            for(int i=0;i<5;i++){op[i][i]=1;a[i].c[0]=1;}
            for(int i:{0,1,4})scale(i,x,h);
            a[2].factor(B(1)+x*2,h*2);a[3].factor(B(1)+x*.5,h*.5);
        }else{
            l=10;
            B f[3]={1,B(1)/3,B(1)/7};
            for(int i=0;i<3;i++){
                op[i][i]=-1;
                op[i+3][i+3]=1;op[i+3][9]=-1;
                op[i+6][9]=1;op[i+6][6+i]=-1;
                a[i].c[0]=1;scale(i,x,h);
                a[i+3].c[0]=1;a[i+3].factor(B(1)+x*f[i],h*f[i]);
                a[i+6].c[0]=-f[(i+1)%3]*f[(i+2)%3];
                for(int z=0;z<2;z++)a[i+6].factor(x,h);
                a[i+6].c[0]+=1;
            }
            a[9].c[0]=B(1)/21;
            for(int z=0;z<3;z++)a[9].factor(x,h);
            a[9].c[0]+=1;
        }
    }
    // Euler logarithmic derivative through N. b[j] bounds the sum of
    // the coefficient norms from degree j on.
    bool expand(Axis d[N+1],double b[N+2],bool& sing) const{
        array<B,L> v[N+1]={};
        for(int i=0;i<net.l;i++)if(res[i]){v[0][i]=res[i];sing=true;}
        b[N+1]=0;
        for(int i=0;i<l;i++){
            auto& p=a[i];
            if(!p.d)continue;
            B s=0;
            for(int k=1;k<=p.d;k++)s+=p.c[k].size();
            B diff=p.c[0]-s;
            if(!(diff.low()>.1*p.c[0].high()))return false;
            B q[N+1]={};
            for(int n=1;n<=N;n++){
                B w=n<=p.d?p.c[n]*n:B();
                for(int j=1;j<=std::min(n,p.d);j++)w-=p.c[j]*q[n-j];
                q[n]=w/p.c[0];
                for(int j=0;j<net.l;j++)if(op[j][i])v[n][j]+=q[n]*op[j][i];
            }
            B r=0;
            for(int j=1;j<=p.d;j++)for(int k=N-j+1;k<=N;k++)r+=B(p.c[j].size())*q[k].size();
            double tail=(r/diff).size();
            if(tail>1e-14)return false;
            for(int j=0;j<net.l;j++)b[N+1]+=std::abs(op[j][i])*tail;
        }
        b[N+1]=cap(b[N+1]);
        for(int i=N;i>=0;i--){d[i].set(v[i],net.l);b[i]=cap(b[i+1]+d[i].size());}
        return true;
    }
};

struct Track{
    const Net& s;
    int steps=0;
    State f[W+1][N+1];
    double tail[W+1][W+1];
    double X[S][N],Y[H][N];
    Track(const Net& n):s(n){}
    bool step(const Segment& path,State& state,bool inverse=false) {
        Axis d[N+1];double b[N+2];bool sing=false;
        if(!path.expand(d,b,sing))return false;
        steps++;
        std::memset(tail,0,sizeof(tail));
        f[0][0][0]=state[0];
        for(int k=1;k<=s.D;k++){
            int p0=sing?k-1:0,m=s.w[k-1],h=s.w[k];
            const Matrix& op=s.m[k];
            for(int p=p0;p>=0;p--){
                if(sing)f[p+1][0][k]=op.apply(d[0],f[p][0][k-1],1./(p+1));
                // The logarithmic degree of a positive power is at most weight-1.
                int maxj=p==k-1?0:N;
                double error[N+1]={};
                double rem=b[0]*tail[p][k-1]+(p<p0?(p+1)*tail[p+1][k]:0);
                for(int j=0;j<=maxj;j++){
                    auto& v=f[p][j][k-1];
                    rem+=b[N+1-j]*v.size();
                    for(int n=std::max(j,1);n<=N;n++){
                        auto& t=d[n-j];
                        error[n]+=t.size()*v.rad+(t.rad+MAT*t.mag)*v.mag;
                    }
                }
                tail[p][k]=cap(rem/(N+1));
                for(int l=0;l<s.l;l++){
                    double a[N+1];
                    for(int j=0;j<=N;j++)a[j]=d[j].v[l];
                    for(int i=0;i<m;i++){
                        auto& x=X[l*m+i];
                        for(int n=1;n<=N;n++)x[n-1]=a[n]*f[p][0][k-1].v[i];
                        for(int j=1;j<=maxj;j++){
                            double u=f[p][j][k-1].v[i];
                            for(int n=j;n<=N;n++)x[n-1]+=u*a[n-j];
                        }
                    }
                }
                op.product(X,Y);
                for(int n=1;n<=N;n++){
                    Block& v=f[p][n][k];
                    double er=error[n];
                    if(p<p0){
                        auto& next=f[p+1][n][k];
                        for(int i=0;i<h;i++)v.v[i]=(Y[i][n-1]-(p+1)*next.v[i])/n;
                        er+=(p+1)*(next.rad+VEC*next.mag);
                    }else{
                        for(int i=0;i<h;i++)v.v[i]=Y[i][n-1]/n;
                    }
                    v.norm(h);v.rad=cap(er/n+VEC*v.mag);
                }
            }
            Block sum;
            for(int n=N;n>=1;n--)sum.axpy(f[0][n][k],1.,h);
            sum.rad=cap(sum.rad+tail[0][k]);
            if(!inverse)f[0][0][k]=state[k];
            state[k].axpy(sum,inverse?-1:1,h);
            if(inverse)f[0][0][k]=state[k];
        }
        return true;
    }
    State middle(){
        State y=s.base;
        double t=0;
        while(t<1){
            double h=1;
            while(t+h>1)h*=.5;
            while(true){
                State v=y;
                if(!t){
                    B a=logpositive(h);
                    array<B,L> c={};
                    if(s.nd==3)c={-a,log3b-a,log7b-a};
                    else c={a+log2b,a-log2b};
                    Axis dir;dir.set(c,s.l);
                    v=s.exp(v,dir);
                }
                if(step(Segment(s,t,h),v)){y=v;break;}
                h*=.5;assert(h>1e-10);
            }
            assert((t+h)-t==h);t+=h;
        }
        return y;
    }
    State corner(const Region& c,State y){
        double t=1;
        while(t>0){
            if(t<=.5 && step(Segment(c,{},Point{t,t,t}),y,true)){
                B a=logpositive(t);
                array<B,L> z={};
                for(int i=0;i<s.l;i++)for(int j=0;j<s.nd;j++)z[i]+=a*c.shift[j][i];
                Axis dir;dir.set(z,s.l);
                return s.exp(y,dir);
            }
            double h=std::ldexp(1.,std::ilogb(t)-1);
            while(!step(Segment(c,Point{t,t,t},Point{-h,-h,-h}),y)){
                h*=.5;assert(h>1e-10);
            }
            assert(t-(t-h)==h);t-=h;
        }
        std::abort();
    }
};
struct Box{
    array<double,3> c{},h{1,1,1};
    int mask(int nd)const{
        int m=0;for(int i=0;i<nd;i++)if(!c[i])m|=1<<i;
        return m;
    }
    Point center()const{return {c[0],c[1],c[2]};}
    void split(int j,int bit){
        if(c[j]){h[j]*=.5;c[j]+=(bit?1:-1)*h[j];}
        else if(!bit)h[j]*=.5;
        else{c[j]=h[j]*.75;h[j]*=.25;}
    }
};
struct Move{
    const Region& c;
    Track& tr;
    void shift(Point p,int j,double from,double to,State& y)const{
        if(to==from)return;
        p[j]=from;
        Point h={};h[j]=to-from;
        assert(from+h[j].c==to && to-h[j].c==from);
        if(tr.step(Segment(c,p,h),y))return;
        double mid=(from+to)*.5;
        assert(mid!=from && mid!=to);
        shift(p,j,from,mid,y);shift(p,j,mid,to,y);
    }
    void go(const Box& b,int j,double to,State& y)const{
        if(b.c[j]){shift(b.center(),j,b.c[j],to,y);return;}
        if(!to){y=c.net.exp(y,c.slope(j,log2b));return;}
        double h=to;
        while(true){
            State u=c.net.exp(y,c.slope(j,logpositive(b.h[j])-logpositive(h)));
            Point a={};a[j]=h;
            if(tr.step(Segment(c,b.center(),a),u)){y=u;break;}
            h*=.5;assert(h>0x1p-55);
        }
        shift(b.center(),j,h,to,y);
    }
    State sub(Box& b,int j,int bit,State y)const{
        Box old=b;b.split(j,bit);
        go(old,j,b.c[j],y);
        return y;
    }
};
}
