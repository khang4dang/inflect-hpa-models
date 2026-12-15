"""Process maps for the Pierre 2017, Li 2021 and Lu 2024 models.

Each entry is (process ID, reactant, product, Antimony kinetic law).
Empty reactants/products indicate a source/sink. Hormone-driven receptor
binding uses the hormone as a modifier when its balance has no binding loss.
"""


def _terms(rhs, signs="+-"):
    """Split only the outer sum and check the expected pattern of signs."""
    rhs = "".join(rhs.split())
    depth = 0
    start = 0
    found = "+"
    parts = []
    for i, char in enumerate(rhs):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif depth == 0 and char in "+-":
            parts.append(rhs[start:i])
            found += char
            start = i + 1
    parts.append(rhs[start:])
    if depth or found != signs or not all(parts):
        raise ValueError(f"Expected {signs} in {rhs}")
    return parts


def _pair(out, state, rhs, source="production", sink="clearance"):
    gain, loss = _terms(rhs)
    out.append((f"{state}_{source}", "", state, gain))
    out.append((f"{state}_{sink}", state, "", loss))


def _pierre(rates):
    out = []
    for hormone in ("CRH", "ACTH"):
        _pair(out, hormone, rates[hormone])
    synthesis, activation, inactivation, clearance = _terms(rates["Fperiphery"], "++--")
    # The enzyme-dependent rates are also exposed as SBML assignment rules.
    out.extend([
        ("cortisol_production", "", "Fperiphery", synthesis),
        ("HSD1_cortisone_to_cortisol", "E", "Fperiphery", activation),
        ("HSD2_cortisol_to_cortisone", "Fperiphery", "E", inactivation),
        ("cortisol_clearance", "Fperiphery", "", clearance),
        ("cortisone_clearance", "E", "", _terms(rates["E"], "+--")[2]),
    ])

    # These central concentrations follow first-order lags. The peripheral
    # drivers have no matching loss and therefore act as modifiers.
    for driver, central in (("Fperiphery", "Fcentral"), ("P", "Pcentral")):
        out.append((f"{central}_input", "", central, f"{driver}/tau"))
        out.append((f"{central}_turnover", central, "", f"{central}/tau"))

    _pair(out, "mRNA_Rcentral", rates["mRNA_Rcentral"], "transcription", "decay")
    synthesis, recycling, binding, loss = _terms(rates["Rcentral"], "++--")
    out.extend([
        ("Rcentral_translation", "", "Rcentral", synthesis),
        ("Rcentral_cortisol_binding", "Rcentral", "FRcentral", binding),
        ("Rcentral_degradation", "Rcentral", "", loss),
        ("FRcentral_nuclear_import", "FRcentral", "FRNcentral", "kT*FRcentral"),
        ("Rcentral_recycling", "FRNcentral", "Rcentral", recycling),
        ("FRNcentral_turnover", "FRNcentral", "", "(1-Rf)*kre*FRNcentral"),
    ])

    # Peripheral receptor loss (kb) and complex formation (kon) have
    # distinct coefficients. The same applies to recycling (kr) and loss (kre).
    for rec in ("MR", "GR"):
        bound, nuclear = "F" + rec, "F" + rec + "N"
        production, decay, binding, recycling = _terms(rates[rec], "+--+")
        formation, translocation = _terms(rates[bound])
        out.extend([
            (f"{rec}_production", "", rec, production),
            (f"{rec}_degradation", rec, "", decay),
            (f"{rec}_binding_loss", rec, "", binding),
            (f"{bound}_formation", "", bound, formation),
            (f"{bound}_nuclear_import", bound, nuclear, translocation),
            (f"{nuclear}_turnover", nuclear, "", _terms(rates[nuclear])[1]),
            (f"{rec}_recycling", "", rec, recycling),
        ])

    transcription, decay, stimulation = _terms(rates["PerCry_mRNA"], "+-+")
    out.extend([
        ("PerCry_transcription", "", "PerCry_mRNA", transcription),
        ("PerCry_FGRN_stimulation", "", "PerCry_mRNA", stimulation),
        ("PerCry_mRNA_decay", "PerCry_mRNA", "", decay),
        ("PERCRY_translation", "", "PERCRY", "k2b*PerCry_mRNA^q"),
        ("PERCRY_degradation", "PERCRY", "", "k2d*PERCRY"),
        ("PERCRY_nuclear_import", "PERCRY", "PERCRYN", "k2t*PERCRY"),
        ("PERCRY_nuclear_export", "PERCRYN", "PERCRY", "k3t*PERCRYN"),
        ("PERCRYN_degradation", "PERCRYN", "", "k3d*PERCRYN"),
    ])
    _pair(out, "Bmal1_mRNA", rates["Bmal1_mRNA"], "transcription", "decay")
    out.extend([
        ("BMAL1_translation", "", "BMAL1", "k5b*Bmal1_mRNA"),
        ("BMAL1_degradation", "BMAL1", "", "k5d*BMAL1"),
        ("BMAL1_nuclear_import", "BMAL1", "BMAL1N", "k5t*BMAL1"),
        ("BMAL1_nuclear_export", "BMAL1N", "BMAL1", "k6t*BMAL1N"),
        ("BMAL1N_degradation", "BMAL1N", "", "k6d*bmal_loss"),
        ("CLOCKBMAL1_formation", "BMAL1N", "CLOCKBMAL1", "k6a*BMAL1N"),
        ("CLOCKBMAL1_dissociation", "CLOCKBMAL1", "BMAL1N", "k7a*CLOCKBMAL1"),
        ("CLOCKBMAL1_degradation", "CLOCKBMAL1", "", "k7d*CLOCKBMAL1"),
    ])

    for transcript, protein in (("mRNA_P", "P"), ("mRNA_Rp", "Rp"),
                                ("HSD1_mRNA", "HSD1"), ("HSD2_mRNA", "HSD2")):
        _pair(out, transcript, rates[transcript], "transcription", "decay")
        if protein == "Rp":
            synthesis, loss, binding = _terms(rates["Rp"], "+--")
            out.extend([
                ("Rp_translation", "", "Rp", synthesis),
                ("Rp_degradation", "Rp", "", loss),
                ("P_receptor_binding", "Rp", "PR", binding),
                ("PR_turnover", "PR", "", _terms(rates["PR"])[1]),
            ])
        else:
            _pair(out, protein, rates[protein], "translation", "degradation")
    return out


