#include "bound.hpp"
#include <iomanip>
#include <cfenv>
#include <cfloat>
#include <ctime>
#ifdef NDEBUG
#error "Assertions are part of the certificate"
#endif
using namespace std;
struct Tree{
    Bounds a;
    Movers m;
    int limit;
    int calls=0,good[8]={},depth=0,failed=0;
    bool verbose=false;
    Tree(const System&s,const Chart&c,int cap):a(s,c),m(s,c),limit(cap){}
    double cost(const Box&b,int ax){
        double r=b.c[ax]?b.h[ax]/(b.c[ax]?b.c[ax]:1.):b.h[ax]*2;
        return r;
    }
    void print(const Box&b, const Vec&v,int d){
        cout<<setprecision(4)<<calls<<" "<<d<<" "<<b.mask();
        for(int i=0;i<3;i++)cout<<" ["<<b.c[i]<<","<<b.h[i]<<"]";
        cout<<" f="<<v.back()<<" q="<<a.score<<" w="<<a.worst<<endl;
    }
    bool visit(const Box &b,const Vec&v,int d=0){
        calls++;depth=max(depth,d);
        int r=a.check(b,v);
        assert(!fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO));
        if(r==1){good[b.mask()]++;return true;}
        if(d>=45 || (calls>limit && limit>0)){
            print(b,v,d);
            if(d>=45)a.check(b,v,true);
            failed++;return false;
        }
        if(verbose && (calls<50 || calls%500==0))print(b,v,d);
        int j=-1;
        double best=1.e90;
        for(int i=0;i<3;i++){
            Box t=b;
            Vec g=v;
            if(!b.c[i])g=m.child(t,i,0,v);
            else t.h[i]/=2;
            a.check(t,g);
            double q=a.score/(1.+1e-5*cost(b,i));
            if(q<best){best=q;j=i;}
        }
        assert(j>=0);
        for(int k=0;k<2;k++){
            Box t=b;
            Vec g=m.child(t,j,k,v);
            if(!visit(t,g,d+1))return false;
        }
        return true;
    }
};
int main(int argc,char**argv){
    static_assert(FLT_EVAL_METHOD==0 && numeric_limits<double>::is_iec559 && DBL_MANT_DIG==53);
    assert(fegetround()==FE_TONEAREST);
    feclearexcept(FE_ALL_EXCEPT);
    System s("system.txt");Travel tr(s);
    Vec mid=tr.middle();
    assert(!fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO));
    string id="0123";
    int charts=0;
    bool success=true;
    do {
        if(argc>1 && id!=argv[1] && string(argv[1])!="all")continue;
        charts++;
        Chart c(id);
        Tree t(s,c,argc>2?atoi(argv[2]):80000);
        t.verbose=argc>3;

        Vec corner=tr.corner(c,mid);
        assert(!fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO));
        bool ok=t.visit(Box(),corner);
        assert(!fetestexcept(FE_OVERFLOW|FE_INVALID|FE_DIVBYZERO));
        cout<<id<<" "<<(ok?"ok":"FAIL")<<" calls "<<t.calls<<" depth "<<t.depth<<" steps "<<t.m.tr.count<<" leaves";
        for(auto k:t.good)cout<<" "<<k;
        cout<<endl;
        success=success && ok;
    }while(next_permutation(id.begin(),id.end()));
    return charts==24 && success?0:1;
}
