import re

SAMPLE_CONSTANT: int = 10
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
