#pragma once
#include "transport.hpp"
struct Box {
    // center=0 denotes a face with the coordinate's log anchored at its upper bound.
    std::array<double,3> c{},h{1,1,1};
    int mask()const {return (!c[0])+2*(!c[1])+4*(!c[2]);}
    void split(int axis,int bit){
        if(c[axis]){h[axis]/=2;c[axis]+=(bit?1:-1)*h[axis];}
        else if(!bit)h[axis]/=2;
        else{c[axis]=.75*h[axis];h[axis]/=4;}
    }
};
inline Point point(const Box& x){return {x.c[0],x.c[1],x.c[2]};}
struct Movers{
    const System &sys;
    const Chart& chart;
    Travel tr;
    Movers(const System&s,const Chart&c):sys(s),chart(c),tr(s){}
    void mov(const Box&b,int ax,double from,double to,Vec&v){
        if(from==to)return;
        auto p=point(b);
        p[ax]=from;
        Point h={};h[ax]=to-from;
        assert(to-from==-(from-to) && from+(to-from)==to && to-(to-from)==from);
        if(!from){
            // Starting regularized constant is at log coordinate b.h[ax].
            // Choose the first step as b.h/2^m, or 3 b.h/4 when allowed.
            double step=to;
            int halve=0;
            while(true){
                B scale=logpositive(b.h[ax])-logpositive(step);
                Vec tmp=sys.exp(v,chart.shift(ax,scale));
                if(tr.step(Curve(chart,p,h),tmp)){v=tmp;break;}
                step/=2;h[ax]=step;halve++;
                assert(halve<30);
            }
            mov(b,ax,step,to,v);
            return;
        }
        if(tr.step(Curve(chart,p,h),v))return;
        double mid=(from+to)*.5;
        assert(from!=mid && to!=mid);
        mov(b,ax,from,mid,v);
        mov(b,ax,mid,to,v);
    }
    Vec child(Box& b,int ax,int bit,const Vec&v){
        Box old=b;
        b.split(ax,bit);
        if(!b.c[ax])return sys.exp(v,chart.shift(ax,log2b));
        Vec s=v;
        mov(old,ax,old.c[ax],b.c[ax],s);return s;
    }
};

// A regular cell on the stratum where coordinates of mask S are zero.
// Bound its state variation in the remaining coordinates by the Taylor
// coefficients of total degrees 1, 2 and a majorant for the rest.
struct Regular {
    // polynomial positions 0, x,y,z, xx,xy,xz,yy,yz,zz
    static constexpr int diag[3][3]={{4,5,6},{5,7,8},{6,8,9}};
    struct LogExpansion {B p[10]={}; double tail=0;};
    LogExpansion a[NF];
    bool prepare(const Chart& chart,const Box& b){
        for(int l=0;l<NF;l++){
            B p[10]={};
            B val[7]={};
            for(auto &m:chart.poly[l]){
                B v[10]={B(m.mult)};
                Poly y;y.c[0]=m.mult;
                for(int j=0;j<3;j++)for(int z=0;z<m.v[j];z++){
                    B c=b.c[j],h=b.c[j]?b.h[j]:0.;
                    y.factor(c,h);
                    for(int k=4;k<10;k++)v[k]=v[k]*c;
                    for(int k=0;k<3;k++)v[diag[j][k]]+=v[1+k]*h;
                    for(int k=1;k<=3;k++)v[k]=v[k]*c;
                    v[1+j]+=v[0]*h;v[0]=v[0]*c;
                }
                for(int k=0;k<=y.d;k++)val[k]+=y.c[k];
                for(int k=0;k<10;k++)p[k]+=v[k];
            }
            B beta=0,deriv=0;
            for(int k=1;k<7;k++){val[k]=val[k]/p[0];beta+=val[k];deriv+=val[k]*k;}
            if(beta.high()>=.95)return false;
            for(int k=1;k<=3;k++)a[l].p[k]=p[k]/p[0];
            for(int k=4;k<=9;k++)a[l].p[k]=p[k]*2/p[0];
            for(int i=0;i<3;i++)for(int j=0;j<3;j++)a[l].p[diag[i][j]]-=a[l].p[i+1]*a[l].p[j+1];
            // Absolute majorant of the Euler derivative of log(P/P0).
            a[l].tail=(deriv/(B(1)-beta)-val[1]-val[2]*2-val[1]*val[1]).size();
            for(int j=0;j<3;j++){
                if(!b.c[j] || !chart.power[l][j])continue;
                B s=B(b.h[j])/b.c[j];
                int pwr=chart.power[l][j];
                a[l].p[j+1]+=s*pwr;
                a[l].p[diag[j][j]]-=s*s*pwr;
                a[l].tail=plus(a[l].tail,(s*s*s*pwr/(B(1)-s)).size());
            }
        }
        return true;
    }
    double lev[3][NS]={};
    Vec term[10]={};
    void compute(const System&sys,const Vec&v,Vec&out){
        out=v;
        for(int k=1;k<=NW;k++){
            for(auto&e:sys.edges[k]){
                B z[10]={};double tail=0;
                for(int l=0;l<NF;l++){
                    if(!e.op[l])continue;
                    B c=B(e.op[l])/e.den;
                    for(int j=1;j<=9;j++)z[j]+=a[l].p[j]*c;
                    tail=plus(tail,times(a[l].tail,c.size()));
                }
                double e1=0,e2=0;
                int i=e.i,j=e.j;
                for(int r=1;r<=3;r++){
                    term[r][i]+=z[r]*v[j];e1+=z[r].size();
                    for(int h=1;h<=3;h++)term[diag[r-1][h-1]][i]+=z[r]*term[h][j];
                }
                for(int r=4;r<10;r++){term[r][i]+=z[r]*v[j];e2+=z[r].size();}
                lev[2][i]=plus(lev[2][i],up((tail*v[j].size()+(e2+tail)*lev[0][j]+
                    (e1+e2+tail)*(lev[1][j]+lev[2][j]))/3+1e-280));
            }
            for(int i=sys.b[k];i<sys.b[k+1];i++){
                for(int r=1;r<=3;r++)lev[0][i]+=term[r][i].size();
                for(int r=4;r<10;r++){
                    term[r][i]=term[r][i]*.5;
                    lev[1][i]+=term[r][i].size();
                }
                lev[0][i]=up(lev[0][i]);lev[1][i]=up(lev[1][i]);
                out[i].widen(up(lev[0][i]+lev[1][i]+lev[2][i]));
            }
        }
    }
};
