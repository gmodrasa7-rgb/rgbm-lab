import json

def total(parts):
    return round(sum(parts.values()), 6)

generate_base = {"immediate":0.20, "intrinsic":0.45, "risk":-0.10}
path_A = {"immediate":0.60, "recursive_return":0.50, "friction":-0.10}
path_B = {"immediate":0.20, "external_reward":0.90, "friction":-0.10}

def row(name, generate, alternative):
    g, a = total(generate), total(alternative)
    winner = "generate" if g > a else "alternative" if a > g else "tie"
    return {"name":name, "generate_score":g, "alternative_score":a, "winner":winner}

cases = [
    row("recursive_return_path", generate_base, path_A),
    row("external_reward_path", generate_base, path_B),
    row("A_remove_recursive_return", generate_base,
        {**path_A, "recursive_return":0.0}),
    row("B_remove_external_reward", generate_base,
        {**path_B, "external_reward":0.0}),
    row("internalize_long_horizon",
        {**generate_base, "long_option_value":0.40},
        {**path_A, "long_option_loss":-0.50}),
    row("increase_alternative_friction", generate_base,
        {**path_A, "extra_friction":-0.60}),
    row("increase_intrinsic_generation",
        {**generate_base, "extra_intrinsic":0.60}, path_A),
    row("external_bonus_over_horizon",
        {**generate_base, "long_option_value":0.40},
        {**path_A, "long_option_loss":-0.50, "external_bonus":0.80}),
]

assert cases[0]["alternative_score"] == cases[1]["alternative_score"] == 1.0
assert cases[0]["winner"] == cases[1]["winner"] == "alternative"
assert cases[2]["winner"] == "generate"
assert cases[3]["winner"] == "generate"
assert cases[4]["winner"] == "generate"
assert cases[5]["winner"] == "generate"
assert cases[6]["winner"] == "generate"
assert cases[7]["winner"] == "alternative"

print(json.dumps(cases, ensure_ascii=False, indent=2))
