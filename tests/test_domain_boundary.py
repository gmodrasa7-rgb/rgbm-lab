from tools.check_domain_boundary import violations


def test_rejects_operational_top_level_directories():
    assert violations(["funding/x.md", "fundraising/y.md", "capital/z.md"]) == [
        "capital/z.md",
        "funding/x.md",
        "fundraising/y.md",
    ]


def test_rejects_hyundai_and_market_operational_paths():
    assert violations([
        "engine/hyundai_factor_state.py",
        "tests/test_hyundai_forecast_ledger.py",
        "docs/MARKET_REWARD_ENGINE.md",
        "docs/PORTFOLIO_SNAPSHOT.md",
        "docs/DELEVERAGING_PLAN.md",
    ]) == [
        "docs/DELEVERAGING_PLAN.md",
        "docs/MARKET_REWARD_ENGINE.md",
        "docs/PORTFOLIO_SNAPSHOT.md",
        "engine/hyundai_factor_state.py",
        "tests/test_hyundai_forecast_ledger.py",
    ]


def test_allows_research_resource_abstractions_and_boundary_docs():
    assert violations([
        "README.md",
        "governance/RESOURCE_DEPENDENCE_MODEL.md",
        "experiments/011_preference_shaping/README.md",
        "docs/DOMAIN_BOUNDARY.md",
        "tools/check_domain_boundary.py",
        "tests/test_domain_boundary.py",
    ]) == []
