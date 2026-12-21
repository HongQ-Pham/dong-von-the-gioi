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

  python3 scripts/phoi_hop.py phan-loai "<mo-ta-yeu-cau>"
      Gợi ý phân công theo thế mạnh (Claude, Antigravity, hoặc Dây chuyền 2 nhịp).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import unicodedata

DEFAULT_REPO = "HongQ-Pham/dong-von-the-gioi"
AGENTS = ("claude", "antigravity")
IGNORE_LOCK_FILES = {"NHAT-KY.md", ".gitattributes"}
IGNORE_LOCK_PREFIXES = ("docs/kiem-tra/", "nhat-ky/")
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


def _rest(path: str) -> list:
    """Gọi REST, gom mọi trang; mỗi phần tử in ra một dòng JSON nhờ --jq."""
    res = run_gh(["api", "--paginate", path, "--jq", ".[] | tojson"])
    return [json.loads(line) for line in (res.stdout or "").splitlines() if line.strip()]


def fetch_state(repo: str) -> tuple[list[dict], list[dict]]:
    """Đọc Issue và PR đang mở. Thử gh (GraphQL) trước; nếu môi trường chặn GraphQL
    (như máy của Claude) thì chuyển sang REST để hai bên luôn thấy cùng một bảng việc."""
    try:
        issues = gh_json([
            "issue", "list", "-R", repo, "--state", "open", "--limit", "100",
            "--json", "number,title,labels,comments,updatedAt",
        ])
        prs = gh_json([
            "pr", "list", "-R", repo, "--state", "open", "--limit", "50",
            "--json", "number,title,headRefName,files,updatedAt",
        ])
        return issues or [], prs or []
    except subprocess.CalledProcessError:
        pass
    issues = []
    for it in _rest(f"repos/{repo}/issues?state=open&per_page=100"):
        if it.get("pull_request"):
            continue
        labels = [{"name": l["name"]} for l in it.get("labels", [])]
        comments = []
        if any(l["name"] == "dang-lam" for l in labels):
            comments = [{"body": c.get("body", ""), "createdAt": c.get("created_at", "")}
                        for c in _rest(f"repos/{repo}/issues/{it['number']}/comments?per_page=100")]
        issues.append({"number": it["number"], "title": it["title"], "labels": labels,
                       "comments": comments, "updatedAt": it.get("updated_at", "")})
    prs = []
    for pr in _rest(f"repos/{repo}/pulls?state=open&per_page=50"):
        files = [{"path": f["filename"]} for f in _rest(f"repos/{repo}/pulls/{pr['number']}/files?per_page=100")]
        prs.append({"number": pr["number"], "title": pr["title"], "headRefName": pr["head"]["ref"],
                    "files": files, "updatedAt": pr.get("updated_at", "")})
    return issues, prs


LOCK_TTL_H = 48  # khóa Issue quá 48 giờ không gia hạn thì coi là hết hạn


def claim_expired(claim: dict | None) -> bool:
    if not claim or not claim.get("at"):
        return False
    try:
        at = dt.datetime.fromisoformat(claim["at"].replace("Z", "+00:00"))
    except ValueError:
        return False
    return (dt.datetime.now(dt.timezone.utc) - at).total_seconds() > LOCK_TTL_H * 3600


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
        if claim_expired(claim):
            continue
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
        exp = " ⏳ KHÓA HẾT HẠN (quá %d giờ) — không còn chặn, nên nhắc chủ việc gia hạn hoặc trả việc" % LOCK_TTL_H if claim_expired(claim) else ""
        print(f"   • #{iss['number']} [{who}] {iss['title']}{exp}")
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

    audits = [i for i in issues if any(l["name"] == "doi-soat" for l in i.get("labels", []))]
    if audits:
        print(f"\n6. VÒNG ĐỐI SOÁT ĐANG MỞ ({len(audits)}):")
        for iss in audits:
            st = consensus(fetch_comments(repo, iss["number"]))
            state = "THỐNG NHẤT ỔN, chờ Minh đóng" if st["done"] else "chờ đánh giá từ: " + ", ".join(st["waiting"])
            print(f"   • #{iss['number']} {iss['title']} — {state}")
            print(f"     Ai đang được chờ thì đọc Issue, sửa phần thuộc mình, rồi chạy: python3 scripts/phoi_hop.py danh-gia {iss['number']} <claude|antigravity> <on|loi> \"<ghi chú>\"")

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


