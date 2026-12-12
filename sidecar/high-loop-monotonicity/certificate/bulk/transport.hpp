#pragma once
#include "ball.hpp"
struct Poly{
    std::array<B,7> c{};
    int d=0;
    void factor(B u,B v){
        if(!v.zero())d++;
        assert(d<=6);
        for(int k=d;k>=0;k--)c[k]=c[k]*u+(k?c[k-1]*v:B());
    }
    void add(Poly other){
        for(int k=0;k<=other.d;k++)c[k]+=other.c[k];
        d=std::max(d,other.d);
    }
};
struct Curve {
    Poly g[NF];
    int res[NF]={};
    bool initial=false;
    Curve(const Chart& chart,Point c,Point h) {
        for(int l=0;l<NF;l++){
            for(auto m:chart.poly[l]){
                Poly p;
                p.c[0]=m.mult;
                for(int j=0;j<3;j++)for(int i=0;i<m.v[j];i++)p.factor(c[j],h[j]);
                g[l].add(p);
            }
            for(int j=0;j<3;j++){
                int a=chart.power[l][j];
                if(c[j].zero()){if(!h[j].zero())res[l]+=a;}
                else if(!h[j].zero())for(int i=0;i<a;i++)g[l].factor(c[j],h[j]);
            }
        }
    }
    Curve(B a,B b):initial(true) {
        B f[3]={1,B(1)/3,B(1)/7};
        for(int i=0;i<3;i++){
            if(a.zero()){res[i]=1;g[i].c[0]=1;}
            else {g[i].c[0]=1;g[i].factor(a,b);}
            g[i+3].c[0]=1;
            g[i+3].factor(B(1)+a*f[i],b*f[i]);
            g[i+6].c[0]=-f[(i+1)%3]*f[(i+2)%3];
            for(int t=0;t<2;t++)g[i+6].factor(a,b);
            g[i+6].c[0]+=1;
        }
        g[9].c[0]=B(1)/21;
        for(int t=0;t<3;t++)g[9].factor(a,b);
        g[9].c[0]+=1;
    }
    int degree()const {int d=0;for(auto p:g)d=std::max(d,p.d);return d;}
    bool bounds(double r, double Bnd[NF])const{
        for(int l=0;l<NF;l++){
            B s=0,v=0;
            double power=1;
            for(int k=1;k<=g[l].d;k++){
                power*=r;
                B d=B(g[l].c[k].size())*power;
                s+=d;
                v+=d*k;
            }
            B diff=g[l].c[0]-s;
            if(diff.low()<=0 || diff.low()<.12*g[l].c[0].high())return false;
            Bnd[l]=(v/diff).size();
        }
        return true;
    }
    long op(const Edge& e,int l)const{
        if(initial && l>=3 && l<6)return e.m[l];
        return e.op[l];
    }
};
// Expand along a straight segment x(t)=c+h t. At t=0 use log(t)=0
// in the regularized value. At t=1 use the ordinary value.
struct Travel {
    const System& sys;
    int count=0;
    static constexpr int N=44;
    using Line=std::array<Vec,N+1>;
    using Levels=std::array<Line,NW+1>;
    Levels f={};
    Line temp={};
    Travel(const System& s):sys(s){}
    bool step(const Curve& path, Vec &state,bool inverse=false) {
        constexpr double rad=4;
        double a[NF];
        if(!path.bounds(rad,a))return false;
        count++;
        bool singular=false;
        for(auto v:path.res)if(v)singular=true;
        for(int n=0;n<=N;n++)f[0][n][0]=(n?B():state[0]);
        B norm[NW+1][NS]={};
        for(int k=1;k<=NW;k++){
            int pmax=singular?k:0;
            int p0=singular?k-1:0;
            int lo=sys.b[k],hi=sys.b[k+1],pre=sys.b[k-1];
            for(int p=0;p<=pmax;p++)for(int n=0;n<=N;n++)
                std::fill(f[p][n].begin()+lo,f[p][n].begin()+hi,B());
            for(auto &e:sys.edges[k]){
                long z=0;
                for(int l=0;l<NF;l++)z+=path.op(e,l)*path.res[l];
                if(z){
                    B v=B(z)/e.den;
                    for(int p=0;p<=p0;p++){
                        f[p+1][0][e.i]+=v*f[p][0][e.j]/(p+1);
                        for(int n=1;n<=N;n++)f[p][n][e.i]+=v*f[p][n][e.j];
                        norm[p][e.i]+=B(v.size())*norm[p][e.j];
                    }
                }
            }
            for(int l=0;l<NF;l++){
                if(!a[l])continue;
                auto &g=path.g[l];
                B scale=B(1)/g.c[0];
                for(int p=0;p<=p0;p++){
                    for(int n=1;n<=N;n++){
                        for(int j=pre;j<lo;j++){
                            B m=0;
                            for(int h=1;h<=std::min(n,g.d);h++)
                                m+=g.c[h]*(f[p][n-h][j]*h-temp[n-h][j]);
                            temp[n][j]=m*scale;
                        }
                    }
                    for(auto &e:sys.edges[k]){
                        long op=path.op(e,l);
                        if(op){
                            B c=B(op)/e.den;
                            for(int n=1;n<=N;n++)f[p][n][e.i]+=c*temp[n][e.j];
                            norm[p][e.i]+=B(c.size())*a[l]*(norm[p][e.j]+f[p][0][e.j].size());
                        }
                    }
                }
            }
            for(int p=p0;p>=0;p--){
                if(p<p0)for(int i=lo;i<hi;i++)norm[p][i]+=norm[p+1][i]*(p+1);
                for(int n=1;n<=N;n++)for(int i=lo;i<hi;i++)
                    f[p][n][i]=(f[p][n][i]-(p<p0?f[p+1][n][i]*(p+1):B()))/n;
            }
            for(int i=lo;i<hi;i++){
                B v=0;
                for(int n=N;n>0;n--)v+=f[0][n][i];
                v.widen((norm[0][i]*std::ldexp(1.,-2*(N+1))).size());
                if(inverse){f[0][0][i]=state[i]-v;state[i]=f[0][0][i];}
                else{f[0][0][i]=state[i];state[i]+=v;}
                assert(std::isfinite(state[i].size()));
            }
        }
        return true;
    }
    Vec middle(){
        // a,b,c = t*(1,1/3,1/7).
        Vec s=sys.origin;
        double t=0;
        while(t<1){
            double h=1;
            while(t+h>1)h/=2;
            while(true){
                Vec v=s;
                if(!t){
                    B n=-logpositive(h);
                    std::array<B,9> d={n,n+log3b,n+log7b};
                    v=sys.exp(v,d);
                }
                if(step(Curve(t,h),v)){s=v;break;}
                h/=2;assert(h>1e-9);
            }
            assert((t+h)-t==h);
            t+=h;
        }
        return s;
    }
    Vec corner(const Chart& chart,Vec s){
        // At (1,1,1) the projective variables are equal. All charts share the same value.
        double t=1;
        while(t>0){
            double h=t;
            if(t<=0.25 && step(Curve(chart,{},Point{t,t,t}),s,true)){
                std::array<B,9> d={};
                B shift=logpositive(t);
                for(int j=0;j<3;j++)for(int k=0;k<9;k++)
                    d[k]+=shift*chart.Z[j][k];
                return sys.exp(s,d);
            }
            h=std::ldexp(1.,std::ilogb(t)-1);
            while(!step(Curve(chart,Point{t,t,t},Point{-h,-h,-h}),s)){
                h/=2;assert(h>1e-10);
            }
            assert(t-(t-h)==h);
            t-=h;
        }
        std::abort();
    }
};
