import ast
import builtins

COMMON_IMPORTS = {
    "numppy": "numpy",
    "panadas": "pandas",
    "matplotlip": "matplotlib",
    "sklearns": "sklearn",
}

COMMON_TYPOS = {
    "pritn(": "print(",
    "leng(": "len(",
    "apend(": "append(",
}

BUILTINS = set(dir(builtins))

def fix_common_typos(code: str):

    for wrong, correct in COMMON_TYPOS.items():
        code = code.replace(wrong, correct)

    for wrong, correct in COMMON_IMPORTS.items():
        code = code.replace(wrong, correct)

    return code


def fix_missing_colons(code: str):

    keywords = (
        "if",
        "elif",
        "else",
        "for",
        "while",
        "def",
        "class",
        "try",
        "except",
        "finally",
        "with",
    )

    lines = []

    for line in code.splitlines():

        stripped = line.strip()

        if stripped.startswith(keywords) and not stripped.endswith(":"):
            line += ":"

        lines.append(line)

    return "\n".join(lines)


def parse_python(code: str):

    try:
        tree = ast.parse(code)
        return True, tree

    except SyntaxError as e:
        return False, e


class NameVisitor(ast.NodeVisitor):

    def __init__(self):

        self.used = set()
        self.defined = set()

    def visit_Assign(self, node):

        for target in node.targets:
            if isinstance(target, ast.Name):
                self.defined.add(target.id)

        self.generic_visit(node)

    def visit_FunctionDef(self, node):

        self.defined.add(node.name)

        for arg in node.args.args:
            self.defined.add(arg.arg)

        self.generic_visit(node)

    def visit_For(self, node):

        if isinstance(node.target, ast.Name):
            self.defined.add(node.target.id)

        self.generic_visit(node)

    def visit_Import(self, node):

        for alias in node.names:
            self.defined.add(alias.asname or alias.name.split(".")[0])

    def visit_ImportFrom(self, node):

        for alias in node.names:
            self.defined.add(alias.asname or alias.name)

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            if node.id not in BUILTINS:
                self.used.add(node.id)


def check_name_errors(tree):

    visitor = NameVisitor()
    visitor.visit(tree)

    undefined = visitor.used - visitor.defined - BUILTINS

    if undefined:
        return f"Possible NameError: {', '.join(sorted(undefined))}"

    return None


def solve(code: str):

    fixed = code

    fixed = fix_common_typos(fixed)
    fixed = fix_missing_colons(fixed)

    valid, result = parse_python(fixed)

    if valid:

        if fixed != code:
            return fixed

        return None

    err = result
    msg = str(err)

    if "expected ':'" in msg:
        return fix_missing_colons(fixed)

    if "unexpected indent" in msg:
        return "IndentationError: Fix indentation."

    if "expected an indented block" in msg:
        return "IndentationError: Expected an indented block."

    if (
        "unterminated string literal" in msg
        or "EOL while scanning string literal" in msg
    ):
        return "SyntaxError: Missing closing quote."

    if "unmatched" in msg:
        return "SyntaxError: Unmatched brackets or parentheses."

    if "invalid syntax" in msg:
        return "SyntaxError: Invalid syntax."

    return None