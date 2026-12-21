"""Rao 2018. Reconstruct the archived diurnal core and test alternative pulse sites."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from pathlib import Path

def step(y,t,dt):
    def rhs(u,y):
        c,a,f,m,g,b,n,q,r,s,v,L,j,k,l,h,A=y
        on=float(6 <= (u%24) < 18)
        return [
          .9*.3819258416340674*1.242619268991786/(1.2*1.242619268991786+n)
          -.34916011565704164*c/(1+L)/(4.3875119800207045+c),
          .95*.4561193283381277*4.766193324758386*c/(4.766193324758386+n)
          -1.0014944511645296*a/(.8487514793456011+a),
          1.2*.4641607166584592*a-.7244995811445261*f/(.1807432851289637+f),
          2.9*26.2/(26.2+n)-.112403101*m,
          1.19876124*m+.49*.57*n-.00329*f*g-.0572*g,
          .00329*f*g-.63*b,.63*b-.57*n,
          .92*(on-q),.92*(q-r),.92*(r-s),.92*(s-v),
          v*v/(.1+v*v)-.92*L*(1+25*h*h),
          .92*(1-on-j),.92*(j-k),.92*(k-l),.92*(l-h),f]
    run=solve_ivp(rhs,(t,t+dt),y,rtol=1e-9,atol=1e-11,method='LSODA',max_step=.5)
    assert run.success
    return run.y[:,-1]

target_values=np.array([0.40775597825475884, 0.3730986699014984, 0.36572522222802917, 0.36469827481759776, 0.38103727221794403, 0.5017669951319419, 0.681057061256582, 0.7821064825034547, 0.767438349523272, 0.6755582900321215, 0.565698187638997, 0.4728612005013595])
def experiment():
    start=[0,0,0,25.8,540.7,0,0,0,0,0,0,1,0,1,1,1,0]
    y=step(start,0,2400)
    hours=np.arange(2000,2024,2)%24
    states=[step(y,0,int(t)) if t else y for t in hours]
    def response(site,dose):
        ans=[]
        for t,z in zip(hours,states):
            state=z.copy()
            state[-1]=0
            state[site]+=dose
            ans.append(step(state,float(t),4)[-1])
        return np.array(ans)
    baseline=response(0,0)
    # Nominal four-hour CORT differences in the saved Figure 9 series.
    target=target_values
    for i,label in enumerate(('CRH','ACTH')):
        def error(dose):
            return np.sqrt(np.mean((response(i,dose)-baseline-target)**2))
        best=minimize_scalar(error,bounds=(0,4),method='bounded')
        print(label,best.x,best.fun,error(.5),error(1.0))

if __name__=='__main__':
    experiment()

def verify_exports():
    import antimony, roadrunner, libsbml
    from matplotlib import pyplot as plt
    here=Path(__file__).resolve().parent
    assert antimony.loadAntimonyString((here/'diurnal'/'model.ant').read_text())>0
    outputs=[]
    hours=np.arange(2000,2024,2)
    for xml in (antimony.getSBMLString(None),(here/'diurnal'/'model.xml').read_text()):
        doc=libsbml.readSBMLFromString(xml)
        doc.checkConsistency()
        assert not any(doc.getError(i).getSeverity()>=2 for i in range(doc.getNumErrors()))
        rr=roadrunner.RoadRunner(xml)
        rr.integrator.relative_tolerance=1e-10
        rr.integrator.absolute_tolerance=1e-12
        rr.integrator.maximum_num_steps=2000000
        def auc(hour,pulse):
            rr.resetToOrigin()
            rr['pulse_hour']=float(hour) if pulse else 1e9
            rr.simulate(0,float(hour),2)
            values=rr.simulate(float(hour),float(hour+4),2,selections=['CORT_AUC'])
            return values[1,0]-values[0,0]
        outputs.append(np.array([auc(t,True)-auc(t,False) for t in hours]))
    np.testing.assert_allclose(*outputs,atol=1e-8)
    print('Four-hour differences',outputs[0])
    print('Export RMSE',np.sqrt(np.mean((outputs[0]-target_values)**2)))
    assert np.max(abs(outputs[0]-target_values))<.0002
    fig,ax=plt.subplots(figsize=(6,3.2),layout='constrained')
    ax.plot(hours,outputs[0],'o-',color='#16758a')
    ax.set(xlabel='Simulation hour',ylabel='4 h cortisol ΔAUC',title='Nominal profile · CRH +0.5',xticks=hours[::2])
    fig.savefig('nominal.png',dpi=145)

if __name__=='__main__':
    verify_exports()
