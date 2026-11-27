
def find_undefined_references(equations):
    defined = set(equations.keys())
    warnings = []

    for equation_name, references in equations.items():
        for ref in references:
            if ref not in defined:
                warnings.append({
                    "code": "UNDEFINED_REFERENCE",
                    "equation": equation_name,
                    "reference": ref,
                    "severity": "warning"
                })

    return warnings


# 模擬 P01 未來 Parser 提供的資料
equations = {
    "System": ["A", "B"],
    "A": [],
    "B": ["C"]
}

result = find_undefined_references(equations)

print(result)
