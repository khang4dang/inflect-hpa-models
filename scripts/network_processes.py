"""Process templates for the SCN networks and their shared hormone subsystems.

The kinetic terms come from the exported equations, including the distinct
clock denominators and cell-specific coefficients. Matching source and sink
terms are checked before a transfer is represented by a single reaction.
"""
import re


_CLOCK_STATES = {
    "li_2022_scn_hpa": ("PERCRY", "nucPERCRY", "BMAL1", "nucBMAL1", "CLOCKBMAL1"),
    "li_2023_scn_hpa_periphery": ("PERCRY", "PERCRYN", "BMAL1", "BMAL1N", "CLOCKBMAL1"),
    "li_2024_gcn2_hpa": ("PER_CRY", "nuclear_PER_CRY", "BMAL1", "nuclear_BMAL1", "CLOCK_BMAL1"),
}


def _addends(rhs, signs):
    """Split an outer sum, keeping regulation and exponent notation intact."""
    depth = 0
    start = 0
    parts = []
    actual = "+"
    for pos, char in enumerate(rhs):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif not depth and char in "+-":
            if pos >= 2 and rhs[pos - 1] in "eE" and rhs[pos - 2].isdigit():
                continue
            parts.append(rhs[start:pos])
            actual += char
            start = pos + 1
    parts.append(rhs[start:])
    if depth or actual != signs or not all(parts):
        raise ValueError(f"Expected {signs} terms in {rhs}")
    return parts


def _losses(term, state, count):
    """Expand (degradation + transport + ...) * state into its fluxes."""
    suffix = ")*" + state
    if not term.startswith("(") or not term.endswith(suffix):
        raise ValueError(f"Unexpected grouped losses for {state}: {term}")
    factors = _addends(term[1:-len(suffix)], "+" * count)
    return [factor + "*" + state for factor in factors]


def _matched(loss, gain):
    if loss != gain:
        raise ValueError(f"Transfer mismatch: {loss} and {gain}")
    return loss


def _clock(prefix, names, terms, add):
    """Transcription, translation, protein transport, complex formation and decay."""
    pc, pn, b, bn, cb = (prefix + name for name in names)
    m = prefix + "PerCry_mRNA"
    bm = prefix + "Bmal1_mRNA"
    source, decay, *extra = terms(m, "+-" if prefix.startswith("peripheral_") else "+-+")
    add(m + "_transcription", "", m, source)
    add(m + "_degradation", m, "", decay)
    if extra:
        driver = "core_signal" if prefix.startswith("shell_") else "light"
        add(m + "_" + driver + "_induction", "", m, extra[0])

    source, loss, reentry = terms(pc, "+-+")
    entry, nuclear_loss = terms(pn, "+-")
    decay, uptake = _losses(loss, pc, 2)
    release, nuclear_decay = _losses(nuclear_loss, pn, 2)
    add(pc + "_translation", "", pc, source)
    add(pc + "_degradation", pc, "", decay)
    add(pc + "_nuclear_import", pc, pn, _matched(uptake, entry))
    add(pc + "_nuclear_export", pn, pc, _matched(release, reentry))
    add(pn + "_degradation", pn, "", nuclear_decay)

    source, decay = terms(bm, "+-")
    add(bm + "_transcription", "", bm, source)
    add(bm + "_degradation", bm, "", decay)

    source, loss, reentry = terms(b, "+-+")
    entry, nuclear_loss, dissociation = terms(bn, "+-+")
    formation, complex_loss = terms(cb, "+-")
    decay, uptake = _losses(loss, b, 2)
    release, nuclear_decay, association = _losses(nuclear_loss, bn, 3)
    unbinding, complex_decay = _losses(complex_loss, cb, 2)
    add(b + "_translation", "", b, source)
    add(b + "_degradation", b, "", decay)
    add(b + "_nuclear_import", b, bn, _matched(uptake, entry))
    add(b + "_nuclear_export", bn, b, _matched(release, reentry))
    add(bn + "_degradation", bn, "", nuclear_decay)
    add(cb + "_formation", bn, cb, _matched(association, formation))
    add(cb + "_dissociation", cb, bn, _matched(unbinding, dissociation))
    add(cb + "_degradation", cb, "", complex_decay)


