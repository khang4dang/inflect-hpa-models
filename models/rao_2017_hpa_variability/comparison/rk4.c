// Local independent replay of the seven upstream HPA states. Light is exogenous.
// SIMD lanes are independent individuals with identical event clocks.
#include <math.h>
#include <stddef.h>
typedef double V __attribute__((vector_size(64)));
typedef struct {V x[7];} State;
static inline State plus(State u,State v,double h){
 for(int j=0;j<7;j++)u.x[j]+=h*v.x[j];return u;
}
static inline State rhs(State u,V K1,V K2,V k3,const double *p,double drive,double clear,double frac){
 V h=u.x[0],a=u.x[1],c=u.x[2],m=u.x[3],g=u.x[4],b=u.x[5],n=u.x[6];
 V binding=p[17]*g*c, returned=p[15]*p[16]*n;
 State du={{p[0]*drive*K1/(K1+n)-p[2]*clear*h/(p[3]+h),
 p[4]*K2*h/(K2+n)-p[5]*a/(p[6]+a),k3*a-p[8]*c/(p[9]+c),
 p[11]*p[12]/(p[12]+n)-p[13]*m,
 p[14]*m+returned-binding-p[18]*g,
 binding-p[19]*b,p[19]*b-frac*p[16]*n}};
 return du;
}
// out stores regularly sampled state and integrated corticosterone.
void solve(int count,int steps,int sph,int skip,int every,const double *p,const double *theta,
 const double *initial,const double *clr,const double *drive,double frac,double *out){
 double dt=1./sph;
 int width=1+(steps-skip)/every;
 #pragma omp parallel for schedule(static)
 for(int row=0;row<count;row+=8){
  V k1,k2,k3,auc={0};
  State u;
  for(int lane=0;lane<8;lane++){
   int i=(row+lane<count)?row+lane:row;
   k1[lane]=theta[3*i];k2[lane]=theta[3*i+1];k3[lane]=theta[3*i+2];
   for(int j=0;j<7;j++)u.x[j][lane]=initial[i*7+j];
  }
  int next=skip,sample=0;
  for(int i=0;i<=steps;i++){
   if(i==next){
    for(int lane=0;lane<8&&row+lane<count;lane++){
     double *q=out+((row+lane)*width+sample)*8;
     for(int j=0;j<7;j++)q[j]=u.x[j][lane];q[7]=auc[lane];
    }
    sample++;next+=every;
   }
   if(i==steps)break;
   State a=rhs(u,k1,k2,k3,p,drive[2*i],clr[2*i],frac);
   State v=plus(u,a,.5*dt);
   State b=rhs(v,k1,k2,k3,p,drive[2*i+1],clr[2*i+1],frac);
   State w=plus(u,b,.5*dt);
   State c=rhs(w,k1,k2,k3,p,drive[2*i+1],clr[2*i+1],frac);
   State z=plus(u,c,dt);
   State d=rhs(z,k1,k2,k3,p,drive[2*i+2],clr[2*i+2],frac);
   auc+=(dt/6.)*(u.x[2]+2.*(v.x[2]+w.x[2])+z.x[2]);
   for(int j=0;j<7;j++)u.x[j]+=(dt/6.)*(a.x[j]+2.*(b.x[j]+c.x[j])+d.x[j]);
  }
 }
}