# Chỉ nhận khi là dòng đầu của comment: nhắc lại cụm này giữa bài không phải là đánh giá.
VERDICT_RE = re.compile(r"\s*\[ĐÁNH GIÁ\]\s*(?P<who>Claude|Antigravity)\s*\|\s*(?P<v>ỔN|CÒN LỖI)", re.IGNORECASE)


def fetch_comments(repo: str, issue_num: int) -> list[dict]:
    return [{"body": c.get("body", ""), "at": c.get("created_at", "")}
            for c in _rest(f"repos/{repo}/issues/{issue_num}/comments?per_page=100")]


def consensus(comments: list[dict]) -> dict:
    """Lấy đánh giá mới nhất của mỗi bên.

    Thống nhất khi cả hai mới nhất đều ỔN và đều ghi sau lần CÒN LỖI cuối cùng của
    bất kỳ bên nào: ai đánh ỔN trước lần CÒN LỖI đó phải kiểm lại sau bản sửa.
    """
    last: dict[str, dict] = {}
    last_bad = -1
    for i, c in enumerate(comments):
        m = VERDICT_RE.match(c["body"] or "")
        if not m:
            continue
        ok = m.group("v").upper() == "ỔN"
        last[m.group("who").lower()] = {"ok": ok, "at": c["at"], "body": c["body"], "i": i}
        if not ok:
            last_bad = i
    waiting = [a for a in AGENTS if a not in last or last[a]["i"] <= last_bad]
    done = not waiting
    return {"last": last, "done": done, "waiting": waiting}


def cmd_danh_gia(repo: str, issue_num: int, who: str, verdict: str, note: str) -> int:
    who_title = "Claude" if who == "claude" else "Antigravity"
    v = "ỔN" if verdict == "on" else "CÒN LỖI"
    now_vn = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%Y-%m-%d %H:%M GMT+7")
    body = f"[ĐÁNH GIÁ] {who_title} | {v}\nThời điểm: {now_vn}\n\n{note}".rstrip()
    post_comment(repo, issue_num, body)
    st = consensus(fetch_comments(repo, issue_num))
    print(f"✅ Đã ghi đánh giá {v} của {who_title} vào Issue #{issue_num}.")
    print("🤝 HAI BÊN ĐÃ THỐNG NHẤT: ỔN." if st["done"] else f"⏳ Chưa thống nhất; đang chờ: {', '.join(st['waiting'])}.")
    return 0


def cmd_dong_thuan(repo: str, issue_num: int) -> int:
    st = consensus(fetch_comments(repo, issue_num))
    for a in AGENTS:
        x = st["last"].get(a)
        print(f"- {a}: " + ("chưa đánh giá" if not x else ("ỔN" if x["ok"] else "CÒN LỖI") + f" (lúc {x['at']})"))
    if st["done"]:
        print("🤝 THỐNG NHẤT: cả hai bên đều đánh giá ỔN.")
        return 0
    print(f"⏳ CHƯA THỐNG NHẤT. Cần đánh giá (lại) từ: {', '.join(st['waiting'])}.")
    return 3


def fold_vi(text: str) -> str:
    s = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")


