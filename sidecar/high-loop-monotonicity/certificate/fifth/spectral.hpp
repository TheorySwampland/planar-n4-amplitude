#pragma once
#include "../bulk/ball.hpp"
#include <cfloat>
#include <cfenv>
#include <cstring>
#include <iomanip>
#include <numeric>
#include <utility>
#ifdef NDEBUG
#error Assertions required
#endif
namespace five {
using std::array;
using std::string;
using std::vector;
constexpr int W=8, H=60, L=9, S=H*L;
constexpr double MAT=0x1p-39, VEC=0x1p-48, GUARD=0x1p-36;
inline double cap(double s) {
    assert(s>=0 && std::isfinite(s));
    return s*(1+GUARD)+1e-130;
}
inline double length(const double* x,int n){
    double t=0;
    for(int i=0;i<n;i++)t+=x[i]*x[i];
    return cap(std::sqrt(t));
}
inline double input(std::istream& in) {
    uint64_t u=0;
    in>>u;
    assert(in);
    double t;
    std::memcpy(&t,&u,8);
    assert(std::isfinite(t));
    return t;
}
struct Block{
    // A point with a two-norm error. Components beyond the active width unused.
    double v[H]{};
    double rad=0,mag=0;
    void norm(int n){mag=length(v,n);}
    double size()const{return cap(rad+mag);}
    void axpy(const Block& b,double a,int n){
        for(int j=0;j<n;j++)v[j]+=a*b.v[j];
        rad=cap(rad+std::abs(a)*b.rad+VEC*(mag+std::abs(a)*b.mag));
        norm(n);
    }
};
using State=array<Block,W+1>;
struct Axis{
    // Input direction in the space of the logarithmic one-forms.
    double v[L]{};
    double rad=0,mag=0;
    void set(const array<B,L>& f,int n){
        double r[L]={};
        for(int i=0;i<n;i++){v[i]=f[i].c;r[i]=f[i].r;}
        rad=length(r,n);mag=length(v,n);
    }
    double size()const{return cap(rad+mag);}
};
struct Matrix{
    int n=0,m=0,s=0;
    vector<double> a;
    vector<vector<int>> nz;
    void load(std::istream&in,int n0,int m0,int l){
        n=n0;m=m0;s=l*m;
        a.resize(n*s);nz.resize(n);
        for(int j=0;j<s;j+=m)for(int i=0;i<n;i++)for(int k=0;k<m;k++){
            double x=input(in);
            assert(std::abs(x)<=1.00000001);
            a[i*s+j+k]=x;
            if(x)nz[i].push_back(j+k);
        }
    }
    // Columns are simultaneous Taylor coefficients.
    template<int N>
    void product(const double (&x)[S][N], double (&y)[H][N])const{
        for(int i=0;i<n;i++){
            auto& q=y[i];
            std::fill(q,q+N,0.);
            for(int j:nz[i]){
                double c=a[i*s+j];
                for(int h=0;h<N;h++)q[h]+=c*x[j][h];
            }
        }
    }
    Block apply(const Axis& dir,const Block& v,double factor=1.)const{
        double x[S];
        for(int j=0;j<s;j+=m)for(int h=0;h<m;h++)x[j+h]=dir.v[j/m]*v.v[h];
        Block y;
        for(int i=0;i<n;i++){
            double z=0;
            for(int j:nz[i])z+=a[i*s+j]*x[j];
            y.v[i]=z*factor;
        }
        y.norm(n);
        y.rad=cap(std::abs(factor)*(dir.size()*v.rad+dir.rad*v.mag+MAT*dir.mag*v.mag));
        return y;
    }
};
struct Row{
    int k,mask,drop;
    array<int,3> power{};
    Block q;
    B dot(const Block& x,int n)const{
        double v=0;
        for(int i=0;i<n;i++)v+=q.v[i]*x.v[i];
        return {v,cap(q.size()*x.rad+q.rad*x.mag+MAT*q.mag*x.mag)};
    }
};
struct Table{
    string id;
    vector<Row> rows;
};
struct Net{
    int D=0,l=0,nd=0,upper=0;
    int w[W+1]={};
    Matrix m[W+1];
    State base;
    vector<Table> tables;
    Net(string source) {
        std::ifstream in(source);
        in>>D>>l;nd=l==9?3:2;
        assert(in && ((l==9 && D==7)||(l==5 && D==8)));
        for(int k=0;k<=D;k++){in>>w[k];assert(w[k]>0 && w[k]<=H);}
        assert(w[0]==1 && w[D]==1);
        for(int k=0;k<=D;k++){
            auto& b=base[k];
            for(int j=0;j<w[k];j++)b.v[j]=input(in);
            b.norm(w[k]);b.rad=0x1p-48;
            if(k)m[k].load(in,w[k],w[k-1],l);
        }
        in>>upper;assert(upper>1 && upper<=32768);
        string id=nd==3?"0123":"012";
        do{
            string key;int n;
            in>>key>>n;
            assert(in && key==id && n>=1);
            tables.push_back(Table{key,{}});
            auto& a=tables.back().rows;
            while(n--){
                Row r;
                in>>r.k>>r.mask>>r.drop;
                for(int i=0;i<nd;i++)in>>r.power[i];
                assert(in && r.k>=0 && r.k<=D);
                for(int i=0;i<w[r.k];i++)r.q.v[i]=input(in);
                r.q.norm(w[r.k]);
                r.q.rad=cap(0x1p-45*r.q.mag+0x1p-85);
                a.push_back(r);
            }
            assert(a.front().k==D && a.front().mask==0);
        }while(std::next_permutation(id.begin(),id.end()));
        assert(!(in>>id));
    }
    State exp(const State& f,const Axis& dir)const{
        State s=f,p=f;
        for(int n=1;n<=D;n++){
            for(int k=D;k>=n;k--){
                p[k]=m[k].apply(dir,p[k-1],1./n);
                s[k].axpy(p[k],1.,w[k]);
            }
        }
        return s;
    }
};

// The primitive polynomials are positive, except that on the initial ray
// the pair denominators have a negative quadratic coefficient.
constexpr int K=13;
struct Region{
    const Net& net;
    string id;
    int count=0;
    vector<Mono> pol[K];
    Valuation pow[K]={};
    int op[L][K]={};  // d letter = op * dlog(primitive)
    int shift[3][L]={};
    Region(const Net&s,string name):net(s),id(name){
        if(s.nd==3){
            count=10;
            Chart chart(id);
            for(int k=0;k<count;k++){pol[k]=chart.poly[k];pow[k]=chart.power[k];}
            for(int i=0;i<3;i++){
                op[i][i]=-1;op[i][3+i]=1;
                op[3+i][3+(i+1)%3]=1;op[3+i][3+(i+2)%3]=1;op[3+i][9]=-1;
                op[6+i][9]=1;op[6+i][3+i]=-1;op[6+i][6+i]=-1;
            }
        }else{
            count=6;
            // t0,t1,t2,t1+t2,t0+t1,t0+t1+t2
            for(int j=0;j<3;j++){
                int p=id[j]-'0';
                Mono m{{j==0?0:1,j==2?1:0,0},1};
                pol[p].push_back(m);pol[5].push_back(m);
                if(p!=0)pol[3].push_back(m);
                if(p!=2)pol[4].push_back(m);
            }
            for(int k=0;k<count;k++){
                pow[k]=pol[k].front().v;
                for(auto& m:pol[k])for(int j=0;j<2;j++)m.v[j]-=pow[k][j];
                assert(pol[k].front().v==Valuation{});
            }
            op[0][3]=1;op[0][0]=-1;
            op[1][2]=1;op[1][4]=-1;
            op[2][5]=1;op[2][0]=-1;
            op[3][5]=1;op[3][4]=-1;
            op[4][5]=1;op[4][1]=1;op[4][0]=-1;op[4][4]=-1;
        }
        for(int d=0;d<s.nd;d++)for(int i=0;i<s.l;i++)for(int k=0;k<count;k++)
            shift[d][i]-=pow[k][d]*op[i][k];
    }
    Axis slope(int ax,B factor)const{
        array<B,L> v={};
        for(int i=0;i<net.l;i++)v[i]=factor*shift[ax][i];
        Axis t;t.set(v,net.l);return t;
    }
};
inline void startup(){
    static_assert(DBL_MANT_DIG==53 && FLT_EVAL_METHOD==0 && std::numeric_limits<double>::is_iec559);
    assert(fegetround()==FE_TONEAREST);
    feclearexcept(FE_ALL_EXCEPT);
}
inline void healthy(){assert(!fetestexcept(FE_OVERFLOW|FE_DIVBYZERO|FE_INVALID));}
}
