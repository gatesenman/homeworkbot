#!/usr/bin/env python3
"""Runtime tests of production homeworkbot modules (stdlib unittest, no pytest)."""
from __future__ import annotations

import unittest
from homeworkbot.parser import Message, accept, is_teacher, name_matches_teacher

def msg(**kw):
    defaults = dict(sender="王小明", text="今天数学作业：练习册P3", group="1001", user_id="88",
                    nickname="王小明", card="王小明")
    defaults.update(kw)
    return Message(**defaults)

class TeacherMatchTests(unittest.TestCase):
    def test_full_teacher_name_still_matches_class_prefix(self):
        self.assertTrue(name_matches_teacher("三年二班王老师", "王老师"))
        self.assertTrue(name_matches_teacher("王老师", "王老师"))
        self.assertTrue(is_teacher(msg(card="【班主任】王老师", nickname="", sender=""), ["王老师"]))

    def test_short_surname_does_not_match_a_student(self):
        self.assertFalse(name_matches_teacher("王小明", "王"))
        self.assertFalse(is_teacher(msg(card="王小明", nickname="王小明", sender="王小明", user_id="88"), ["王"]))
        # A one-character teacher name only matches that exact card.
        self.assertTrue(name_matches_teacher("王", "王"))

    def test_qq_number_still_matches_exactly(self):
        self.assertTrue(is_teacher(msg(user_id="10086", card="同学"), ["10086"]))
        self.assertFalse(is_teacher(msg(user_id="10086", card="同学"), ["100"]))

    def test_student_message_is_not_accepted_as_homework(self):
        cfg = {"qq_group_ids": ["1001"], "teachers": ["王老师"], "homework_keywords": ["作业"], "require_keyword": True}
        self.assertFalse(accept(msg(card="王小明", nickname="王小明", sender="王小明"), cfg))
        self.assertTrue(accept(msg(card="王老师", nickname="王老师", sender="王老师"), cfg))

if __name__ == "__main__":
    unittest.main()


from homeworkbot.parser import is_homework  # noqa: E402


class HomeworkKeywordTests(unittest.TestCase):
    def test_empty_keyword_does_not_accept_every_message(self):
        text = "今天下午班委开会，请同学准时到教室。"
        self.assertFalse(is_homework(text, ["", "  ", None] if False else ["", "  "]))
        self.assertFalse(is_homework(text, []))
        self.assertFalse(accept(msg(text=text, card="王老师", nickname="王老师", sender="王老师"),
                                {"qq_group_ids": ["1001"], "teachers": ["王老师"],
                                 "homework_keywords": ["", "  "], "require_keyword": True}))

    def test_real_keyword_still_detects_homework(self):
        self.assertTrue(is_homework("今天数学作业：练习册P3", ["作业"]))
        self.assertFalse(is_homework("好", ["作业"]))


import json, os, tempfile
from pathlib import Path
from homeworkbot.parser import SeenStore  # noqa: E402


class SeenStoreTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self._tmp.name, "seen.json")

    def tearDown(self):
        self._tmp.cleanup()

    def test_same_text_in_two_groups_is_not_one_event(self):
        a = msg(group="1001", message_id="", text="今天数学作业：练习册P3", sender="王老师")
        b = msg(group="1002", message_id="", text="今天数学作业：练习册P3", sender="王老师")
        self.assertNotEqual(a.key, b.key)
        store = SeenStore(self.path)
        store.add_msg(a)
        self.assertTrue(store.is_dup(a))
        self.assertFalse(store.is_dup(b))

    def test_message_id_key_still_dedups_in_the_same_group(self):
        a = msg(group="1001", message_id="99")
        store = SeenStore(self.path)
        store.add_msg(a)
        self.assertTrue(SeenStore(self.path).is_dup(msg(group="1001", message_id="99", text="other")))

    def test_save_is_atomic_and_does_not_leave_tmp(self):
        store = SeenStore(self.path)
        store.add_msg(msg(message_id="1", text="今天数学作业：练习册P3"))
        self.assertFalse(os.path.exists(self.path + ".tmp"))
        leftover = self.path + ".tmp"
        Path(leftover).write_text("PARTIAL", encoding="utf-8")
        store.add_msg(msg(message_id="2", text="今天语文作业：背诵课文"))
        self.assertFalse(os.path.exists(leftover))
        data = json.loads(Path(self.path).read_text(encoding="utf-8"))
        self.assertEqual(len(data["keys"]), 2)