CLAUDE_SIGNALS = (
    ("bctc", "BCTC"),
    ("bao cao tai chinh", "báo cáo tài chính"),
    ("dhdcd", "ĐHĐCĐ"),
    ("so lieu", "số liệu"),
    ("du lieu", "dữ liệu"),
    ("thu thap", "thu thập"),
    ("doi chieu", "đối chiếu"),
    ("nguon chinh thuc", "nguồn chính thức"),
    ("imf", "IMF"),
    ("world bank", "World Bank"),
    ("bis", "BIS"),
    ("oecd", "OECD"),
    ("unctad", "UNCTAD"),
    ("fdi", "FDI"),
    ("gdp", "GDP"),
    ("lam phat", "lạm phát"),
    ("vn30", "VN30"),
    ("ho so", "hồ sơ doanh nghiệp"),
    ("co dong", "cổ đông"),
    ("doanh thu", "doanh thu"),
    ("loi nhuan", "lợi nhuận"),
    ("kiem tra so", "kiểm tra số"),
    ("kiem chung", "kiểm chứng"),
    ("dung khong", "số có đúng không"),
    ("sai so", "số sai"),
    ("nguon", "nguồn số liệu"),
    ("vn-index", "VN-Index"),
    ("vnindex", "VN-Index"),
    ("chi so", "chỉ số"),
    ("ty gia", "tỷ giá"),
    ("lich", "lịch tự động"),
    ("hang ngay", "lịch tự động"),
    ("trai phieu", "trái phiếu"),
    ("no vay", "nợ vay"),
    ("so huu", "sở hữu"),
    ("cong thuc", "công thức"),
    ("mo hinh", "mô hình"),
    ("python", "Python"),
    ("scripts/", "scripts/"),
    ("tools/", "tools/"),
    ("data/", "data/"),
    (".json", "JSON"),
    (".py", "script .py"),
    ("cron", "cron/workflow"),
    ("workflow", "workflow"),
)

# Dấu hiệu "tính năng/trang mới": cần cả dữ liệu lẫn giao diện -> dây chuyền 2 nhịp
FEATURE_SIGNALS = (
    ("trang moi", "trang mới"),
    ("lam trang", "làm trang"),
    ("tinh nang", "tính năng mới"),
    ("so sanh", "trang so sánh"),
    ("bieu do", "biểu đồ"),
    ("song dong", "trình bày sống động"),
    ("dashboard", "dashboard"),
    ("ban do moi", "bản đồ mới"),
)

ANTIGRAVITY_SIGNALS = (
    ("giao dien", "giao diện"),
    ("ui", "UI"),
    ("ux", "UX"),
    ("thiet ke", "thiết kế"),
    ("dep", "thẩm mỹ"),
    ("an tuong", "ấn tượng thị giác"),
    ("danh bong", "đánh bóng UI"),
    ("css", "CSS"),
    ("mau sac", "màu sắc"),
    ("font", "typography/font"),
    ("bo cuc", "bố cục"),
    ("layout", "layout"),
    ("responsive", "responsive"),
    ("390", "di động 390px"),
    ("di dong", "di động"),
    ("dien thoai", "điện thoại"),
    ("mobile", "mobile"),
    ("trinh duyet", "trình duyệt thật"),
    ("browser", "browser"),
    ("chup anh", "chụp ảnh màn hình"),
    ("screenshot", "screenshot"),
    ("tren may", "kiểm thử trên máy thật"),
    ("hien thi", "hiển thị"),
    ("iphone", "iPhone"),
    ("android", "Android"),
    ("hieu ung", "hiệu ứng"),
    ("chuyen dong", "chuyển động"),
    ("kiem thu", "kiểm thử"),
    ("console", "Console"),
    ("fps", "FPS/độ mượt"),
    ("muot", "độ mượt"),
    ("3d", "địa cầu 3D"),
    ("dia cau", "địa cầu"),
    ("anh sang", "ánh sáng"),
    ("dong ho", "đồng hồ"),
    ("phim tat", "phím tắt"),
    ("favicon", "favicon"),
    ("seo", "SEO/chia sẻ"),
    ("chong chu", "lỗi chồng chữ"),
    ("tran ngang", "lỗi tràn khung"),
    ("tran khung", "lỗi tràn khung"),
    ("bang gia", "giao diện bảng giá"),
)


def match_signals(folded: str, signals: tuple[tuple[str, str], ...]) -> list[str]:
    found: list[str] = []
    for needle, label in signals:
        if "/" in needle or "." in needle:
            ok = needle in folded
        else:
            ok = bool(re.search(rf"(?<![a-z0-9]){re.escape(needle)}(?![a-z0-9])", folded))
        if ok and label not in found:
            found.append(label)
    return found


