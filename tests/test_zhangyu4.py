import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_zhangyu4 import SET_NAMES, SET_TITLE_RE


def test_zhangyu4_structure_and_answers():
    data = json.loads((ROOT / "张宇四套卷" / "questions.json").read_text(encoding="utf-8"))
    assert data["total_questions"] == 88
    assert len(data["chapters"]) == 4
    uids = set()
    keyed = 0
    for set_index, chapter in enumerate(data["chapters"], 1):
        questions = chapter["questions"]
        assert chapter["question_count"] == 22
        assert chapter["name"] == f"第{SET_NAMES[set_index - 1]}套"
        assert [q["qnum"] for q in questions] == list(range(1, 23))
        assert [q["type"] for q in questions[:16]] == ["选择题"] * 10 + ["填空题"] * 6
        assert all(q["type"] in {"计算题", "证明题"} for q in questions[16:])
        # 每套 4 页：封面在 4k-3，题目页为 4k-2..4k
        assert {q["page"] for q in questions} <= set(range(4 * set_index - 2, 4 * set_index + 1))
        assert [q["page"] for q in questions] == sorted(q["page"] for q in questions)
        assert {q["printed_page"] for q in questions} == {1, 2, 3}
        for q in questions:
            assert q["uid"] not in uids
            uids.add(q["uid"])
            assert q["has_image"] is False and q["image_ref"] is None
            assert (ROOT / "张宇四套卷" / "math-bank" / q["answer_ref"]).is_file()
            if q["qnum"] <= 10:
                keyed += 1
                assert q["answer_structured"]["judge_mode"] == "choice_exact"
                assert q["answer_structured"]["canonical"] in "ABCD"
    assert keyed == 40
    all_questions = [q for chapter in data["chapters"] for q in chapter["questions"]]
    assert sum(q["type"] == "计算题" for q in all_questions) == 18
    assert sum(q["type"] == "证明题" for q in all_questions) == 6
    assert sum(bool(q["sub_questions"]) for q in all_questions) == 10


def test_zhangyu4_answer_keys_match_answer_booklet():
    data = json.loads((ROOT / "张宇四套卷" / "questions.json").read_text(encoding="utf-8"))
    expected = {
        "第一套": "ABBDCADCBC",
        "第二套": "BCCABBDACD",
        "第三套": "DBDCAABCAD",
        "第四套": "BDDADCCACB",
    }
    for chapter in data["chapters"]:
        keys = "".join(q["answer_structured"]["canonical"] for q in chapter["questions"][:10])
        assert keys == expected[chapter["name"]]


def test_zhangyu4_set_title_regex_accepts_four_sets():
    text = "\n".join(
        f"# 数学（二）预测卷（{name}）试题答案及评分参考" for name in SET_NAMES
    )
    assert "".join(match.group(1) for match in SET_TITLE_RE.finditer(text)) == "一二三四"
