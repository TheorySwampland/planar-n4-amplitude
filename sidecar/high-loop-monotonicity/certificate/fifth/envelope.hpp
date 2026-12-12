#pragma once
#include "ordinary.hpp"
namespace five {
using Levels=array<double,W+1>;

struct Envelope{
    const Region& c;
    const Net& s;
    const Table& table;
    Taylor regular;
    Levels tail[8];
    explicit Envelope(const Region& chart,const Table& rows)
        :c(chart),s(c.net),table(rows),regular(c){}
    static constexpr int J=5;

    bool singular(const Box& box,const State& f,int mask){
        // Euler-derivative norms on a subset of the singular variables.
        Point center={},delta={};
        double z=0;
        array<B,L> r={};
        for(int j=0;j<s.nd;j++){
            if(mask&(1<<j)){
                delta[j]=box.h[j];
                if(!(s.nd==2 && c.id.back()=='1' && j==1))
                    z+=c.slope(j,1).size();
                for(int l=0;l<s.l;l++)r[l]+=c.shift[j][l];
            }else if(box.c[j])center[j]=B(box.c[j],box.h[j]);
        }
        z=cap(z);
        Axis w;w.set(r,s.l);
        double b[J+1]={};b[0]=w.size();
        for(int k=0;k<c.count;k++){
            Poly p;
            for(auto m:c.pol[k]){
                Poly a;a.c[0]=m.mult;
                for(int j=0;j<s.nd;j++)for(int h=0;h<m.v[j];h++)a.factor(center[j],delta[j]);
                p.add(a);
            }
            if(p.d==0)continue;
            if(p.c[0].low()<=0)return false;
            B beta=0,deriv=0,v[7]={};
            for(int n=1;n<=p.d;n++){
                v[n]=B(p.c[n].size())/p.c[0].low();
                beta+=v[n];deriv+=v[n]*n;
            }
            if(beta.high()>=.94)return false;
            B tot=deriv/(B(1)-beta),pref[J]={};
            double a[L]={};
            for(int i=0;i<s.l;i++)a[i]=c.op[i][k];
            double norm=length(a,s.l);
            for(int n=1;n<J;n++){
                pref[n]=v[n]*n;
                for(int h=1;h<n;h++)pref[n]+=v[h]*pref[n-h];
                tot-=pref[n];
                b[n]+=norm*pref[n].size();
            }
            b[J]+=norm*tot.size();
        }
        for(double& v:b)v=cap(v);
        constexpr int first[8]={0,1,1,2,1,2,2,3};
        auto& o=tail[mask];
        double y[W+1][J+1][W+1]={};
        y[0][0][0]=f[0].size();
        o[0]=0;
        for(int k=1;k<=s.D;k++){
            y[k][0][0]=f[k].size();
            for(int p=1;p<=k;p++)y[k][0][p]=cap(z*y[k-1][0][p-1]);
            double sum=0;
            for(int n=1;n<=J;n++)for(int p=k-1;p>=0;p--){
                double val=y[k][n][p+1];
                for(int j=0;j<=n;j++){
                    double v=b[j];
                    if(n==J)for(int i=j+1;i<=J;i++)v+=b[i];
                    val+=v*y[k-1][n-j][p];
                }
                y[k][n][p]=cap(val/n);
                if(n<first[mask])continue;
                double fac=1;
                if(p)for(int j=1;j<=p;j++)fac*=.375*p/j/(first[mask]==1?n:1);
                sum+=y[k][n][p]*fac;
            }
            o[k]=cap(sum);
        }
        return true;
    }
    double quality=0;
    B worst;
    int rank=0;
    int check(const Box& box,const State& v,bool debug=false){
        int mask=box.mask(s.nd);
        quality=1e50;
        State hu;
        if(!regular.fill(box,mask,v,hu))return -1;
        for(int i=mask;i;i=(i-1)&mask)if(!singular(box,hu,i))return -1;
        quality=0;
        // T=product(1+s_i). Evaluate its monomial powers only after cancellation.
        // In the bulk T=D^3/(r_1 r_2 r_3)^2, on the face T=S^2/(t0(t0+t1)).
        int l=s.nd==3?9:5;
        B unit[10]={};
        for(int j=0;j<=l;j++){
            if((s.nd==3 && j<6)||(s.nd==2 && j!=0 && j!=4 && j!=5))continue;
            for(auto term:c.pol[j]){
                B t=term.mult;
                for(int i=0;i<s.nd;i++)for(int k=0;k<term.v[i];k++)
                    t=t*(j==l?(box.c[i]?box.c[i]-box.h[i]:0.):box.c[i]+box.h[i]);
                unit[j]+=t;
            }
        }
        B u=unit[l]*unit[l];
        if(s.nd==3){
            B den=unit[6]*unit[7]*unit[8];
            u=u*unit[9]/(den*den);
        }else u=u/(unit[0]*unit[4]);
        for(int i=0;i<s.nd;i++){
            int v=s.nd==3?2*(c.pow[6][i]+c.pow[7][i]+c.pow[8][i])-3*c.pow[9][i]:
                          c.pow[0][i]+c.pow[4][i]-2*c.pow[5][i];
            assert(v>=0);
            for(int j=0;j<v;j++)u=u/(box.c[i]+box.h[i]);
        }
        double root=std::sqrt(std::max(1.,u.low()));
        B a=root*std::sqrt(root)*(1-0x1p-44);
        B floor=s.nd==3?B(5*0x1p-12)-a*0x1p-16:B(0x1p-5)-a*0x1p-10;
        bool good=true;
        for(auto& q:table.rows){
            if((q.mask&mask)!=q.mask || (q.drop && (q.drop&mask)==mask))continue;
            int f=mask^q.mask;
            double add=0;
            for(int j=f;j;j=(j-1)&f)add+=tail[j][q.k];
            B y=regular.bound(q,cap(add));
            if(!q.mask)y-=floor;
            if(!(y.low()>0))good=false;
            assert(std::isfinite(y.size()));
            double r=y.c>0?y.r/y.c:1.e10*(1-y.c+y.r);
            if(r>=quality){worst=y;quality=r;rank=q.k;}
            if(debug){
                std::cerr<<"power ";for(int t:q.power)std::cerr<<t;
                std::cerr<<" k="<<q.k<<" range "<<y<<" tail "<<q.q.size()*regular.tail[q.k]
                         <<" plus "<<q.q.size()*add<<'\n';
            }
        }
        return good;
    }
};
}
