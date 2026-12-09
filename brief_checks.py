"""
brief_checks.py
---------------
Checks on the LLM-written product brief (notebook Section 9), shared by the
Claude and Gemini paths and covered by tests.

rule_breaks(text) finds wording the system prompt forbids — certainty the
computed verdicts do not have ("confirms", "proves"), "failing" or "broken"
for an underperforming page, external benchmarks, product-detail-page
claims that view_item cannot support, and test lengths stated as certain. The notebook asks the model once to
rewrite a brief that breaks a rule, and prints any break that survives so a
person reviews it before the brief is committed.

The number check (every figure must appear in the saved context) stays a
review step: it needs the context file, and a near-miss there is a judgement.
"""

import re

# (pattern, rule it breaks). Word boundaries keep "fail" from matching "detail".
FORBIDDEN = (
    (r"\b(confirm(s|ed|ing)?|prov(e|es|ed|en|ing))\b",
     'rule 12: keep each verdict\'s certainty — never "confirms" or "proves"'),
    (r"\b(fail(s|ed|ing)?|broken)\b",
     'rule 12: a page with a low saw-a-product rate is "underperforming", never "failing" or "broken"'),
    (r"\bbenchmarks?\b",
     'rule 5: comparisons are internal — "site average", never "benchmark"'),
    (r"\b(PDPs?|product[- ]detail pages?|product pages?)\b",
     'rule 4: view_item is a list impression — no product-page claims'),
    (r"\b(test|experiment)s? (will|would) (run|take|last)\b|\b(runs|lasts) (for )?\d+ weeks?\b",
     'rule 14: test lengths are a minimum — "needs at least N weeks", never "will run for N weeks"'),
)

# "What to Measure Next" proposes analyses that would "confirm or refute" a
# hypothesis: certainty words there are about future work, not the verdicts.
_NEXT = re.compile(r"^##\s*What to Measure Next.*", re.I | re.M | re.S)


def rule_breaks(text: str) -> list[dict]:
    """Every forbidden phrase in the brief: the matched words, the rule, and the
    sentence it sits in. Certainty words are not checked in What to Measure Next."""
    out = []
    head = _NEXT.sub("", text)
    for pattern, rule in FORBIDDEN:
        scope = head if pattern is FORBIDDEN[0][0] else text
        for m in re.finditer(pattern, scope, re.I):
            start = max(scope.rfind(".", 0, m.start()), scope.rfind("\n", 0, m.start())) + 1
            end = min((i for i in (scope.find(".", m.end()), scope.find("\n", m.end())) if i != -1),
                      default=len(scope))
            out.append({"words": m.group(0), "rule": rule, "sentence": scope[start:end + 1].strip()})
    return out


def revision_request(breaks: list[dict]) -> str:
    """A follow-up prompt asking for the whole brief again with the breaks fixed."""
    lines = [f'- "{b["words"]}" in: {b["sentence"]}  ({b["rule"]})' for b in breaks]
    return ("Your brief breaks these hard rules:\n" + "\n".join(lines) +
            "\n\nRewrite the complete brief in the same format, fixing only these sentences. "
            "Keep every number exactly as it is.")
