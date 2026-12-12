// Independently test the scale changes by returning along coordinate axes.
#include "regular.hpp"
#include <iomanip>
using namespace std;
int main(){
    System s("system.txt");
    Travel tr(s);
    Vec mid=tr.middle();
    string id="0123";
    double worst=0;
    int charts=0;
    do{
        Chart c(id);
        Movers m(s,c);
        Vec v=tr.corner(c,mid);
        Box b;
        for(int i=0;i<3;i++){
            m.mov(b,i,0,1,v);
            b.c[i]=1;
            b.h[i]=0;
        }
        charts++;
        for(int j=0;j<NS;j++){
            B x=v[j]-mid[j];
            assert(x.low()<=0 && x.high()>=0 && x.size()<.01);
            worst=max(worst,x.size());
        }
    }while(next_permutation(id.begin(),id.end()));
    cout<<setprecision(12)<<"middle "<<mid.back()<<" charts "<<charts
        <<" max discrepancy bound "<<worst<<endl;
}
