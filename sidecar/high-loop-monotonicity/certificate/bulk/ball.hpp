#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <limits>
#include <string>
#include <vector>

// All stored radii and nonnegative bounds are rounded out. Compile without
// fast-math or contractions. Inputs are dyadic or explicitly enclosed.
inline double up(double x) {
    if(x==0) return 0;
    return x*(1+0x1p-47)+1e-270;
}
inline double plus(double x,double y){return up(x+y);}
inline double times(double x,double y){
    return x && y ? up(x*y+1e-280) : 0;
}
struct B {
    double c,r;
    B(double m=0,double rad=0):c(m),r(rad) {}
    bool zero()const{return c==0 && r==0;}
    double size() const {return plus(std::abs(c),r);}
    double low() const {return c-(r*(1+0x1p-46)+size()*0x1p-50+1e-275);}
    double high() const {return c+(r*(1+0x1p-46)+size()*0x1p-50+1e-275);}
    B operator-()const{return B(-c,r);}
    B operator+(B b) const {
        if(b.zero())return *this;
        if(zero())return b;
        double v=c+b.c;
        return {v,up(r+b.r+std::abs(v)*0x1p-51+1e-280)};
    }
    B operator-(B b)const{return *this+(-b);}
    B operator*(B b)const{
        if(zero()||b.zero())return B();
        double v=c*b.c;
        return {v,up((std::abs(c)+r)*b.r+r*std::abs(b.c)+std::abs(v)*0x1p-51+1e-280)};
    }
    B operator/(B b)const{
        assert(std::abs(b.c)>b.r);
        if(zero())return B();
        double v=c/b.c;
        return {v,up((r+std::abs(v)*b.r+1e-280)/(std::abs(b.c)-b.r)+std::abs(v)*0x1p-50+1e-280)};
    }
    B& operator+=(B b){return *this=*this+b;}
    B& operator-=(B b){return *this=*this-b;}
    void widen(double w){if(w)r=plus(r,w);}
};
inline std::ostream& operator<<(std::ostream& os,B b){return os<<b.c<<" +/- "<<b.r;}
inline B logint(int n){
    assert(n>=1 && n<=8);
    B z=B(n-1)/B(n+1),s=z,r=0;
    for(int i=1;i<=150;i++){r+=s/(2*i-1);s=s*z*z;}
    r.widen(3*s.size());return r*2;
}
inline const B log2b=logint(2),log3b=logint(3),log7b=logint(7);
// The regularized diagonal endpoint need not be a power of two.
inline B logpositive(double x){
    assert(x>0 && x<=1 && x>=0x1p-60);
    int k=std::ilogb(x);
    double y=std::ldexp(x,-k);
    assert(y>=1 && y<2 && std::ldexp(y,k)==x);
    if(y==1)return log2b*k;
    B z=(B(y)-1)/(B(y)+1), a=z, r=0;
    for(int i=1;i<=40;i++){r+=a/(2*i-1);a=a*z*z;}
    r.widen(2*a.size());
    return r*2+log2b*k;
}
// Basel constant. Can use 3.14159265358979 < pi < 3.14159265358980.
inline const B zeta2b(1.6449340668482264,1e-14);
constexpr int NS=63, NW=5, NF=10;
using Vec=std::array<B,NS>;
using Abs=std::array<double,NS>;
struct Edge {
    int i=0,j=0;
    long den=1;
    std::array<long,9> m={};
    std::array<long,NF> op={};
};
struct System {
    int b[NW+2];
    std::vector<Edge> edges[NW+1];
    Vec origin;
    System(std::string path){
        std::ifstream in(path);
        for(auto& x:b)in>>x;
        assert(b[0]==0 && b[1]==1 && b[NW+1]==NS && b[NW]==NS-1);
        for(int k=1;k<=NW;k++){
            int n;in>>n;edges[k].resize(n);
            for(auto& e:edges[k]){
                in>>e.i>>e.j>>e.den;
                assert(e.i>=b[k] && e.i<b[k+1] && e.j>=b[k-1] && e.j<b[k]);
                for(auto& q:e.m){in>>q;assert(in && std::abs(q)<(1L<<52));}
                for(int i=0;i<3;i++){
                    e.op[i]=-e.m[i];
                    e.op[i+3]=e.m[i]+e.m[3+(i+1)%3]+e.m[3+(i+2)%3]-e.m[6+i];
                    e.op[i+6]=-e.m[6+i];
                    e.op[9]+=e.m[6+i]-e.m[3+i];
                }
                assert(e.den>0 && e.den < (1L<<52));
                for(auto x:e.op)assert(std::abs(x)<(1L<<52));
            }
        }
        for(int k=0;k<=NW;k++) for(int i=b[k];i<b[k+1];i++){
            long n,d;in>>n>>d;
            assert(in && d>0 && d<(1L<<52) && std::abs(n)<(1L<<52));
            origin[i]=B(n)/d;
            for(int j=0;j<k/2;j++)origin[i]=origin[i]*zeta2b;
        }
    }
    Vec exp(const Vec& f,const std::array<B,9>& s)const{
        Vec p=f,o=f;
        for(int n=1;n<=NW;n++){
            Vec q={};
            for(int k=n;k<=NW;k++)
                for(auto& e:edges[k]){
                    if(p[e.j].zero())continue;
                    B m=0;
                    for(int i=0;i<9;i++)if(e.m[i]&&!s[i].zero())m+=s[i]*e.m[i];
                    q[e.i]+=m*p[e.j]/e.den/n;
                }
            for(int i=b[n];i<NS;i++)o[i]+=q[i];
            p=q;
        }
        return o;
    }
};
using Point=std::array<B,3>;
using Valuation=std::array<int,3>;
struct Mono{
    Valuation v{};
    int mult=0;
};
struct Chart{
    std::string id;
    std::vector<Mono> poly[NF];
    Valuation power[NF];
    std::array<int,9> Z[3]={}; // coefficient of -log x_j
    explicit Chart(std::string s):id(s){
        assert(s.size()==4);
        int p[3][4]={{0,2,1,1},{0,0,1,1},{0,0,0,1}};
        for(int i=0;i<3;i++)for(int k=0;k<4;k++){
            int j=s[k]-'0';Valuation v={k>0,k>1,k>2};
            int a=p[i][j],b=2-a,c=2-p[(i+1)%3][j]-p[(i+2)%3][j];
            if(a)poly[i].push_back({v,a});
            if(b)poly[i+3].push_back({v,b});
            if(c)poly[i+6].push_back({v,c});
        }
        for(int m:{0,8})for(auto a:poly[m])for(auto b:poly[m==0?1:5])
            poly[9].push_back({{a.v[0]+b.v[0],a.v[1]+b.v[1],a.v[2]+b.v[2]},a.mult*b.mult});
        for(int j=0;j<NF;j++){
            for(int k=0;k<3;k++){
                int &p=power[j][k];p=3;
                for(auto a:poly[j])p=std::min(p,a.v[k]);
                for(auto& a:poly[j])a.v[k]-=p;
            }
            bool ok=false;for(auto a:poly[j])if(a.v==Valuation{})ok=true;
            assert(ok);
        }
        for(int k=0;k<3;k++)for(int i=0;i<3;i++){
            Z[k][i]=power[i][k]-power[i+3][k];
            Z[k][3+i]=power[9][k]-power[3+(i+1)%3][k]-power[3+(i+2)%3][k];
            Z[k][6+i]=power[i+3][k]+power[i+6][k]-power[9][k];
        }
    }
    std::array<B,9> shift(int j,B t)const {
        std::array<B,9> a;
        for(int i=0;i<9;i++)a[i]=t*Z[j][i];
        return a;
    }
};