def _hpa(model_id, terms, add, pair):
    if model_id == "li_2024_gcn2_hpa":
        prefix, mrna, gr, bound = "", "receptor_mRNA", "receptor", "DR"
    else:
        prefix, mrna, gr = "hpa_", "hpa_GR_mRNA", "hpa_GR"
        bound = "hpa_DR" if model_id == "li_2022_scn_hpa" else "hpa_FGR"
    nucleus = bound + "N"
    for hormone in ("CRH", "ACTH", "CORT"):
        pair(prefix + hormone, "production", "clearance")
    pair(mrna, "transcription", "degradation")

    synthesis, recycling, binding, degradation = terms(gr, "++--")
    formation, translocation = terms(bound, "+-")
    entry, loss = terms(nucleus, "+-")
    add(gr + "_translation", "", gr, synthesis)
    add(gr + "_degradation", gr, "", degradation)
    # CORT modulates binding without being depleted in these source models.
    add(gr + "_binding", gr, bound, _matched(binding, formation))
    add(bound + "_nuclear_import", bound, nucleus, _matched(translocation, entry))
    add(gr + "_recycling", nucleus, gr, recycling)
    if model_id == "li_2024_gcn2_hpa":
        _matched(loss, recycling)
    else:
        # In Li2022 and Li2023, 49% of nuclear receptor loss returns to GR.
        _matched("0.49*" + loss, recycling)
        add(nucleus + "_unrecycled_loss", nucleus, "", "(1-0.49)*" + loss)


def _periphery(terms, add):
    """Li2023 precursor. Peripheral F follows a lagged central signal."""
    f, gr, bound, nucleus = ("periphery_" + name for name in ("F", "GR", "FGR", "FGRN"))
    lag, = terms(f, "+")
    match = re.fullmatch(r"\(hpa_CORT-periphery_F\)/([\d.]+)", lag)
    if not match:
        raise ValueError(f"Unexpected peripheral transport equation: {lag}")
    tau = match.group(1)
    add(f + "_inflow", "", f, "hpa_CORT/" + tau)
    add(f + "_outflow", f, "", f + "/" + tau)

    source, decay, binding, recycling = terms(gr, "+--+")
    formation, translocation = terms(bound, "+-")
    entry, loss = terms(nucleus, "+-")
    add(gr + "_production", "", gr, source)
    add(gr + "_degradation", gr, "", decay)
    # Free GR loss and complex formation use distinct source scales.
    add(gr + "_binding_loss", gr, "", binding)
    add(bound + "_formation", "", bound, formation)
    add(bound + "_nuclear_import", bound, nucleus, _matched(translocation, entry))
    add(gr + "_recycling", nucleus, gr, _matched(loss, recycling))


def processes(model_id, rates):
    """Return (identifier, reactant, product, kinetic law) for each process."""
    names = _CLOCK_STATES[model_id]
    scaled = model_id != "li_2024_gcn2_hpa"
    pending = dict(rates)
    reactions = []

    def terms(state, signs):
        rhs = "".join(pending.pop(state).split())
        if scaled:
            if not rhs.startswith("(") or not rhs.endswith(")/hour_scale"):
                raise ValueError(f"Expected hour-scaled equation for {state}")
            rhs = rhs[1:-len(")/hour_scale")]
        return _addends(rhs, signs)

    def add(name, reactant, product, law):
        if scaled:
            law = "(" + law + ")/hour_scale"
        reactions.append((name, reactant, product, law))

    def pair(state, gain, loss):
        source, sink = terms(state, "+-")
        add(state + "_" + gain, "", state, source)
        add(state + "_" + loss, state, "", sink)

    for state in rates:
        if not state.endswith("_PerCry_mRNA"):
            continue
        prefix = state[:-len("PerCry_mRNA")]
        _clock(prefix, names, terms, add)
        if prefix.startswith("core_"):
            pair(prefix + "VIP", "production", "clearance")
        elif prefix.startswith("shell_"):
            pair(prefix + "AVP", "production", "clearance")
        elif prefix.startswith("cell"):
            pair(prefix + "GCN2_active", "activation", "deactivation")
            pair(prefix + "eIF2a_P", "phosphorylation", "dephosphorylation")
            pair(prefix + "ATF4", "synthesis", "degradation")
            pair(prefix + "V", "production", "clearance")

    _hpa(model_id, terms, add, pair)
    if model_id == "li_2023_scn_hpa_periphery":
        _periphery(terms, add)
    if pending:
        raise ValueError(f"Unmapped state: {next(iter(pending))}")
    return reactions
