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
