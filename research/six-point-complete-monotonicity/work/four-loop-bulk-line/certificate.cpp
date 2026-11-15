// Streamed rigorous finite complement for c_(1,1,n) of physical E4.
#include <flint/arb.h>
#include <flint/flint.h>
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

struct Balls {
    arb_ptr p; slong n;
    explicit Balls(slong count):p(_arb_vec_init(count)),n(count){}
    ~Balls(){_arb_vec_clear(p,n);}
    arb_ptr operator[](slong i){return p+i;}
};
std::string show(arb_srcptr value){
    char* s=arb_get_str(value,25,0);std::string out(s);flint_free(s);return out;
}
void term(std::istream& in,arb_ptr value,Balls& zeta,slong precision){
    slong numerator;ulong denominator;int powers[4];
    in>>numerator>>denominator;
    for(auto& power:powers)in>>power;
    arb_set_si(value,numerator);
    for(int k=0;k<4;k++)for(int j=0;j<powers[k];j++)arb_mul(value,value,zeta[k],precision);
    arb_div_ui(value,value,denominator,precision);
}
int main(int argc,char**argv){
    try{
        if(argc!=5)throw std::runtime_error("Usage: certificate <data> <last-n> <bits> <output-prefix>");
        std::ifstream in(argv[1]);if(!in)throw std::runtime_error("Missing data file");
        const int last=std::stoi(argv[2]);const slong precision=std::stol(argv[3]);
        if(last<1||precision<64)throw std::runtime_error("Invalid range or precision");
        const std::string prefix=argv[4];
        int size;in>>size;
        std::vector<int>head(size),tail(size);
        for(int i=1;i<size;i++){
            in>>head[i]>>tail[i];
            if(head[i]<0||head[i]>1||tail[i]<0||tail[i]>=i)throw std::runtime_error("Invalid word order");
        }
        int count;in>>count;
        std::vector<int>power(count),word(count);
        Balls zeta(4),scalar(count),temporary(3),reference(1);
        const int weights[4]={2,3,5,7};
        for(int k=0;k<4;k++)arb_zeta_ui(zeta[k],weights[k],precision);
        for(int i=0;i<count;i++){
            int terms;in>>power[i]>>word[i]>>terms;
            if(power[i]<0||power[i]>2||word[i]<0||word[i]>=size)throw std::runtime_error("Invalid term");
            for(int k=0;k<terms;k++){
                term(in,temporary[0],zeta,precision);
                arb_add(scalar[i],scalar[i],temporary[0],precision);
            }
        }
        int terms;in>>terms;
        for(int k=0;k<terms;k++){
            term(in,temporary[0],zeta,precision);
            arb_add(reference[0],reference[0],temporary[0],precision);
        }
        if(!in)throw std::runtime_error("Malformed exact input");
        Balls coefficient(3*size),sum(size),value(1),minimum(1);
        arb_one(coefficient[0]);arb_one(sum[0]);
        std::ofstream output(prefix+"-coefficient.jsonl");
        if(!output)throw std::runtime_error("Cannot open output");
        int positive=0,negative=0,uncertain=0,minimum_n=-1;
        slong minimum_accuracy=std::numeric_limits<slong>::max();
        bool reference_overlap=false;
        auto start=std::chrono::steady_clock::now();
        for(int m=1;m<=last+2;m++){
            const int slot=m%3;
            _arb_vec_zero(coefficient[slot*size],size);
            for(int i=1;i<size;i++)
                arb_div_ui(coefficient[slot*size+i],head[i]==0?coefficient[slot*size+tail[i]]:sum[tail[i]],m,precision);
            if(m>=3){
                const int n=m-2;arb_zero(value[0]);
                for(int i=0;i<count;i++)
                    arb_addmul(value[0],scalar[i],coefficient[((m-power[i])%3)*size+word[i]],precision);
                if(n==1){
                    reference_overlap=arb_overlaps(value[0],reference[0]);
                    if(!reference_overlap)throw std::runtime_error("c111 exact reference mismatch");
                }
                bool pos=arb_is_positive(value[0]),neg=arb_is_negative(value[0]);
                positive+=pos;negative+=neg;uncertain+=!pos&&!neg;
                minimum_accuracy=std::min(minimum_accuracy,arb_rel_accuracy_bits(value[0]));
                arb_get_lbound_arf(arb_midref(temporary[0]),value[0],precision);
                arb_get_lbound_arf(arb_midref(temporary[1]),minimum[0],precision);
                if(minimum_n<0||arf_cmp(arb_midref(temporary[0]),arb_midref(temporary[1]))<0){
                    minimum_n=n;arb_set(minimum[0],value[0]);
                }
                output<<"{\"n\":"<<n<<",\"ball\":\""<<show(value[0])<<"\",\"positive\":"<<(pos?"true":"false")<<"}\n";
                if(n%10000==0||n==last){
                    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
                    std::cerr<<"n="<<n<<" positive="<<positive<<" negative="<<negative<<" uncertain="<<uncertain<<" seconds="<<seconds<<std::endl;
                }
            }
            for(int i=0;i<size;i++)arb_add(sum[i],sum[i],coefficient[slot*size+i],precision);
        }
        const double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::ofstream summary(prefix+".json");
        summary<<"{\n  \"target\": \"c_(1,1,n) of physical E4\",\n  \"first_n\": 1,\n  \"last_n\": "<<last
               <<",\n  \"count\": "<<last<<",\n  \"positive\": "<<positive<<",\n  \"negative\": "<<negative
               <<",\n  \"uncertain\": "<<uncertain<<",\n  \"precision_bits\": "<<precision
               <<",\n  \"flint_version\": \""<<FLINT_VERSION<<"\",\n  \"word_states\": "<<size
               <<",\n  \"minimum_n\": "<<minimum_n<<",\n  \"minimum_ball\": \""<<show(minimum[0])
               <<"\",\n  \"minimum_relative_accuracy_bits\": "<<minimum_accuracy
               <<",\n  \"c111_reference_overlap\": "<<(reference_overlap?"true":"false")
               <<",\n  \"seconds\": "<<seconds<<"\n}\n";
        std::cout<<"Checked "<<last<<" coefficients in "<<seconds<<" seconds; "<<positive<<" positive"<<std::endl;
        return negative||uncertain||!reference_overlap?2:0;
    }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 1;}
}
