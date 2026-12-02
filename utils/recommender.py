
import re


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize(value):
    """Convert text into a consistent format."""

    if not value:
        return ""

    return re.sub(
        r"\s+",
        " ",
        str(value).strip().lower().replace("-", " ")
    )


def tokenize(value):
    """Extract useful words from text."""

    text = normalize(value)

    words = re.findall(r"[a-z0-9]+", text)

    stop_words = {
        "the", "and", "for", "with", "from",
        "this", "that", "are", "is", "of",
        "to", "in", "a", "an", "or", "by",
        "eligible", "subject", "under"
    }

    return {
        word for word in words
        if len(word) > 2 and word not in stop_words
    }


# ==========================================
# INDUSTRY MATCHING - 30 POINTS
# ==========================================

def industry_score(startup, scheme):

    industry = normalize(startup.industry)
    sector = normalize(scheme.sector)

    if not industry or not sector:
        return 0, []

    if sector == "all sectors":
        return 30, ["Scheme supports all sectors"]

    if industry == sector:
        return 30, ["Exact industry match"]

    industry_words = tokenize(industry)
    sector_words = tokenize(sector)

    if industry_words.intersection(sector_words):
        return 20, ["Partial industry match"]

    return 0, []


# ==========================================
# STARTUP STAGE MATCHING - 25 POINTS
# ==========================================

def stage_score(startup, scheme):

    startup_stage = normalize(startup.stage)

    eligible_stages = [
        normalize(stage)
        for stage in (scheme.eligible_stages or "").split(",")
    ]

    aliases = {
        "growth stage": "growth",
        "early stage": "early stage",
        "idea stage": "idea",
        "prototype stage": "idea",
        "validation stage": "validation"
    }

    startup_stage = aliases.get(
        startup_stage, startup_stage
    )

    eligible_stages = [
        aliases.get(stage, stage)
        for stage in eligible_stages
    ]

    if startup_stage in eligible_stages:
        return 25, ["Startup stage matches scheme requirements"]

    return 0, []


# ==========================================
# FUNDING MATCHING - 20 POINTS
# ==========================================

def funding_score(startup, scheme):

    required = float(startup.funding_required or 0)
    maximum = scheme.max_funding

    if required <= 0:
        return 0, [], [
            "Funding requirement is missing or invalid"
        ]

    # Unknown funding cap: do not assume an amount.
    if maximum is None or float(maximum) <= 0:

        return 10, [
            "Scheme funding limit is not specified"
        ], [
            "Verify the available funding amount with the official provider"
        ]

    maximum = float(maximum)

    if required <= maximum:

        return 20, [
            "Funding requirement is within the listed scheme limit"
        ], []

    # Partial score when the listed limit is insufficient.
    ratio = maximum / required

    score = round(ratio * 20, 2)

    return score, [
        "Scheme funding limit is below your requirement"
    ], [
        "You may need additional funding from another source"
    ]


# ==========================================
# PROFILE AND ELIGIBILITY RELEVANCE - 15 POINTS
# ==========================================

def eligibility_score(startup, scheme):

    profile_text = normalize(
        f"{startup.industry} {startup.stage} "
        f"{startup.description or ''}"
    )

    scheme_text = normalize(
        f"{scheme.eligibility or ''} "
        f"{scheme.description or ''}"
    )

    profile_words = tokenize(profile_text)
    scheme_words = tokenize(scheme_text)

    if not profile_words or not scheme_words:
        return 0, []

    common_words = profile_words.intersection(scheme_words)

    # Require at least one meaningful matching term.
    if common_words:

        score = min(
            15,
            round(15 * len(common_words) / max(len(profile_words), 1), 2)
        )

        return score, [
            "Startup profile contains terms relevant to scheme eligibility"
        ]

    return 0, []


# ==========================================
# FUNDING TYPE MATCHING - 10 POINTS
# ==========================================

def funding_type_score(startup, scheme):

    description = normalize(startup.description)
    funding_type = normalize(scheme.funding_type)

    if not description:
        return 5, [
            "Funding preference not specified; neutral score assigned"
        ]

    preferences = {
        "grant": [
            "grant", "subsidy", "non repayable",
            "non repayable funding"
        ],
        "loan": [
            "loan", "debt", "credit", "borrow"
        ],
        "equity": [
            "equity", "investment", "investor"
        ],
        "incubation": [
            "incubation", "mentorship", "incubator"
        ]
    }

    detected_preferences = []

    for category, keywords in preferences.items():

        if any(word in description for word in keywords):
            detected_preferences.append(category)

    if not detected_preferences:
        return 5, [
            "Funding preference is not clearly specified"
        ]

    for category in detected_preferences:

        if category in funding_type:

            return 10, [
                f"Funding type matches your {category} preference"
            ]

    return 0, [
        "Funding type may differ from your stated preference"
    ]


# ==========================================
# MAIN RECOMMENDATION ENGINE
# ==========================================

def get_recommendations(startup, schemes):

    recommendations = []

    for scheme in schemes:

        reasons = []
        warnings = []

        # 1. Industry matching
        industry_points, industry_reasons = industry_score(
            startup, scheme
        )

        # 2. Stage matching
        stage_points, stage_reasons = stage_score(
            startup, scheme
        )

        # 3. Funding matching
        funding_points, funding_reasons, funding_warnings = funding_score(
            startup, scheme
        )

        # 4. Profile and eligibility relevance
        eligibility_points, eligibility_reasons = eligibility_score(
            startup, scheme
        )

        # 5. Funding type matching
        type_points, type_reasons = funding_type_score(
            startup, scheme
        )

        score = (
            industry_points
            + stage_points
            + funding_points
            + eligibility_points
            + type_points
        )

        reasons.extend(industry_reasons)
        reasons.extend(stage_reasons)
        reasons.extend(funding_reasons)
        reasons.extend(eligibility_reasons)
        reasons.extend(type_reasons)

        warnings.extend(funding_warnings)

        # Keep score within 0-100.
        score = round(max(0, min(score, 100)), 2)

        recommendations.append({

            "scheme": scheme,

            "score": score,

            "reasons": reasons,

            "warnings": warnings

        })

    # Sort recommendations by highest match score.
    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations
