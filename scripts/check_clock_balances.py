"""Spot-check the three default reaction exports against independent source balances.

Run with Python in the repository root. No original articles or MATLAB files are needed.
"""
from pathlib import Path

import antimony
import numpy as np
import roadrunner


def pierre(y, light, nseason, production):
    # Pierre et al. (2017), Supplement pp. 3–8, Eqs. 1–32 and Table S4.
    (h, a, f, fc, rm, r, fr, fn, pc, mr, fm, fmn, gr, fg, fgn,
     m, x, z, b, u, v, w, mp, p, mq, q, pq, s1, e1, s2, e2, e) = y
    conversion = 16.2*e1*e/(.8+e) - .01*e2*f/(.055+f)
    return [
        .7965/(1.0577+fn) - .5084*h/(1.9627+h)*(1+light/(1+light)),
        .6857*h*(1+.15*pc)/(2.3978+fn) - .5129*a/(.3069+a),
        1.0302*(1+.06*p)/(1+(1.1299/a)**nseason) + conversion - .3444*f/(.4695+f),
        4*(f-fc),
        2.9*(26.2/(26.2+fn) - rm/25.8),
        .0572*(540.7*rm/25.8-r) + .49*.57*fn - .00329*fc*r,
        .00329*fc*r - .63*fr,
        .63*fr - .57*fn,
        4*(p-pc),
        .34*(1+1.1011*f/(.5+f))*(1.45-mr)/(1.66-mr) - .70*mr/(1.65+mr) - .00329*f*mr + .001*fmn,
        f*mr-fm, fm-fmn,
        1.18*(1+15*f/(30+f))*(1.81-gr)/(2.55-gr) - 1.52*gr/(1.05+gr) - .00329*f*gr + .001*fgn,
        f*gr-fg, fg-fgn,
        9*(w+.01)*(1+1.2*p)/(1+(z/.56)**8) - .12*m + .009*fgn/w,
        .30*m*m-.29*x+.02*z, .24*x-.14*z,
        3.6/(1+(2.16/z)**3) - .75*b,
        .24*b-.51*u+.06*v,
        (.45-.12)*u-.15*v+.003*w,  # Eq. 21 prints cytoplasmic u in the loss.
        .09*v-.093*w,
        7.3*(1-1.07*fgn/(1+fgn))*(1-.3*v/(25+v))*(1+pq)-2.89*mp,
        .29*mp-1.06*p,
        .61*(1+.8*fmn/(.5+fmn))-.19*mq,
        1.11*mq-(.26+.14*p)*q, .14*p*q-1.3*pq,
        production*(1+.1942*fgn/(1.14+fgn))*(1+.0744*w/(.4774+w))*(1+1.445*p)-2.4134*s1,
        1.3382*s1-6.2035*e1,
        8.1253*fgn/(.3392+fgn)*(1-.0337*p)-1.3789*s2,
        13.6271*s2-.7775*e2,
        -conversion-.2441*e,
    ]


def li(y, light):
    # Li and Androulakis (2021), Eqs. 1–24 with the nominal.m interpretation.
    vip, avp = y[7], y[15]
    h, a, f, g, r, d, n = y[16:]
    balances = []
    for i, scale, activation in ((0, 1.02, .1*vip), (8, 1.036, 1.0126*vip**3.0919)):
        m, x, z, b, u, v, w = y[i:i+7]
        clock = np.array([
            9*(w+activation)/(scale*(1+(z/(.56*scale))**8)+w+activation)-.12*m,
            .3*m*m-.29*x+.02*z, .24*x-.14*z,
            3.6*z**3/(2.16*scale+z**3)-.75*b, .24*b-.51*u+.06*v,
            .45*u-.27*v+.003*w, .09*v-.012*w,
        ]) * scale
        if i == 0:
            clock[0] += .25*light/(light+2)
        else:
            clock *= [1.1,1.1,1.05,1.1,1.1,1.1,1.1]
        balances.extend(clock)
        balances.append(1.5*(x-vip) if i == 0 else x-avp)
    return balances + [
        .381925841634067/(1+n/6.53671910362268) - .349160115657042*h*(1+.85*avp**3/(1+avp**3))/(4.38751198002070+h),
        .456119328338128*h/(1+n/1.62794580266537) - 1.00149445116453*a/(.848751479345601+a),
        .728122863970910*a - .724499581144526*f/(.180743285128964+f),
        2.9*26.2/(26.2+n)-.112403101*g,
        1.19876124*g+.49*.57*n-(.00329*f+.0572)*r,
        .00329*f*r-.63*d, .63*d-.57*n,
    ]