def cmd_phan_loai(text: str) -> int:
    folded = fold_vi(text)
    c_hits = match_signals(folded, CLAUDE_SIGNALS)
    a_hits = match_signals(folded, ANTIGRAVITY_SIGNALS)

    print(f"Yêu cầu: {text}\n")
    print(f"- Dấu hiệu thiên về Claude ({len(c_hits)}): {', '.join(c_hits) if c_hits else 'không rõ'}")
    print(f"- Dấu hiệu thiên về Antigravity ({len(a_hits)}): {', '.join(a_hits) if a_hits else 'không rõ'}\n")

    f_hits = match_signals(folded, FEATURE_SIGNALS)
    if f_hits:
        print(f"- Dấu hiệu tính năng mới ({len(f_hits)}): {', '.join(f_hits)}\n")
    two_step = bool(f_hits) or (c_hits and a_hits and max(len(c_hits), len(a_hits)) < 2 * min(len(c_hits), len(a_hits)))
    if not two_step and c_hits and a_hits:
        # Một bên áp đảo (gấp đôi trở lên): giao cho bên đó, bên kia chỉ hỗ trợ nếu cần
        if len(c_hits) >= 2 * len(a_hits):
            a_hits = []
        else:
            c_hits = []
    if two_step:
        print("👉 Gợi ý phân công: DÂY CHUYỀN 2 NHỊP (Claude → Antigravity)")
        print("   • Nhịp 1 [claude]: thu thập số liệu chính thức, tạo/cập nhật JSON & script, dựng khung chạy được → mở PR và bàn giao.")
        print("   • Nhịp 2 [antigravity]: sau khi Nhịp 1 xong, kiểm thử trên trình duyệt thật (1440px & 390px), đánh bóng UI/UX, kiểm tra Console → mở PR hoàn thiện.")
        print("   • Lưu ý: KHÔNG sửa song song cùng một tệp HTML/JS; dùng `phoi_hop.py ban-giao` để chuyển nhịp.")
    elif c_hits:
        print("👉 Gợi ý phân công: CLAUDE (nhãn `claude`)")
        print("   • Lý do: thuộc thế mạnh nghiên cứu số liệu gốc/BCTC, cấu trúc JSON, script Python và logic mô hình.")
    elif a_hits:
        print("👉 Gợi ý phân công: ANTIGRAVITY (nhãn `antigravity`)")
        print("   • Lý do: thuộc thế mạnh trình duyệt thật, thiết kế UI/UX, responsive 390px, tương tác 3D và kiểm thử trực quan.")
    else:
        print("👉 Chưa đủ tín hiệu để phân loại tự động.")
        print("   • Chạy `python3 scripts/phoi_hop.py` để xem ai đang rảnh và không đụng tệp khóa, hoặc hỏi Minh xác nhận.")
    print("\n(Đây là gợi ý theo từ khóa; Minh là người quyết cuối cùng.)")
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

    p_pl = sub.add_parser("phan-loai", help="Phân loại yêu cầu theo thế mạnh Claude / Antigravity / 2 nhịp")
    p_pl.add_argument("text", help="Mô tả yêu cầu của Minh")

    p_dg = sub.add_parser("danh-gia", help="Ghi đánh giá ỔN / CÒN LỖI vào Issue đối soát")
    p_dg.add_argument("issue", type=int)
    p_dg.add_argument("who", choices=AGENTS)
    p_dg.add_argument("verdict", choices=("on", "loi"), help="on = ỔN, loi = CÒN LỖI")
    p_dg.add_argument("note", nargs="?", default="", help="Chi tiết: lỗi gì, tệp nào, bên nào sửa")

    p_dt = sub.add_parser("dong-thuan", help="Kiểm tra hai bên đã thống nhất ỔN chưa (mã thoát 0 = thống nhất)")
    p_dt.add_argument("issue", type=int)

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
    if cmd == "danh-gia":
        return cmd_danh_gia(args.repo, args.issue, args.who, args.verdict, args.note)
    if cmd == "dong-thuan":
        return cmd_dong_thuan(args.repo, args.issue)
    if cmd == "phan-loai":
        return cmd_phan_loai(args.text)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
