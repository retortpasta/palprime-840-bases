#include <iostream>
#include <cstdint>
#include <array>
#include <cmath>
using U=uint64_t;
int main(){constexpr U p=1042014855584102401ULL; U bmax=sqrtl(p);while((bmax+1)*(bmax+1)<=p)++bmax;while(bmax*bmax>p)--bmax;std::array<int,128> tally={}; for(U b=2;b<=bmax;++b){U q=p/b, d=p-q*b; if(d==0) continue; if(q<b*b){ if(q/b!=d)continue;tally[3]++;std::cout<<b<<"\n"; }else{std::array<U,64> a;int n=0; for(U t=p;t;t/=b) a[n++]=t%b; bool ok=true; for(int i=0;i<n/2;++i)if(a[i]!=a[n-1-i]){ok=false;break;}if(ok){++tally[n];std::cout<<b<<"\n";}}}for(int n=0;n<128;++n)if(tally[n])std::cerr<<n<<" "<<tally[n]<<"\n";}