from homeworkbot.storage import save_attachments  # noqa: E402


class AttachmentPathTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name
        self.src = os.path.join(self.root, "photo.png")
        Path(self.src).write_bytes(b"PNGDATA")

    def tearDown(self):
        self._tmp.cleanup()

    def test_dotdot_name_cannot_escape_the_attachments_folder(self):
        folder = os.path.join(self.root, "out")
        rel = save_attachments([{"path": self.src, "name": ".."}], folder, "2026-12-03")
        self.assertEqual(len(rel), 1)
        self.assertTrue(rel[0].startswith("attachments/2026-12-03/"))
        self.assertNotIn("..", rel[0].split("/")[-1])
        dest = os.path.join(folder, rel[0])
        self.assertTrue(os.path.isfile(dest))
        self.assertTrue(os.path.abspath(dest).startswith(os.path.abspath(os.path.join(folder, "attachments", "2026-12-03")) + os.sep))
        self.assertEqual(Path(dest).read_bytes(), b"PNGDATA")
        # The output folder itself is not overwritten.
        self.assertTrue(os.path.isdir(folder))

    def test_normal_names_are_still_saved(self):
        folder = os.path.join(self.root, "out")
        rel = save_attachments([{"path": self.src, "name": "课堂练习.png"}], folder, "2026-12-03")
        self.assertTrue(rel[0].endswith("课堂练习.png") or "课堂练习" in rel[0])
        self.assertTrue(os.path.isfile(os.path.join(folder, rel[0])))


from homeworkbot.config import parse_webhooks, validate_webhook_url  # noqa: E402
from homeworkbot.formatter import extract_json, format_homework  # noqa: E402


class WebhookAndLlmJsonTests(unittest.TestCase):
    def test_parse_webhooks_rejects_non_wecom_http_urls(self):
        hooks = parse_webhooks([
            "家庭群|https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=abc",
            "https://evil.example/cgi-bin/webhook/send?key=abc",
            "http://127.0.0.1/steal",
            "垃圾行",
        ])
        self.assertEqual(len(hooks), 1)
        self.assertEqual(hooks[0][0], "家庭群")
        self.assertTrue(hooks[0][1].startswith("https://qyapi.weixin.qq.com/"))
        ok, reason = validate_webhook_url("https://evil.example/cgi-bin/webhook/send?key=abc")
        self.assertFalse(ok)
        self.assertIn("qyapi.weixin.qq.com", reason)

    def test_extract_json_uses_the_first_complete_object(self):
        self.assertEqual(extract_json('前言 {"a": 1} 后记 {"b": 2}'), {"a": 1})
        self.assertEqual(extract_json('```json\n{"a": 1}\n```'), {"a": 1})
        with self.assertRaises(ValueError):
            extract_json("没有对象")

    def test_llm_fallback_still_works_when_json_is_missing(self):
        class Boom:
            def post(self, *a, **k):
                class R:
                    def raise_for_status(self): pass
                    def json(self): return {"choices": [{"message": {"content": "好的，已整理，但没有 JSON"}}]}
                return R()
        r = format_homework("语文作业：背诵古诗", "王老师",
                            {"api_key": "k", "api_base_url": "https://example.com/v1",
                             "model": "x", "max_retries": 1},
                            today="2026-12-03", log=lambda *a, **k: None, session=Boom(), sleep=lambda s: None)
        self.assertEqual(r["subject"], "语文")
        self.assertTrue(any("背诵" in i for i in r["items"]))
