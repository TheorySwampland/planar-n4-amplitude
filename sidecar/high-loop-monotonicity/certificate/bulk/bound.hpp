#pragma once
#include "regular.hpp"
struct LogRow{
    int d[3],mask,drop;
    std::vector<std::pair<int,B>> v;
};
struct Bounds{
    const System &s;
    const Chart &c;
    std::vector<LogRow> log;
    Bounds(const System&sys,const Chart&chart):s(sys),c(chart){
        std::ifstream in("log.txt");
        std::string id;
        int n;
        while(in>>id>>n){
            log.clear();
            while(n--){
                LogRow r;
                int k;
                in>>r.d[0]>>r.d[1]>>r.d[2]>>r.mask>>r.drop>>k;
                while(k--){
                    int i;long a,d;in>>i>>a>>d;
                    assert(in && i>=0 && i<NS && d>0 && d<(1L<<52) && std::abs(a)<(1L<<52));
                    r.v.emplace_back(i,B(a)/d);
                }
                log.push_back(r);
            }
            if(id==c.id)return;
        }
        std::abort();
    }
    static constexpr int K=4;
    // projected analytic Taylor coefficient norms, indexed by total
    // degree (bucket K means >=K) and total log degree, weighted by p!
    bool tail(const Box& box,const Vec&v,int mask,Abs& tail){
        Point center={},delta={};
        for(int j=0;j<3;j++){
            if(mask&(1<<j))delta[j]=box.h[j];
            else if(box.c[j])center[j]=B(box.c[j],box.h[j]);
        }
        double P[NF][K+1]={};
        for(int l=0;l<NF;l++){
            Poly p;
            for(auto m:c.poly[l]){
                Poly a;a.c[0]=m.mult;
                for(int j=0;j<3;j++)for(int z=0;z<m.v[j];z++)a.factor(center[j],delta[j]);
                p.add(a);
            }
            if(p.c[0].low()<=0)return false;
            B beta=0,deriv=0,vv[7]={};
            for(int n=1;n<=p.d;n++){
                vv[n]=B(p.c[n].size())/p.c[0].low();
                beta+=vv[n];
                deriv+=vv[n]*n;
            }
            if(beta.high()>=.94)return false;
            B total=deriv/(B(1)-beta);
            B pref[K]={};
            for(int n=1;n<K;n++){
                pref[n]=vv[n]*n;
                for(int h=1;h<n;h++)pref[n]+=pref[n-h]*vv[h];
                total-=pref[n];P[l][n]=pref[n].size();
            }
            P[l][K]=total.size();
        }
        constexpr int first[8]={0,1,1,2,1,2,2,3};
        double f[K+1][6][NS]={};
        f[0][0][0]=v[0].size();
        for(int k=1;k<=5;k++){
            for(int i=s.b[k];i<s.b[k+1];i++)f[0][0][i]=v[i].size();
            for(auto&e:s.edges[k]){
                int i=e.i,j=e.j;double w[K+1]={};
                long absZ=0,sumZ=0;
                for(int d=0;d<3;d++)if(mask&(1<<d)){
                    long z=0;
                    for(int p=0;p<9;p++)z+=c.Z[d][p]*e.m[p];
                    absZ+=std::abs(z);sumZ+=z;
                }
                for(int l=0;l<NF;l++)if(e.op[l])for(int n=1;n<=K;n++)
                    w[n]+=P[l][n]*std::abs(e.op[l]);
                for(int n=1;n<=K;n++)w[n]=up(w[n]/e.den+1e-280);
                w[0]=up(double(std::abs(sumZ))/e.den);
                double m0=up(double(absZ)/e.den);
                for(int p=0;p<k;p++){
                    f[0][p+1][i]+=f[0][p][j]*m0;
                    for(int n=1;n<=K;n++){
                        double sum=0;
                        for(int h=0;h<=n;h++){
                            double b=w[h];
                            if(n==K)for(int hh=h+1;hh<=K;hh++)b+=w[hh];
                            sum+=f[n-h][p][j]*b;
                        }
                        f[n][p][i]+=sum;
                    }
                }
            }
            for(int i=s.b[k];i<s.b[k+1];i++){
                for(int p=0;p<=k;p++)f[0][p][i]=f[0][p][i]*(1+0x1p-43)+1e-270;
                for(int n=1;n<=K;n++)for(int p=k-1;p>=0;p--){
                    auto&a=f[n][p][i];
                    a=(a+f[n][p+1][i])*((1.+0x1p-43)/n)+1e-270;
                    if(n>=first[mask])tail[i]+=a;
                }
                tail[i]=up(tail[i]*(1+0x1p-45));
            }
        }
        return true;
    }
    double score=0;
    B worst;
    int check(const Box& b,const Vec&v,bool debug=false){
        score=1e30;
        int mask=b.mask();
        B floor=c.id[0]=='0'?0.0625:0;
        if(c.id[0]=='3'){
            // In this sector s_i >= 1/(15 x_1^2).
            B h=B(b.c[0])+b.h[0];
            floor=B(-0x1p-23)/(h*h*h*h);
        }
        auto witness=[&](B x){
            assert(std::isfinite(x.size()));
            double q=x.c>0?x.r/x.c:1+std::min(1e5,-x.c/std::max(1e-10,x.r));
            if(q>=score){worst=x;score=q;}
            return x.low()>0;
        };
        Regular reg;Vec u=v;
        if(mask!=7){
            if(!reg.prepare(c,b))return -1;
            reg.compute(s,v,u);
        }
        if(!mask){score=0;return witness(u.back()-floor);}
        Abs tails[8]={};
        for(int m=mask;m;m=(m-1)&mask)
            if(!tail(b,u,m,tails[m]))return -1;
        bool ok=true;score=0;
        for(auto &r:log){
            if((r.mask&mask)!=r.mask || (r.drop && (r.drop&mask)==mask))continue;
            B x=0;
            int free=mask^r.mask;
            for(auto [j,d]:r.v){
                B t=u[j];
                for(int m=free;m;m=(m-1)&free)t.widen(tails[m][j]);
                x+=t*d;
            }
            if(!witness(x-(r.mask?0.:floor)))ok=false;
            if(debug)std::cerr<<r.d[0]<<r.d[1]<<r.d[2]<<" "<<x<<"\n";
        }
        return ok;
    }
};
