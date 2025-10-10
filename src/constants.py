import re

OPERATORS: list = ["+", "-", "*", "/", "**", "//", "%"]
TOKEN_RE: re.Pattern = re.compile(
    r"""
\s*
(
  [+-]?\d+(?:\.\d+)?
  | \-\(
  | \+\(
  | \*\*
  | //
  | [+\-*/()%]
)
""",
    re.VERBOSE,
)
