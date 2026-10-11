# 연구자료 구조 검증 도구
# Python 3 표준 라이브러리만 사용. 저장소 루트에서 실행.
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "state/REPOSITORY_CLASSIFICATION_v0_3.json"

def main():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    print("등록부:", REGISTRY.relative_to(ROOT))
    print("등록부 기준 커밋:", data.get("source_commit", "UNKNOWN"))
    print("등록부 상태:", data.get("status", "UNKNOWN"))
    paths = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
    print("현재 작업 트리 파일:", len(paths))
    print("주의: 작업 트리 파일 수는 Git 추적 blob 수와 다르며 완전성 판정에 사용하지 않습니다.")
    for key in ("DOMAIN_MANIFEST.json", "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md", "docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md"):
        print(("OK " if (ROOT / key).is_file() else "MISSING ") + key)
    print("기존 등록부/목차를 변경하지 않았습니다.")

if __name__ == "__main__":
    main()
