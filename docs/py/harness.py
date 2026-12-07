import contextlib
import copy
import io
import json
import traceback

USER_FILE = "<your code>"


def _norm(x):
    if x is None or isinstance(x, (bool, str)):
        return x
    if hasattr(x, "to_dict") and hasattr(x, "columns"):  # DataFrame
        return {str(k): _norm(v) for k, v in x.to_dict("list").items()}
    if hasattr(x, "tolist"):  # numpy array / scalar, pandas Series / Index
        return _norm(x.tolist())
    if isinstance(x, float) and x != x:
        return None
    if isinstance(x, (tuple, list)):
        return [_norm(i) for i in x]
    if isinstance(x, (set, frozenset)):
        return sorted(_norm(i) for i in x)
    if isinstance(x, dict):
        return {str(k): _norm(v) for k, v in x.items()}
    return x


def _eq(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b if isinstance(a, bool) and isinstance(b, bool) else False
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= 1e-6 * max(1.0, abs(b))
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_eq(a[k], b[k]) for k in a)
    return a == b


def _tb(exc):
    tb = exc.__traceback__
    while tb is not None and tb.tb_frame.f_code.co_filename != USER_FILE:
        tb = tb.tb_next
    if tb is None:
        return "".join(traceback.format_exception_only(type(exc), exc)).strip()
    lines = traceback.format_list(traceback.extract_tb(tb))
    lines += traceback.format_exception_only(type(exc), exc)
    return "Traceback:\n" + "".join(lines).strip()


def _drive(cls, init, ops):
    """Class-style exercises: build cls(*init), run ops [[name, args], ...]. A name starting
    with '.' reads an attribute. Exceptions are recorded as '!ExcName'."""
    obj = cls(*init)
    res = []
    for name, args in ops:
        try:
            if name.startswith("."):
                res.append(getattr(obj, name[1:]))
            else:
                res.append(getattr(obj, name)(*args))
        except Exception as e:
            res.append("!" + type(e).__name__)
    return res


def _images():
    import sys
    if "matplotlib.pyplot" not in sys.modules:
        return []
    import base64
    plt = sys.modules["matplotlib.pyplot"]
    imgs = []
    for num in plt.get_fignums()[:2]:
        buf = io.BytesIO()
        plt.figure(num).savefig(buf, format="png", dpi=80)
        imgs.append(base64.b64encode(buf.getvalue()).decode())
    plt.close("all")
    return imgs


def run(code, fn_name, tests, visible=2, mode="func", post=None):
    """Run user code. With fn_name=None just execute it (free run)."""
    if isinstance(tests, str):
        tests = json.loads(tests)  # JSON null must become None (toPy would give a JS null proxy)
    out = io.StringIO()
    ns = {"__name__": "__main__"}
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(code, USER_FILE, "exec"), ns)
    except BaseException as e:
        return json.dumps({"status": "error", "error": _tb(e), "stdout": out.getvalue()})
    if not fn_name:
        return json.dumps({"status": "ran", "stdout": out.getvalue()})
    fn = ns.get(fn_name)
    if mode == "class" and callable(fn):
        _cls = fn
        fn = lambda init, ops: _drive(_cls, init, ops)  # noqa: E731
    if not callable(fn):
        return json.dumps({"status": "error", "error": "Define a function named %s." % fn_name,
                           "stdout": out.getvalue()})
    ns_post = None
    if post:
        pns = {}
        exec(post, pns)
        ns_post = pns["_post"]
    results = []
    for i, t in enumerate(tests):
        args = copy.deepcopy(t["args"])
        shown = i < visible
        r = {"index": i, "visible": shown}
        if shown:
            r["input"] = repr(tuple(t["args"])) if len(t["args"]) != 1 else repr(t["args"][0])
            r["input"] = r["input"][:300]
            r["expected"] = repr(t["expected"])
        try:
            with contextlib.redirect_stdout(out):
                got = fn(*args)
                if post:
                    got = ns_post(got)
            got_n = _norm(got)
            r["ok"] = _eq(got_n, t["expected"])
            if shown:
                r["got"] = repr(got)[:300]
        except BaseException as e:
            r["ok"] = False
            r["error"] = _tb(e) if shown else type(e).__name__
        results.append(r)
    passed = sum(1 for r in results if r["ok"])
    return json.dumps({"status": "tested", "passed": passed, "total": len(results),
                       "results": results, "stdout": out.getvalue()[:5000], "images": _images()})
