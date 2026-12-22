"""Small helpers so each week module reads like the worksheet it produces."""

ULA = "https://understandinglinearalgebra.org/"


def Q(prompt, expected, units, hints, kind="number", **extra):
    q = {"prompt": prompt, "expected": expected, "units": units, "kind": kind, "tolerance": 1e-05, "hints": list(hints)}
    q.update(extra)
    return q


def matrix(prompt, expected, hints, cols=None, rows=None, bar=None, compare="entries", **extra):
    """A matrix entered box by box. compare="rows" accepts any nonzero multiple of a row (the same equation);
    bar=k draws the augmentation bar after column k."""
    return Q(prompt, expected, "", hints, "matrix", cols=cols, rows=rows, bar=bar, compare=compare, **extra)


def field(name, expected, units="", lead=None, **extra):
    """One named box. name is used in feedback, lead is the text before the box (math allowed).
    A formula names its variable and the sample values at which it is compared: variable="c", at=[0, 50, 100]."""
    return {"name": name, "lead": lead or name, "expected": expected, "units": units} | extra


def fields(prompt, boxes, hints, **extra):
    """Several named boxes checked together."""
    return Q(prompt, None, "", hints, "fields", fields=list(boxes), **extra)


def choice(prompt, options, expected, hints):
    return Q(prompt, str(expected), "", hints, "choice", options=list(options))


def step(title, text, *questions, worked, picture=False, space=3.0):
    """One step of a problem: a paragraph that says what to work out on paper and why, then the boxes that check
    exactly that work, then the same step worked out. picture=True offers the model figure for comparison here;
    space is the working room in cm left on the printed worksheet."""
    return {"title": title, "text": text, "questions": list(questions),
            "worked": [worked] if isinstance(worked, str) else list(worked), "picture": picture, "space": space}


def numbered(problem, pid):
    """Copy of a problem with question ids. A problem in steps gets ids such as w02-p1-s3 (w02-p1-s3a, -s3b when the
    step has several checks) and a flat "questions" list; its steps then refer to the questions by id."""
    p = dict(problem, id=pid)
    if "steps" not in p:
        p["questions"] = [dict(q, id=f"{pid}-{label}", label=label) for label, q in zip("abc", p["questions"])]
        return p
    steps, flat = [], []
    for i, s in enumerate(p["steps"], 1):
        several = len(s["questions"]) > 1
        qs = [dict(q, id=f"{pid}-s{i}{label if several else ''}", label=label if several else "") for label, q in zip("abcdef", s["questions"])]
        steps.append({k: v for k, v in s.items() if k != "questions"} | {"id": f"{pid}-s{i}", "checks": [q["id"] for q in qs]})
        flat += qs
    p["steps"], p["questions"] = steps, flat
    return p


def P(**kw):
    kw.setdefault("extension", False)
    return kw
