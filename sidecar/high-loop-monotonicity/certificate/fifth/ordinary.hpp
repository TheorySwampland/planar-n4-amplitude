#pragma once
#include "track.hpp"
namespace five {
// Multivariate Taylor expansion on the regular coordinates of a stratum.
// Order four permits radial remainder estimates using the exact low degrees.
constexpr int O=4, NREG=35;
struct Exponents {
    int n=1;
    array<int,3> v[NREG]={};
    int degree[NREG]={},times[NREG][NREG]={},shift[3][NREG]={};
    vector<std::pair<int,int>> parts[NREG];
    explicit Exponents(int mask) {
        for(int d=1;d<=O;d++)for(int x=0;x<=d;x++)for(int y=0;y<=d-x;y++){
            int z=d-x-y;
            if(((mask&1)&&x)||((mask&2)&&y)||((mask&4)&&z))continue;
            v[n]={x,y,z};degree[n++]=d;
        }
        auto index=[&](array<int,3> k){
            for(int i=0;i<n;i++)if(v[i]==k)return i;
            return -1;
        };
        for(int i=0;i<n;i++){
            for(int j=0;j<n;j++){
                auto k=v[i];
                for(int h=0;h<3;h++)k[h]+=v[j][h];
                times[i][j]=index(k);
                if(i && times[i][j]>=0)parts[times[i][j]].emplace_back(i,j);
            }
            for(int j=0;j<3;j++){
                auto k=v[i];k[j]++;
                shift[j][i]=index(k);
            }
        }
    }
};
inline const Exponents& monomials(int mask) {
    static Exponents v[8]={Exponents(0),Exponents(1),Exponents(2),Exponents(3),
                           Exponents(4),Exponents(5),Exponents(6),Exponents(7)};
    return v[mask];
}

struct Taylor{
    const Region& c;
    const Net& s;
    const Exponents *e=nullptr;
    Axis d[NREG];
    double b[O+2]={};
    State term[NREG];
    double tail[W+1]={};
    Taylor(const Region& a):c(a),s(a.net){}
    bool prepare(const Box& x,int mask){
        e=&monomials(mask|(s.nd==2?4:0));
        int n=e->n;
        std::fill(b,b+O+2,0.);
        if(n==1)return true;
        array<B,L> z[NREG]={};
        for(int k=0;k<c.count;k++){
            B p[NREG]={};B deg[7]={};
            for(auto m:c.pol[k]){
                B v[NREG]={B(m.mult)};
                Poly y;y.c[0]=m.mult;
                for(int i=0;i<s.nd;i++)for(int j=0;j<m.v[i];j++){
                    B h=x.c[i]?x.h[i]:0.;
                    y.factor(x.c[i],h);
                    for(int a=n-1;a>=0;a--){
                        int r=e->shift[i][a];
                        if(r>=0)v[r]+=v[a]*h;
                        v[a]=v[a]*x.c[i];
                    }
                }
                for(int j=0;j<=y.d;j++)deg[j]+=y.c[j];
                for(int a=0;a<n;a++)p[a]+=v[a];
            }
            B delta=p[0];
            for(int i=1;i<=6;i++)delta-=deg[i];
            if(!(delta.low()>.03*p[0].high()))return false;
            B lk[NREG]={},low[O+1]={};
            for(int a=1;a<n;a++){
                int degree=e->degree[a];
                B w=p[a]*degree;
                for(auto [i,j]:e->parts[a])if(j)w-=p[i]*lk[j];
                lk[a]=w/p[0];
                low[degree]+=lk[a].size();
                for(int t=0;t<s.l;t++)if(c.op[t][k])z[a][t]+=lk[a]*c.op[t][k];
            }
            B res=0;
            for(int j=1;j<=6;j++){
                if(j>O)res+=deg[j]*j;
                for(int h=std::max(1,O+1-j);h<=O;h++)res+=deg[j]*low[h];
            }
            double a[L]={};
            for(int i=0;i<s.l;i++)a[i]=c.op[i][k];
            b[O+1]+=length(a,s.l)*(res/delta).size();
        }
        for(int i=0;i<s.nd;i++)if(x.c[i]){
            B u=B(x.h[i])/x.c[i],v=u;
            int a=0;
            for(int k=1;k<=O;k++){
                a=e->shift[i][a];
                assert(a>=0);
                for(int t=0;t<s.l;t++)z[a][t]-=v*c.shift[i][t];
                v=-v*u;
            }
            b[O+1]+=c.slope(i,1.).size()*(v/(B(1)-u)).size();
        }
        for(int i=1;i<n;i++){
            d[i].set(z[i],s.l);b[e->degree[i]]+=d[i].size();
        }
        b[O+1]=cap(b[O+1]);
        for(int i=O;i>=1;i--)b[i]=cap(b[i]+b[i+1]);
        return true;
    }
    template<int NN>
    void compute(const State& v, State& u){
        static_assert(NN<=NREG-1);
        term[0]=u=v;
        std::fill(tail,tail+W+1,0.);
        if(e->n==1)return;
        assert(e->n-1==NN);
        // Local packed matrices avoid multiplying the inactive dimensions.
        double x[S][NN],y[H][NN];
        for(int k=1;k<=s.D;k++){
            int m=s.w[k-1];
            double er[NREG]={};
            double rem=b[1]*tail[k-1];
            for(int j=0;j<=NN;j++)rem+=b[O+1-e->degree[j]]*term[j][k-1].size();
            tail[k]=cap(rem/(O+1));
            for(int i=0;i<s.l*m;i++)std::fill(x[i],x[i]+NN,0.);
            for(int j=1;j<=NN;j++)for(auto [a,r]:e->parts[j]){
                auto& p=term[r][k-1];auto& dir=d[a];
                er[j]+=dir.size()*p.rad+(dir.rad+MAT*dir.mag)*p.mag;
                for(int i=0;i<s.l;i++)if(dir.v[i])for(int z=0;z<m;z++)
                    x[i*m+z][j-1]+=p.v[z]*dir.v[i];
            }
            s.m[k].product(x,y);
            double rad=tail[k];
            for(int j=1;j<=NN;j++){
                Block& a=term[j][k];
                int n=e->degree[j];
                for(int t=0;t<s.w[k];t++)a.v[t]=y[t][j-1]/n;
                a.norm(s.w[k]);a.rad=cap(er[j]/n+VEC*a.mag);
                rad+=a.size();
            }
            u[k].rad=cap(v[k].rad+rad);
        }
    }
    bool fill(const Box& box,int mask,const State& v, State& u){
        if(!prepare(box,mask))return false;
        switch(e->n){
            case 1:compute<1>(v,u);break;
            case 5:compute<4>(v,u);break;
            case 15:compute<14>(v,u);break;
            case 35:compute<34>(v,u);break;
            default:std::abort();
        }
        return true;
    }
    // Only low() is used. Even terms of positive sign need no lower allowance.
    B bound(const Row& r,double add=0)const{
        int k=r.k,h=s.w[k];
        B z=r.dot(term[0][k],h);
        double rad=r.q.size()*(tail[k]+add);
        for(int j=1;j<e->n;j++){
            B x=r.dot(term[j][k],h);
            auto& p=e->v[j];
            if((p[0]|p[1]|p[2])&1)rad+=x.size();
            else rad+=std::max(0.,-x.low());
        }
        z.widen(cap(rad));return z;
    }
};
}