def _oscillator(out, rates, region):
    """Resolve the lumped linear losses using the clock transfer coefficients."""
    if region:
        m, pc, pn, b, bc, bn, cb = (
            f"{name}_{region}" for name in (
                "PerCry_mRNA", "PER_CRY", "nucPER_CRY", "Bmal1_mRNA",
                "BMAL1", "nucBMAL1", "CLOCK_BMAL1"
            )
        )
    else:
        m, pc, pn, b, bc, bn, cb = (
            "mPerCry", "PerCry", "nucPerCry", "mBmal1", "Bmal1", "nucBmal1", "ClockBmal1"
        )

    def scale(state):
        if region == "shell":
            index = (m, pc, pn, b, bc, bn, cb).index(state)
            return f"shell_rate_{index}*shell_scale*"
        return "core_scale*" if region else ""

    def transfer(label, source, target, coefficient):
        # Li's shell oscillator scales each balance separately. Preserve
        # both coefficients even when they coincide at initialization.
        law = f"{coefficient}*{source}"
        if scale(source) == scale(target):
            out.append((label, source, target, scale(source) + law))
        else:
            out.extend([
                (label + "_loss", source, "", scale(source) + law),
                (label + "_gain", "", target, scale(target) + law),
            ])

    for transcript, index in ((m, 0), (b, 3)):
        rhs = "".join(rates[transcript].split())
        if region == "shell":
            prefix = f"shell_rate_{index}*"
            if not rhs.startswith(prefix + "(") or not rhs.endswith(")"):
                raise ValueError(f"Unexpected shell scaling in {rhs}")
            gain, loss = _terms(rhs[len(prefix) + 1:-1])
            rhs = f"{prefix}({gain})-{prefix}({loss})"
        if region == "core" and transcript == m:
            gain, loss, light = _terms(rhs, "+-+")
            out.append((f"{m}_light_induction", "", m, light))
            rhs = gain + "-" + loss
        _pair(out, transcript, rhs, "transcription", "decay")

    # The 0.29 loss of cytoplasmic PER/CRY combines 0.24 import and
    # 0.05 degradation. Nuclear loss 0.14 combines 0.02 export and 0.12 decay.
    out.append((f"{pc}_translation", "", pc, f"{scale(pc)}0.3*{m}^2"))
    transfer(f"{pc}_nuclear_import", pc, pn, "0.24")
    transfer(f"{pc}_nuclear_export", pn, pc, "0.02")
    out.append((f"{bc}_translation", "", bc, f"{scale(bc)}0.24*{b}"))
    transfer(f"{bc}_nuclear_import", bc, bn, "0.45")
    transfer(f"{bc}_nuclear_export", bn, bc, "0.06")
    transfer(f"{cb}_formation", bn, cb, "0.09")
    transfer(f"{cb}_dissociation", cb, bn, "0.003")
    for state, k in ((pc, "0.05"), (pn, "0.12"), (bc, "0.06"),
                     (bn, "0.12"), (cb, "0.009" if region else "0.09")):
        out.append((f"{state}_degradation", state, "", f"{scale(state)}{k}*{state}"))


def _li2021(rates):
    out = []
    for region in ("core", "shell"):
        _oscillator(out, rates, region)
    out.extend([
        ("VIP_production", "", "VIP", "1.5*PER_CRY_core"),
        ("VIP_clearance", "VIP", "", "1.5*VIP"),
    ])
    for state in ("AVP", "CRH", "ACTH", "CORT"):
        _pair(out, state, rates[state])
    _pair(out, "GRmRNA", rates["GRmRNA"], "transcription", "decay")
    synthesis, recycling, binding, loss = _terms(rates["GR"], "++--")
    out.extend([
        ("GR_translation", "", "GR", synthesis),
        ("GR_corticosterone_binding", "GR", "DR", binding),
        ("GR_degradation", "GR", "", loss),
        ("DR_nuclear_import", "DR", "DRN", "0.63*DR"),
        ("GR_recycling", "DRN", "GR", recycling),
        ("DRN_turnover", "DRN", "", "0.51*0.57*DRN*(1-printed_nuclear_loss)"),
    ])
    return out


def _lu2024(rates):
    out = []
    _oscillator(out, rates, "")
    _pair(out, "actHSF1", rates["actHSF1"], "activation", "deactivation")
    _pair(out, "indHSP", rates["indHSP"], "synthesis", "degradation")
    # TS1 and TS2 remain mathematical temperature signals in rate rules.
    return out


def processes(model_id, rates):
    """Return the reaction map for one of the three clock modules."""
    builders = {
        "pierre_2017_hepato_hpa_renal": _pierre,
        "li_2021_scn_hpa": _li2021,
        "lu_2024_temperature_circadian": _lu2024,
    }
    rows = builders[model_id](rates)
    covered = {s for _, source, target, _ in rows for s in (source, target) if s}
    if model_id == 'lu_2024_temperature_circadian':
        covered.update({'TS1', 'TS2'})
    if covered != set(rates):
        raise ValueError(f"Unexpected states in {model_id}: {covered ^ set(rates)}")
    return rows
