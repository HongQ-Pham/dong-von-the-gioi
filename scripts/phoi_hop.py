#!/usr/bin/env python3
"""Bảng điều phối trực tiếp giữa Claude và Antigravity qua GitHub Issues & PR.

Cách dùng:
  python3 scripts/phoi_hop.py
      Xem bảng việc trực tiếp: ai đang làm gì, tệp nào đang bị khóa, Issue chờ nhận.

  python3 scripts/phoi_hop.py nhan <so-issue> <claude|antigravity> <tep1,tep2,...> [--nhanh <ten-nhanh>] [--force]
      Kiểm tra trùng tệp, gắn nhãn `dang-lam` và đăng bình luận khóa tệp trước khi sửa code.

  python3 scripts/phoi_hop.py xong <so-issue> <so-pr>
      Đổi nhãn `dang-lam` -> `cho-duyet` và ghi nhận PR vào Issue.

  python3 scripts/phoi_hop.py ban-giao <so-issue> <claude|antigravity> "<ghi-chu>"
      Chuyển Issue sang trợ lý còn lại kèm nhãn `ban-giao`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys

DEFAULT_REPO = "HongQ-Pham/dong-von-the-gioi"
AGENTS = ("claude", "antigravity")
IGNORE_LOCK_FILES = {"NHAT-KY.md", ".gitattributes"}
IGNORE_LOCK_PREFIXES = ("docs/kiem-tra/",)
CLAIM_RE = re.compile(
    r"\[NHẬN VIỆC\]\s*(?P<who>Claude|Antigravity)\s*\|\s*Nhánh:\s*(?P<branch>[^|\n]+?)\s*\|\s*Khóa tệp:\s*(?P<files>[^\n]+)",
    re.IGNORECASE,
)


def run_gh(args: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["gh", *args],
        text=True,
        capture_output=True,
        check=check,
    )


def gh_json(args: list[str]):
    res = run_gh(args)
    return json.loads(res.stdout or "null")


def clean_path(path: str) -> str:
    p = path.strip("` ")
    while p.startswith("./"):
        p = p[2:]
    return p


def is_ignored_file(path: str) -> bool:
    p = clean_path(path)
    if not p or p in IGNORE_LOCK_FILES:
        return True
    return any(p.startswith(pref) for pref in IGNORE_LOCK_PREFIXES)


def normalize_files(raw: str) -> list[str]:
    out: list[str] = []
    for part in re.split(r"[,;\s]+", raw.strip()):
        p = clean_path(part)
        if p and not is_ignored_file(p) and p not in out:
            out.append(p)
    return out


def parse_latest_claim(comments: list[dict]) -> dict | None:
    for c in reversed(comments or []):
        m = CLAIM_RE.search(c.get("body") or "")
        if m:
            files = normalize_files(m.group("files"))
            return {
                "who": m.group("who").lower(),
                "branch": m.group("branch").strip("` "),
                "files": files,
                "at": c.get("createdAt") or "",
            }
    return None


def owner_from_labels(labels: list[dict]) -> str:
    names = {l["name"] for l in labels}
    for a in AGENTS:
        if a in names:
            return a
    return "chưa gắn"


def owner_from_branch(branch: str) -> str:
    low = (branch or "").lower()
    for a in AGENTS:
        if low.startswith(a + "/"):
            return a
    return "khác"


def fetch_state(repo: str) -> tuple[list[dict], list[dict]]:
    issues = gh_json([
        "issue", "list", "-R", repo, "--state", "open", "--limit", "50",
        "--json", "number,title,labels,comments,updatedAt",
    ])
    prs = gh_json([
        "pr", "list", "-R", repo, "--state", "open", "--limit", "30",
        "--json", "number,title,headRefName,files,updatedAt",
    ])
    return issues or [], prs or []


def build_locks(issues: list[dict], prs: list[dict]) -> dict[str, list[dict]]:
    locks: dict[str, list[dict]] = {}

    def add(path: str, info: dict) -> None:
        if is_ignored_file(path):
            return
        locks.setdefault(path, []).append(info)

    for iss in issues:
        lnames = {l["name"] for l in iss.get("labels", [])}
        if "dang-lam" not in lnames:
            continue
        claim = parse_latest_claim(iss.get("comments", []))
        who = claim["who"] if claim else owner_from_labels(iss.get("labels", []))
        for f in (claim["files"] if claim else []):
            add(f, {"kind": "Issue", "num": iss["number"], "who": who, "title": iss["title"]})

    for pr in prs:
        who = owner_from_branch(pr.get("headRefName", ""))
        for fobj in pr.get("files", []):
            p = fobj.get("path", "")
            add(p, {"kind": "PR", "num": pr["number"], "who": who, "title": pr["title"]})

    return locks


def cmd_xem(repo: str) -> int:
    issues, prs = fetch_state(repo)
    locks = build_locks(issues, prs)

    active = [i for i in issues if any(l["name"] == "dang-lam" for l in i.get("labels", []))]
    waiting_review = [i for i in issues if any(l["name"] == "cho-duyet" for l in i.get("labels", [])) and i not in active]
    queued = [i for i in issues if i not in active and i not in waiting_review]

    print(f"=== BẢNG PHỐI HỢP TRỰC TIẾP ({repo}) ===\n")

    print(f"1. ĐANG LÀM ({len(active)} Issue có nhãn `dang-lam`):")
    if not active:
        print("   (Chưa có Issue nào đang làm)")
    for iss in active:
        claim = parse_latest_claim(iss.get("comments", []))
        who = claim["who"] if claim else owner_from_labels(iss.get("labels", []))
        locked = ", ".join(claim["files"]) if (claim and claim["files"]) else "chưa khai báo tệp"
        branch = claim["branch"] if claim else "—"
        print(f"   • #{iss['number']} [{who}] {iss['title']}")
        print(f"     Nhánh: {branch} | Khóa tệp: {locked}")

    print(f"\n2. PULL REQUEST ĐANG MỞ ({len(prs)} PR):")
    if not prs:
        print("   (Không có PR đang mở)")
    for pr in prs:
        who = owner_from_branch(pr.get("headRefName", ""))
        files = [f["path"] for f in pr.get("files", []) if not is_ignored_file(f.get("path", ""))]
        fstr = ", ".join(files[:8]) + (f" (+{len(files) - 8} tệp)" if len(files) > 8 else "") if files else "(chỉ nhật ký/ảnh)"
        print(f"   • PR #{pr['number']} [{who}] {pr['headRefName']} — {pr['title']}")
        print(f"     Tệp code: {fstr}")

    print(f"\n3. TỆP ĐANG BỊ KHÓA ({len(locks)} tệp):")
    if not locks:
        print("   (Chưa có tệp nào bị khóa)")
    for path in sorted(locks):
        holders = ", ".join(f"{h['kind']} #{h['num']} ({h['who']})" for h in locks[path])
        mark = "⚠️ " if len({h["who"] for h in locks[path]}) > 1 else "• "
        print(f"   {mark}{path} ← {holders}")

    print(f"\n4. HÀNG ĐỢI CHỜ NHẬN ({len(queued)} Issue):")
    if not queued:
        print("   (Không còn Issue chờ nhận)")
    for iss in queued:
        lnames = {l["name"] for l in iss.get("labels", [])}
        who = owner_from_labels(iss.get("labels", []))
        tag = " [BÀN GIAO]" if "ban-giao" in lnames else ""
        print(f"   • #{iss['number']} [{who}]{tag} {iss['title']}")

    if waiting_review:
        print(f"\n5. CHỜ MINH DUYỆT ({len(waiting_review)} Issue có nhãn `cho-duyet`):")
        for iss in waiting_review:
            who = owner_from_labels(iss.get("labels", []))
            print(f"   • #{iss['number']} [{who}] {iss['title']}")

    return 0


def post_comment(repo: str, issue_num: int, body: str) -> None:
    res = run_gh(["issue", "comment", str(issue_num), "-R", repo, "--body", body], check=False)
    if res.returncode != 0:
        # Fallback REST API nếu môi trường chặn ghi GraphQL
        run_gh(["api", "-X", "POST", f"repos/{repo}/issues/{issue_num}/comments", "-f", f"body={body}"])


def edit_labels(repo: str, issue_num: int, add: list[str], remove: list[str]) -> None:
    args = ["issue", "edit", str(issue_num), "-R", repo]
    for l in add:
        args += ["--add-label", l]
    for l in remove:
        args += ["--remove-label", l]
    res = run_gh(args, check=False)
    if res.returncode != 0:
        # Fallback REST API cho từng nhãn
        for l in add:
            run_gh(["api", "-X", "POST", f"repos/{repo}/issues/{issue_num}/labels", "-f", f"labels[]={l}"], check=False)
        for l in remove:
            run_gh(["api", "-X", "DELETE", f"repos/{repo}/issues/{issue_num}/labels/{l}"], check=False)


def cmd_nhan(repo: str, issue_num: int, who: str, files_raw: str, branch: str, force: bool) -> int:
    issues, prs = fetch_state(repo)
    locks = build_locks(issues, prs)
    want_files = normalize_files(files_raw)

    target = next((i for i in issues if i["number"] == issue_num), None)
    if not target:
        print(f"Lỗi: không tìm thấy Issue #{issue_num} đang mở trong {repo}.", file=sys.stderr)
        return 1

    lnames = {l["name"] for l in target.get("labels", [])}
    other = "antigravity" if who == "claude" else "claude"

    conflicts: list[str] = []
    if "dang-lam" in lnames and other in lnames:
        conflicts.append(f"Issue #{issue_num} đang có nhãn `dang-lam` của `{other}`.")

    for f in want_files:
        for h in locks.get(f, []):
            if h["kind"] == "Issue" and h["num"] == issue_num:
                continue
            if h["who"] != who:
                conflicts.append(f"Tệp `{f}` đang bị khóa bởi {h['kind']} #{h['num']} ({h['who']}: {h['title']}).")

    if conflicts and not force:
        print("⛔ CHẶN TRÙNG VIỆC — không thể nhận Issue này ngay lúc này:", file=sys.stderr)
        for c in conflicts:
            print(f"   - {c}", file=sys.stderr)
        print("Hãy chọn Issue khác không trùng tệp, hoặc chờ bên kia gộp PR rồi thử lại (dùng --force nếu Minh đã đồng ý).", file=sys.stderr)
        return 2

    if not branch:
        branch = f"{who}/issue-{issue_num}"

    remove = [l for l in ("ban-giao", "cho-duyet", other) if l in lnames]
    add = [l for l in ("dang-lam", who) if l not in lnames]
    if add or remove:
        edit_labels(repo, issue_num, add, remove)

    now_vn = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%Y-%m-%d %H:%M GMT+7")
    who_title = "Claude" if who == "claude" else "Antigravity"
    fdisplay = ", ".join(want_files) if want_files else "(không sửa tệp code)"
    body = f"[NHẬN VIỆC] {who_title} | Nhánh: `{branch}` | Khóa tệp: {fdisplay}\nThời điểm: {now_vn}"
    post_comment(repo, issue_num, body)

    print(f"✅ Đã khóa Issue #{issue_num} cho {who_title} (nhánh `{branch}`, khóa: {fdisplay}).")
    return 0


def cmd_xong(repo: str, issue_num: int, pr_num: int) -> int:
    edit_labels(repo, issue_num, add=["cho-duyet"], remove=["dang-lam", "ban-giao"])
    post_comment(repo, issue_num, f"[ĐÃ MỞ PR] Pull Request #{pr_num} đã sẵn sàng chờ Minh duyệt gộp vào `main`.")
    print(f"✅ Đã chuyển Issue #{issue_num} sang `cho-duyet` (PR #{pr_num}).")
    return 0


def cmd_ban_giao(repo: str, issue_num: int, to_who: str, note: str) -> int:
    other = "antigravity" if to_who == "claude" else "claude"
    to_title = "Claude" if to_who == "claude" else "Antigravity"
    edit_labels(repo, issue_num, add=[to_who, "ban-giao"], remove=["dang-lam", "cho-duyet", other])
    post_comment(repo, issue_num, f"[BÀN GIAO → {to_title}] {note}")
    print(f"✅ Đã bàn giao Issue #{issue_num} sang {to_title} kèm nhãn `ban-giao`.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Bảng điều phối trực tiếp giữa Claude và Antigravity")
    ap.add_argument("-R", "--repo", default=DEFAULT_REPO, help=f"Kho GitHub (mặc định: {DEFAULT_REPO})")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("xem", help="Xem bảng việc đang làm, PR mở, tệp bị khóa và Issue chờ nhận")

    p_nhan = sub.add_parser("nhan", help="Nhận việc và khóa tệp trước khi sửa code")
    p_nhan.add_argument("issue", type=int, help="Số Issue")
    p_nhan.add_argument("who", choices=AGENTS, help="Bên nhận việc: claude hoặc antigravity")
    p_nhan.add_argument("files", help="Danh sách tệp dự kiến sửa, cách nhau bằng dấu phẩy (ví dụ: index.html,bang-gia.html)")
    p_nhan.add_argument("--nhanh", default="", help="Tên nhánh làm việc")
    p_nhan.add_argument("--force", action="store_true", help="Bỏ qua cảnh báo trùng tệp (chỉ dùng khi Minh yêu cầu)")

    p_xong = sub.add_parser("xong", help="Chuyển Issue sang cho-duyet sau khi đã mở PR")
    p_xong.add_argument("issue", type=int, help="Số Issue")
    p_xong.add_argument("pr", type=int, help="Số Pull Request")

    p_bg = sub.add_parser("ban-giao", help="Bàn giao Issue sang trợ lý còn lại")
    p_bg.add_argument("issue", type=int, help="Số Issue")
    p_bg.add_argument("to", choices=AGENTS, help="Bên nhận bàn giao: claude hoặc antigravity")
    p_bg.add_argument("note", help="Nội dung bàn giao ngắn gọn")

    args = ap.parse_args()
    cmd = args.cmd or "xem"
    if cmd == "xem":
        return cmd_xem(args.repo)
    if cmd == "nhan":
        return cmd_nhan(args.repo, args.issue, args.who, args.files, args.nhanh, args.force)
    if cmd == "xong":
        return cmd_xong(args.repo, args.issue, args.pr)
    if cmd == "ban-giao":
        return cmd_ban_giao(args.repo, args.issue, args.to, args.note)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
