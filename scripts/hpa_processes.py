"""Process maps for the Rao and Scherholz HPA and pharmacokinetic models.

In Rao2017, light and dark transit and stress decay are reactions. Other
models retain the original signal, exposure and inactive route rules. Drug and hormone concentrations
act as modifiers of receptor binding because the source balances remove only
free receptor and produce bound receptor in that step.
"""

_RECEPTOR_STATES = {
    "rao_2017_hpa_variability": ("GRmRNA", "DR", "DRN"),
    "rao_2018_chronopharmacology": ("GR_mRNA", "GR_bound", "GR_bound_N"),
    "rao_2019_allostatic_hpa": ("GRmRNA", "DR", "DRN"),
    "scherholz_2020_sex_chronopharm": ("GRmRNA", "GRbound", "GRboundN"),
}


def _terms(rhs, signs):
    """Extract top-level fluxes, retaining feedback and forcing within a flux."""
    depth = 0
    start = 0
    terms = []
    observed = "+"
    for i, char in enumerate(rhs):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif depth == 0 and char in "+-":
            terms.append(rhs[start:i])
            start = i + 1
            observed += char
    terms.append(rhs[start:])
    if depth or observed != signs or not all(terms):
        raise ValueError(f"Unexpected HPA flux pattern {rhs!r}, expected {signs}")
    return terms


def _drug_processes(rates):
    """Distinguish IV, direct oral and delayed oral delivery."""
    gut, transit = ("GIT", "kt_pk") if "GIT" in rates else ("GC_GIT", "kt_drug")
    yield "GC_elimination", "GC", "", "ke*GC"
    if rates["GC"] == "-ke*GC":
        if any(rates.get(name, "0") != "0" for name in (gut, "TC1")):
            raise ValueError("Unexpected oral dynamics for IV route")
        return
    delayed = rates.get("TC1", "0") != "0"
    absorption = "ka*TC5" if delayed else f"ka*{gut}"
    if rates[gut] != f"-ka*{gut}" or rates["GC"] not in (
        f"-ke*GC+{absorption}", f"{absorption}-ke*GC"
    ):
        raise ValueError("Unexpected oral input or elimination law")
    if not delayed:
        yield "GC_absorption", gut, "GC", absorption
        return

    # The end points of the delay chain use different rate constants (ka
    # versus kt). Only the internal exchanges have matching source/sink rates.
    yield "GC_gut_depletion", gut, "", f"ka*{gut}"
    for index in range(1, 6):
        state = f"TC{index}"
        previous = gut if index == 1 else f"TC{index - 1}"
        if rates[state] != f"{transit}*({previous}-{state})":
            raise ValueError(f"Unexpected transit law for {state}")
        source = "" if index == 1 else previous
        yield f"GC_transit_to_{state}", source, state, f"{transit}*{previous}"
    yield "GC_transit_exit", "TC5", "", f"{transit}*TC5"
    yield "GC_delayed_absorption", "", "GC", absorption


def processes(model_id, rates):
    """Return (process ID, reactant, product, rate) for each biological flux."""
    mrna, bound, nuclear = _RECEPTOR_STATES[model_id]
    rates = {key: "".join(value.split()) for key, value in rates.items()}
    reactions = []
    for hormone in ("CRH", "ACTH", "CORT"):
        forcing = hormone == "CRH" and "sin(" in rates[hormone]
        production, clearance, *extra = _terms(rates[hormone], "+-+" if forcing else "+-")
        reactions.append((f"{hormone}_production", "", hormone, production))
        reactions.append((f"{hormone}_clearance", hormone, "", clearance))
        if extra:
            reactions.append(("CRH_external_drive", "", "CRH", extra[0]))

    transcription, decay = _terms(rates[mrna], "+-")
    translation, recycling, binding, loss = _terms(rates["GR"], "++--")
    association, translocation = _terms(rates[bound], "+-")
    nuclear_import, nuclear_exit = _terms(rates[nuclear], "+-")
    if association != binding or nuclear_import != translocation:
        raise ValueError("Unmatched receptor binding or translocation terms")
    reactions.extend([
        ("GR_transcription", "", mrna, transcription),
        ("GR_mRNA_degradation", mrna, "", decay),
        ("GR_translation", "", "GR", translation),
        ("GR_degradation", "GR", "", loss),
    ])
    if binding == "kon*(CORT+GC)*GR":
        reactions.append(("GR_CORT_binding", "GR", bound, "kon*CORT*GR"))
        reactions.append(("GR_GC_binding", "GR", bound, "kon*GC*GR"))
    else:
        reactions.append(("GR_CORT_binding", "GR", bound, binding))
    reactions.append(("GR_nuclear_translocation", bound, nuclear, translocation))
    reactions.append(("GR_recycling", nuclear, "GR", recycling))
    if nuclear_exit != recycling:
        # In the full nuclear-loss variants only the fraction rf (h14 in
        # Rao2019) returns to the free-receptor pool.
        fraction = "h14" if model_id == "rao_2019_allostatic_hpa" else "rf"
        if recycling != f"{fraction}*{nuclear_exit}":
            raise ValueError("Unexpected nuclear receptor recycling fraction")
        reactions.append(("GR_unrecycled_loss", nuclear, "", f"(1-{fraction})*{nuclear_exit}"))
    if model_id == "rao_2017_hpa_variability":
        # Historical paper interpretations. The current default is authored directly in Antimony.
        n = 4 if "light4" in rates else 3
        for signal, drive in (("light", "light_signal"), ("dark", "1-light_signal")):
            first = signal + "1"
            if rates[first] != f"kt*({drive}-{first})":
                raise ValueError("Unexpected signal input")
            reactions.append((signal + "_input", "", first, "kt*(" + drive + ")"))
            for i in range(1, n):
                left, right = f"{signal}{i}", f"{signal}{i+1}"
                if rates[right] != f"kt*({left}-{right})":
                    raise ValueError("Unexpected signal transit")
                reactions.append((f"{signal}_transit_{i}{i+1}", left, right, "kt*" + left))
            reactions.append((signal + "_exit", signal + str(n), "", f"kt*{signal}{n}"))
        synthesis, decay = _terms(rates["light_effect"], "+-")
        if rates["stressor"] != "-kstress_out*stressor":
            raise ValueError("Unexpected stress clearance")
        reactions.extend([("light_effect_production", "", "light_effect", synthesis),
                          ("light_effect_clearance", "light_effect", "", decay),
                          ("stress_clearance", "stressor", "", "kstress_out*stressor")])
    if "GC" in rates:
        reactions.extend(_drug_processes(rates))
    return reactions