def lu(y, temperature):
    # Lu et al. (2024), Eqs. 1–12 with full precision from the nominal run.
    m, x, z, b, u, v, w, h, p, sensor, signal = y
    activation = 1 + 39.9689*h/(1.0723+h+p/w)
    return [
        9*(w+.01)*activation/(1.01+w+(z/.56)**8)-.12*m,
        .3*m*m-.29*x+.02*z, .24*x-.14*z,
        3.6/(1+(2.16/z)**3)-.75*b,
        .24*b-.51*u+.06*v, .45*u-.27*v+.003*w, .09*v-.093*w,
        .3343*(20.8923-h)/p*(1+27.1731*signal/(3.6760+signal))-20.6516*h,
        8.718*h/p-2.3686*p, .13*37+.65*(temperature-37-sensor),
        8/(1+(20/sensor)**3)-.45*signal,
    ]


def compare(folder, reference, names, initial, controls, cases):
    path = Path(__file__).resolve().parents[1] / "models" / folder
    names = names.split()
    if antimony.loadAntimonyString((path/"model.ant").read_text()) < 1:
        raise ValueError(antimony.getLastError())
    sources = {"ant": antimony.getSBMLString(None), "xml": str(path/"model.xml")}
    antimony.clearPreviousLoads()
    tests = [initial] + [initial*(1+0.5*np.sin(np.arange(1, len(initial)+1)*i)) for i in range(1, 13)]
    for fmt, source in sources.items():
        model = roadrunner.RoadRunner(source)
        np.testing.assert_allclose([model[name] for name in names], initial, atol=1e-12, rtol=0)
        np.testing.assert_allclose([model[c] for c in controls], cases[0], atol=1e-12, rtol=0)
        order = [model.model.getStateVectorId(i) for i in range(len(model.getRatesOfChange()))]
        if sorted(order) != sorted(names):
            raise ValueError(order)
        worst = 0
        for case in cases:
            for key, value in zip(controls, case, strict=True):
                model[key] = float(value)
            for state in tests:
                for key, value in zip(names, state, strict=True):
                    model[key] = float(value)
                expected = np.array(reference(state, *case))
                by_name = dict(zip(order, model.getRatesOfChange(), strict=True))
                observed = np.array([by_name[k] for k in names])
                error = np.max(np.abs(observed-expected)/(1+np.abs(expected)))
                if not np.isfinite(error) or error > 1e-11:
                    raise ValueError((folder, fmt, error, case))
                worst = max(worst, error)
        print(folder, fmt, len(tests)*len(cases), len(names), worst)


if __name__ == "__main__":
    print(np.__version__, antimony.__version__, roadrunner.__version__)
    compare("pierre_2017_hepato_hpa_renal", pierre,
            "CRH ACTH Fperiphery Fcentral mRNA_Rcentral Rcentral FRcentral FRNcentral Pcentral "
            "MR FMR FMRN GR FGR FGRN PerCry_mRNA PERCRY PERCRYN Bmal1_mRNA BMAL1 BMAL1N "
            "CLOCKBMAL1 mRNA_P P mRNA_Rp Rp PR HSD1_mRNA HSD1 HSD2_mRNA HSD2 E",
            np.array([1,1,.3,.3,25.8,540.7,1,1,1,.3,.1,.1,.3,.1,.1,1,1,1,1,1,1,1,1,1,1,1,.1,.3,.1,1,10,.05]),
            ["light_input","nseason","k8a"],
            [(l,n,k) for l in (0,1) for n in (1,1.5,.75,1.2) for k in (.7132,0)])
    compare("li_2021_scn_hpa", li,
            "PerCry_mRNA_core PER_CRY_core nucPER_CRY_core Bmal1_mRNA_core BMAL1_core nucBMAL1_core CLOCK_BMAL1_core VIP "
            "PerCry_mRNA_shell PER_CRY_shell nucPER_CRY_shell Bmal1_mRNA_shell BMAL1_shell nucBMAL1_shell CLOCK_BMAL1_shell AVP "
            "CRH ACTH CORT GRmRNA GR DR DRN", np.ones(23), ["light"], [(.04,), (0,)])
    compare("lu_2024_temperature_circadian", lu,
            "mPerCry PerCry nucPerCry mBmal1 Bmal1 nucBmal1 ClockBmal1 actHSF1 indHSP TS1 TS2",
            np.ones(11), ["T"], [(38.5,), (35.5,)])
