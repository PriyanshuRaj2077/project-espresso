#!/usr/bin/env python3
"""Hidden grader for spring-boot/02-first-spring-boot-app."""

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

TASK_IDS = ["task-1", "task-2", "task-3", "task-4", "task-5"]
GRADER_DIR = Path(__file__).resolve().parent
TEST_METHOD_TO_TASK = {
    "task1PingEndpoint": "task-1",
    "task2MenuEndpoint": "task-2",
    "task3HelloStationEndpoint": "task-3",
    "task4MenuUnderPriceEndpoint": "task-4",
    "task5SpringBootApplicationAndContext": "task-5",
}


def emit_all_fail(message: str) -> int:
    clean_msg = message.replace("|", "/").replace("\n", " ").strip()
    for tid in TASK_IDS:
        print(f"RESULT|{tid}|FAIL|{clean_msg}")
    return 1


def evaluate_task5_answer(answer_path: Path) -> tuple[bool, str]:
    if not answer_path.is_file():
        return False, "answer.txt is missing."

    raw_lines = answer_path.read_text(encoding="utf-8", errors="replace").splitlines()
    content_lines = [
        line.strip() for line in raw_lines if line.strip() and not line.strip().startswith("#")
    ]
    text = " ".join(content_lines).lower()
    if len(text) < 40:
        return (
            False,
            "answer.txt needs an explanation of @SpringBootConfiguration, @EnableAutoConfiguration, and @ComponentScan.",
        )

    has_config = "springbootconfiguration" in text and any(
        k in text for k in ("configuration", "bean", "entry", "root", "source")
    )
    has_auto = "enableautoconfiguration" in text and any(
        k in text for k in ("auto", "classpath", "tomcat", "dispatcherservlet", "webmvc", "starter")
    )
    has_scan = "componentscan" in text and any(
        k in text for k in ("scan", "package", "controller", "component", "bean", "com.tapri")
    )

    missing = []
    if not has_config:
        missing.append("@SpringBootConfiguration role")
    if not has_auto:
        missing.append("@EnableAutoConfiguration role")
    if not has_scan:
        missing.append("@ComponentScan role")

    if missing:
        return False, "answer.txt missing explanation of: " + ", ".join(missing) + "."
    return True, "answer.txt explained all three meta-annotations."


def parse_surefire_reports(reports_dir: Path) -> dict[str, tuple[bool, str]]:
    parsed: dict[str, tuple[bool, str]] = {}
    if not reports_dir.is_dir():
        return parsed

    for xml_file in sorted(reports_dir.glob("TEST-*.xml")):
        try:
            root = ET.parse(xml_file).getroot()
        except ET.ParseError:
            continue
        for tc in root.findall("testcase"):
            method_name = tc.attrib.get("name", "")
            task_id = TEST_METHOD_TO_TASK.get(method_name)
            if not task_id:
                continue
            failure = tc.find("failure")
            error = tc.find("error")
            issue = failure if failure is not None else error
            if issue is None:
                parsed[task_id] = (True, f"JUnit check {method_name} passed.")
            else:
                msg = (issue.attrib.get("message") or (issue.text or "")).strip()
                first_line = msg.splitlines()[0] if msg else "Assertion failed."
                if len(first_line) > 160:
                    first_line = first_line[:157] + "..."
                parsed[task_id] = (False, first_line)
    return parsed


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: grade.py <temp_workspace_dir>", file=sys.stderr)
        return 1

    ws = Path(sys.argv[1])
    if not (ws / "pom.xml").is_file():
        return emit_all_fail("pom.xml not found in workspace.")

    mvn_bin = shutil.which("mvn") or shutil.which("mvn.cmd")
    if not mvn_bin:
        return emit_all_fail("Maven ('mvn') not found on PATH.")

    test_dest = ws / "src" / "test" / "java" / "com" / "tapri"
    test_dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(
        GRADER_DIR / "MenuControllerStandaloneTest.java",
        test_dest / "MenuControllerStandaloneTest.java",
    )
    shutil.copy2(
        GRADER_DIR / "Task5ApplicationTest.java",
        test_dest / "Task5ApplicationTest.java",
    )

    env = os.environ.copy()
    env["JAVA_TOOL_OPTIONS"] = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8"

    proc = subprocess.run(
        [mvn_bin, "-B", "-o", "test"],
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=110,
    )

    reports_dir = ws / "target" / "surefire-reports"
    junit_results = parse_surefire_reports(reports_dir)

    if not junit_results:
        combined = (proc.stdout + "\n" + proc.stderr).splitlines()
        err_lines = [l.strip() for l in combined if l.strip().startswith("[ERROR]")]
        summary = " | ".join(err_lines[:4]) if err_lines else f"mvn -o test failed (exit {proc.returncode})"
        return emit_all_fail(f"Build/test failure: {summary}")

    final_results: dict[str, tuple[bool, str]] = {}
    for tid in ("task-1", "task-2", "task-3", "task-4"):
        final_results[tid] = junit_results.get(
            tid, (False, "Test did not execute cleanly.")
        )

    t5_code_ok, t5_code_msg = junit_results.get(
        "task-5", (False, "Task 5 application check did not execute.")
    )
    t5_ans_ok, t5_ans_msg = evaluate_task5_answer(ws / "answer.txt")
    if t5_code_ok and t5_ans_ok:
        final_results["task-5"] = (
            True,
            "TapriApplication meta-annotations, context boot, and answer.txt all passed.",
        )
    else:
        parts = []
        if not t5_code_ok:
            parts.append(t5_code_msg)
        if not t5_ans_ok:
            parts.append(t5_ans_msg)
        final_results["task-5"] = (False, " ".join(parts))

    all_passed = True
    for tid in TASK_IDS:
        ok, msg = final_results[tid]
        if not ok:
            all_passed = False
        clean_msg = msg.replace("|", "/").replace("\n", " ").strip()
        print(f"RESULT|{tid}|{'PASS' if ok else 'FAIL'}|{clean_msg}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
