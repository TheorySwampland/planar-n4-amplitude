#include "envelope.hpp"
#include <memory>
using namespace std;
using namespace five;

struct Tree {
    const Net& s;
    const Region& c;
    Move move;
    Envelope bound;
    bool generate;
    string plan;
    size_t pos=0;
    int deep=0;
    int leaves[8]={};
    double worst=0;
    Tree(const Region& r,const Table& t,Track& tr,bool build)
        :s(r.net),c(r),move{r,tr},bound(r,t),generate(build){}

    // Used only when generating a partition. All sign tests are performed
    // by bound.check on the full boxes, also in the default replay mode.
    int choose(const Box& b,const State& v,int ok) {
        double best=1e100;
        int ax=-1;
        int mask=b.mask(s.nd);
        bool need=mask && ok==0 && bound.worst.c<=0;
        for(int i=0;i<s.nd;i++){
            // In chart 1302 only the first scale carries outer logarithms.
            if(c.id=="1302" && need && !b.c[0] && i!=0)continue;
            if(b.c[i] && (need || (mask && b.h[i]*32<=b.c[i])))continue;
            Box t=b;
            State u=v;
            if(!b.c[i])u=move.sub(t,i,0,v);
            else t.h[i]*=.5;
            bound.check(t,u);
            double r=bound.quality/(1+1.e-6*(b.c[i]?b.h[i]/b.c[i]:b.h[i]*2));
            if(r<best){best=r;ax=i;}
        }
        assert(ax>=0);
        return ax;
    }
    void run(const Box& b,const State& v,int h=0) {
        deep=max(h,deep);
        assert(h<=47);
        int ax=-1;
        if(generate){
            int ok=bound.check(b,v);
            if(ok!=1)ax=choose(b,v,ok);
            plan.push_back(char('1'+ax));
        }else{
            assert(pos<plan.size());
            ax=plan[pos++]-'1';
            assert(-1<=ax && ax<s.nd);
            if(ax<0)assert(bound.check(b,v)==1);
        }
        if(ax<0){
            leaves[b.mask(s.nd)]++;
            worst=max(worst,bound.quality);
            return;
        }
        assert(h<47);
        for(int bit=0;bit<2;bit++){
            Box t=b;
            State y=move.sub(t,ax,bit,v);
            run(t,y,h+1);
        }
    }
};

int main(int argc,char** argv) {
    startup();
    assert(argc==2 || (argc==3 && string(argv[2])=="--build"));
    bool build=argc==3;
    string name=argv[1];
    assert(name=="face" || name=="bulk");
    Net s(name+".dat");
    assert((name=="face" && s.upper==465) || (name=="bulk" && s.upper==5351));
    ifstream in;
    if(!build){in.open(name+".tree");assert(in);}
    auto tr=make_unique<Track>(s);
    auto middle=tr->middle();
    int count=0;
    for(auto& t:s.tables){
        count++;
        Region c(s,t.id);
        auto f=tr->corner(c,middle);
        auto tree=make_unique<Tree>(c,t,*tr,build);
        if(!build){
            string id;size_t n;
            in>>id>>n;
            assert(in && id==t.id && n>0 && n<2000000);
            tree->plan.resize(n);
            for(char& ch:tree->plan)in>>ch;
            assert(in);
        }
        State v=f;
        Box anchor;
        for(int i=0;i<s.nd;i++){
            tree->move.go(anchor,i,1,v);
            anchor.c[i]=1;anchor.h[i]=0;
        }
        double check=0;
        for(int k=0;k<=s.D;k++){
            v[k].axpy(middle[k],-1,s.w[k]);
            assert(v[k].mag<=v[k].rad && v[k].size()<.01);
            check=max(check,v[k].size());
        }
        tr->steps=0;
        tree->run(Box(),f);
        healthy();
        assert(build || tree->pos==tree->plan.size());
        int n=accumulate(begin(tree->leaves),end(tree->leaves),0);
        assert(size_t(2*n-1)==tree->plan.size());
        if(build){
            cout<<t.id<<" "<<tree->plan.size()<<"\n";
            for(size_t i=0;i<tree->plan.size();i+=80)cout<<tree->plan.substr(i,80)<<"\n";
            cout<<flush;
        }
        auto& out=build?cerr:cout;
        out<<setprecision(9)<<t.id<<" ok "<<n<<" depth "<<tree->deep
           <<" steps "<<tr->steps<<" mask";
        for(int j=0;j<1<<s.nd;j++)out<<" "<<tree->leaves[j];
        out<<" ratio "<<tree->worst<<" return "<<check<<endl;
    }
    if(!build){string extra;assert(!(in>>extra));}
    assert(count==(s.nd==2?6:24));
}
