# P02 - SD Conversion Rule Classification
#
# Classifies constructs according to their SD conversion requirements.
# This module does not perform behavioral conversion.


DIRECT_CONSTRUCTS = {
    "interaction": "Interaction can be represented as an SD message.",
    "ref": "Preserve the reference without expanding it.",
    "seq": "Preserve weak sequencing.",
    "strict": "Preserve strict sequencing.",
    ">>": "Preserve strict continuation ordering."
}


REVIEW_CONSTRUCTS = {
    "alt": "Check guards and SD implicit-skip semantics.",
    "par": "Check concurrency and continuation semantics.",
    "loop": "Check loop bounds and conditions.",
    "opt": "Check optional execution semantics.",
    "neg": "Preserve forbidden trace semantics.",
    "assert": "Preserve asserted trace semantics.",
    "critical": "Preserve critical-region semantics.",
    "ignore": "Preserve message filtering semantics.",
    "consider": "Preserve message filtering semantics."
}


LOWERING_CONSTRUCTS = {
    "interrupt": "Requires cancellation-preserving conversion.",
    "catch": "Requires exception-handling conversion.",
    "raise": "Requires exception propagation conversion.",
    "pseudo": "Requires pseudostate expansion.",
    "history": "Requires history-preserving conversion.",
    "fork": "Requires synchronization-aware conversion.",
    "join": "Requires join-condition preservation.",
    "conditional_join": "Requires conditional synchronization preservation.",
    "activity_final": "Requires activity-wide termination preservation.",
    "entry": "Requires state entry behavior conversion.",
    "exit": "Requires state exit behavior conversion.",
    "do": "Requires state activity behavior conversion."
}


def classify_sd_construct(construct):
    if construct in DIRECT_CONSTRUCTS:
        return {
            "construct": construct,
            "status": "direct_candidate",
            "message": DIRECT_CONSTRUCTS[construct]
        }

    if construct in REVIEW_CONSTRUCTS:
        return {
            "construct": construct,
            "status": "semantic_review",
            "message": REVIEW_CONSTRUCTS[construct]
        }

    if construct in LOWERING_CONSTRUCTS:
        return {
            "construct": construct,
            "status": "requires_lowering",
            "message": LOWERING_CONSTRUCTS[construct]
        }

    return {
        "construct": construct,
        "status": "unsupported",
        "message": "Unknown or unsupported construct."
    }


if __name__ == "__main__":
    examples = [
        "interaction",
        "ref",
        "seq",
        "strict",
        "alt",
        "par",
        "loop",
        "opt",
        "interrupt",
        "history",
        "conditional_join",
        "activity_final"
    ]

    for construct in examples:
        print(classify_sd_construct(construct))