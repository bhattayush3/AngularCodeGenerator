import re

def validate_colors(code, design_tokens):
    allowed_colors = set(design_tokens["colors"].values())
    hex_colors = re.findall(r"#(?:[0-9a-fA-F]{3}){1,2}", code)

    invalid = [c for c in hex_colors if c not in allowed_colors]

    if invalid:
        return False, f"Invalid colors used: {invalid}"

    return True, ""

def validate_font(code, design_tokens):
    required_font = design_tokens["font"]["family"]

    if required_font not in code:
        return False, f"Missing required font: {required_font}"

    return True, ""

def validate_syntax(code):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for char in code:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != pairs[char]:
                return False, "Bracket mismatch detected"
            stack.pop()

    if stack:
        return False, "Unclosed brackets detected"

    return True, ""

def run_validations(code, design_tokens):
    checks = [
        validate_colors(code, design_tokens),
        validate_font(code, design_tokens),
        validate_syntax(code)
    ]

    errors = [msg for valid, msg in checks if not valid]

    if errors:
        return False, "\n".join(errors)

    return True, ""