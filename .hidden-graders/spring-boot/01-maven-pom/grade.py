#!/usr/bin/env python3
"""Hidden grader for spring-boot/01-maven-pom."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

TASK_IDS = ["task-1", "task-2", "task-3", "task-4", "task-5", "task-6"]


def local_tag(elem: ET.Element) -> str:
    tag = elem.tag
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def find_child(parent: ET.Element | None, name: str) -> ET.Element | None:
    if parent is None:
        return None
    for child in parent:
        if local_tag(child) == name:
            return child
    return None


def find_children(parent: ET.Element | None, name: str) -> list[ET.Element]:
    if parent is None:
        return []
    return [child for child in parent if local_tag(child) == name]


def child_text(parent: ET.Element | None, name: str) -> str | None:
    child = find_child(parent, name)
    if child is None:
        return None
    return (child.text or "").strip()


def emit_all_fail(message: str) -> int:
    clean_msg = message.replace("|", "/").replace("\n", " ").strip()
    for tid in TASK_IDS:
        print(f"RESULT|{tid}|FAIL|{clean_msg}")
    return 1


def check_task_1(root: ET.Element) -> tuple[bool, str]:
    gid = child_text(root, "groupId")
    aid = child_text(root, "artifactId")
    ver = child_text(root, "version")
    mismatches = []
    if gid != "com.tapri":
        mismatches.append(f"groupId='{gid or ''}' (expected 'com.tapri')")
    if aid != "tapri-cloud":
        mismatches.append(f"artifactId='{aid or ''}' (expected 'tapri-cloud')")
    if ver != "0.0.1-SNAPSHOT":
        mismatches.append(f"version='{ver or ''}' (expected '0.0.1-SNAPSHOT')")
    if mismatches:
        return False, "Coordinate mismatch: " + "; ".join(mismatches) + "."
    return True, "Project coordinates match com.tapri:tapri-cloud:0.0.1-SNAPSHOT."


def check_task_2(root: ET.Element) -> tuple[bool, str]:
    parent = find_child(root, "parent")
    if parent is None:
        return False, "Missing <parent> element in pom.xml."
    gid = child_text(parent, "groupId")
    aid = child_text(parent, "artifactId")
    ver = child_text(parent, "version")
    rel = find_child(parent, "relativePath")

    issues = []
    if gid != "org.springframework.boot":
        issues.append(f"parent groupId='{gid or ''}'")
    if aid != "spring-boot-starter-parent":
        issues.append(f"parent artifactId='{aid or ''}'")
    if ver != "4.1.3":
        issues.append(f"parent version='{ver or ''}' (expected 4.1.3)")
    if rel is None:
        issues.append("missing empty <relativePath/> inside <parent>")
    elif (rel.text or "").strip() != "":
        issues.append(f"<relativePath> must be empty, got '{(rel.text or '').strip()}'")

    if issues:
        return False, "Parent POM issues: " + "; ".join(issues) + "."
    return True, "Spring Boot 4.1.3 parent POM configured with empty <relativePath/>."


def check_task_3(root: ET.Element) -> tuple[bool, str]:
    props = find_child(root, "properties")
    java_ver = child_text(props, "java.version")
    if java_ver != "25":
        return (
            False,
            f"<java.version> is '{java_ver or 'missing'}' inside <properties>; expected '25'.",
        )
    return True, "<java.version>25</java.version> set inside <properties>."


def evaluate_task4_answer(answer_path: Path) -> tuple[bool, str]:
    if not answer_path.is_file():
        return False, "answer.txt is missing."
    raw_lines = answer_path.read_text(encoding="utf-8", errors="replace").splitlines()
    content_lines = [
        line.strip() for line in raw_lines if line.strip() and not line.strip().startswith("#")
    ]
    text = " ".join(content_lines).lower()
    if len(text) < 25:
        return (
            False,
            "answer.txt needs an explanation of BOM/dependencyManagement and upgrade behavior.",
        )

    bom_ok = any(
        kw in text
        for kw in (
            "dependencymanagement",
            "dependency management",
            "bom",
            "bill of materials",
            "parent",
            "spring-boot-dependencies",
        )
    )
    upgrade_ok = any(
        u in text for u in ("upgrade", "upgrading", "bump", "update", "updating", "newer version")
    ) and any(
        e in text
        for e in (
            "automatic",
            "automatically",
            "together",
            "align",
            "compatible",
            "managed",
            "inherit",
            "single",
            "one place",
            "without",
            "all ",
        )
    )

    missing = []
    if not bom_ok:
        missing.append("who selects the starter version (parent POM BOM / dependencyManagement)")
    if not upgrade_ok:
        missing.append("what happens to managed versions when upgrading the Spring Boot parent")
    if missing:
        return False, "answer.txt missing: " + "; ".join(missing) + "."
    return True, "answer.txt explained parent BOM version management and upgrades."


def check_task_4(root: ET.Element, answer_path: Path) -> tuple[bool, str]:
    deps_el = find_child(root, "dependencies")
    deps = find_children(deps_el, "dependency")

    legacy_web = [
        d for d in deps if child_text(d, "artifactId") == "spring-boot-starter-web"
    ]
    if legacy_web:
        return (
            False,
            "Deprecated 'spring-boot-starter-web' found. Spring Boot 4 uses modular starters (use 'spring-boot-starter-webmvc').",
        )

    matches = [
        d
        for d in deps
        if child_text(d, "groupId") == "org.springframework.boot"
        and child_text(d, "artifactId") == "spring-boot-starter-webmvc"
    ]
    xml_issues = []
    if not matches:
        xml_issues.append("missing dependency org.springframework.boot:spring-boot-starter-webmvc")
    else:
        dep = matches[0]
        if find_child(dep, "version") is not None:
            xml_issues.append("spring-boot-starter-webmvc must omit <version> so the parent BOM manages it")
        scope = child_text(dep, "scope")
        if scope is not None and scope != "compile":
            xml_issues.append(f"spring-boot-starter-webmvc must have default compile scope, got '{scope}'")

    ans_ok, ans_msg = evaluate_task4_answer(answer_path)
    if not ans_ok:
        xml_issues.append(ans_msg)

    if xml_issues:
        return False, "; ".join(xml_issues)
    return True, "spring-boot-starter-webmvc configured cleanly and answer.txt explained BOM upgrades."


def check_task_5(root: ET.Element) -> tuple[bool, str]:
    deps_el = find_child(root, "dependencies")
    deps = find_children(deps_el, "dependency")
    matches = [
        d
        for d in deps
        if child_text(d, "groupId") == "org.springframework.boot"
        and child_text(d, "artifactId") == "spring-boot-starter-webmvc-test"
    ]
    if not matches:
        return False, "Missing dependency org.springframework.boot:spring-boot-starter-webmvc-test."
    dep = matches[0]
    issues = []
    if find_child(dep, "version") is not None:
        issues.append("must omit <version>")
    scope = child_text(dep, "scope")
    if scope != "test":
        issues.append(f"expected <scope>test</scope>, got '{scope or 'default'}'")
    if issues:
        return False, "spring-boot-starter-webmvc-test issues: " + "; ".join(issues) + "."
    return True, "spring-boot-starter-webmvc-test configured in test scope with no version."


def check_task_6(root: ET.Element) -> tuple[bool, str]:
    profiles_el = find_child(root, "profiles")
    if profiles_el is None:
        return False, "Missing <profiles> section in pom.xml."
    prod_profiles = [
        p for p in find_children(profiles_el, "profile") if child_text(p, "id") == "prod"
    ]
    if not prod_profiles:
        return False, "Missing <profile> with <id>prod</id> inside <profiles>."
    props = find_child(prod_profiles[0], "properties")
    run_profiles = child_text(props, "spring-boot.run.profiles")
    if run_profiles != "prod":
        return (
            False,
            f"Profile 'prod' <properties> has <spring-boot.run.profiles>='{run_profiles or 'missing'}'; expected 'prod'.",
        )
    return True, "Maven 'prod' profile sets <spring-boot.run.profiles>prod</spring-boot.run.profiles>."


def run_mvn_validate(ws: Path) -> tuple[bool, str]:
    mvn_bin = shutil.which("mvn") or shutil.which("mvn.cmd")
    if not mvn_bin:
        return False, "Maven ('mvn') not found on PATH."
    env = os.environ.copy()
    env["JAVA_TOOL_OPTIONS"] = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8"
    proc = subprocess.run(
        [mvn_bin, "-B", "-o", "validate"],
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
    )
    if proc.returncode == 0:
        return True, "mvn -B -o validate passed."
    combined = (proc.stdout + "\n" + proc.stderr).splitlines()
    err_lines = [l.strip() for l in combined if l.strip().startswith("[ERROR]")]
    summary = " | ".join(err_lines[:3]) if err_lines else f"mvn validate exited {proc.returncode}"
    return False, summary


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: grade.py <temp_workspace_dir>", file=sys.stderr)
        return 1

    ws = Path(sys.argv[1])
    pom_path = ws / "pom.xml"
    answer_path = ws / "answer.txt"

    if not pom_path.is_file():
        return emit_all_fail("pom.xml not found in workspace.")

    try:
        tree = ET.parse(pom_path)
        root = tree.getroot()
    except ET.ParseError as exc:
        return emit_all_fail(f"pom.xml is not valid XML: {exc}")

    checks: dict[str, tuple[bool, str]] = {
        "task-1": check_task_1(root),
        "task-2": check_task_2(root),
        "task-3": check_task_3(root),
        "task-4": check_task_4(root, answer_path),
        "task-5": check_task_5(root),
        "task-6": check_task_6(root),
    }

    mvn_ok, mvn_msg = run_mvn_validate(ws)
    all_xml_ok = all(ok for ok, _ in checks.values())

    if all_xml_ok and not mvn_ok:
        t1_ok, t1_msg = checks["task-1"]
        checks["task-1"] = (False, f"{t1_msg} [However, mvn -B -o validate failed: {mvn_msg}]")
    elif not mvn_ok:
        print(f"NOTE: mvn -B -o validate failed: {mvn_msg}", file=sys.stderr)

    all_passed = True
    for tid in TASK_IDS:
        ok, msg = checks[tid]
        if not ok:
            all_passed = False
        clean_msg = msg.replace("|", "/").replace("\n", " ").strip()
        status = "PASS" if ok else "FAIL"
        if all_passed and tid == "task-6" and mvn_ok:
            clean_msg = f"{clean_msg} ({mvn_msg})"
        print(f"RESULT|{tid}|{status}|{clean_msg}")

    return 0 if (all_passed and mvn_ok) else 1


if __name__ == "__main__":
    raise SystemExit(main())
