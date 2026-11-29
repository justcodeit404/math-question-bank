import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_home_stats_script_stamp_matches_stats_js():
    """stats.js 无 Cache-Control 且文件名固定，首页必须带内容戳才会拿到新册统计。"""
    stats = ROOT / "stats.js"
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    match = re.search(r'src="stats\.js\?v=([0-9a-f]{8})"', html)
    assert match, "首页 stats.js 引用缺少版本戳"
    assert match.group(1) == hashlib.sha256(stats.read_bytes()).hexdigest()[:8]
