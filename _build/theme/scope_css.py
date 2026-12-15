"""Pull the rules that style the content pages out of the original CSS and scope them under .content."""
import re

PREFIXES = ("cs-", "art", "ms-", "ds-", "r-", "resume", "rbtn", "next-case", "tag", "eyebrow", "d2", "lbl")
SKIP_SEL = re.compile(r"(^|[\s>+~,(])(html|body|:root|\.nav|\.menu|\.footer|\.site-|\.hero|\.work|header|footer)\b")


def _blocks(css):
    """Yield (prelude, body) for each top-level block."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            return
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        yield css[i:j].strip(), css[j + 1:k - 1]
        i = k


def _wanted(sel):
    classes = re.findall(r"\.([a-zA-Z][\w-]*)", sel)
    return any(c.startswith(PREFIXES) for c in classes) and not SKIP_SEL.search(sel)


def _scope(sel):
    out = []
    for s in sel.split(","):
        s = s.strip()
        if not s:
            continue
        out.append(".content " + s)
    return ", ".join(out)


def extract(css):
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    out = []
    for pre, body in _blocks(css):
        if pre.startswith("@media") or pre.startswith("@supports"):
            inner = extract(body)
            if inner.strip():
                out.append(f"{pre} {{\n{inner}\n}}")
        elif pre.startswith("@keyframes"):
            name = pre.split()[1]
            if re.match(r"(cs|ms|art|ds)", name):
                out.append(f"{pre} {{{body}}}")
        elif pre.startswith("@"):
            continue
        else:
            keep = [s for s in pre.split(",") if _wanted(s)]
            if keep:
                out.append(f"{_scope(','.join(keep))} {{{body.strip()}}}")
    return "\n".join(out)
