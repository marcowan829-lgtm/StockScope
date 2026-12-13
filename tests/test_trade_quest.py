"""Trade Quest is a Learn-only step-by-step game; it never touches live market pages."""
import sys

from streamlit.testing.v1 import AppTest

from conftest import ROOT


def assert_clean(app):
    assert not app.exception, [item.message for item in app.exception]


def _open_quest():
    app = AppTest.from_file(str(ROOT / "learn/app.py"), default_timeout=30)
    app.session_state["main_nav"] = "Trade Quest"
    app.run()
    assert_clean(app)
    return app


def _step(app):
    return app.session_state["trade_quest"]["step"]


def test_intro_shows_disclaimer_and_start():
    app = _open_quest()
    markdown = "\n".join(item.value for item in app.markdown)
    assert "<h1>Trade Quest</h1>" in markdown
    assert any("not a licensed broker" in item.value for item in app.caption)
    assert app.button(key="tqb_start")


def test_next_stays_locked_until_the_question_is_answered():
    app = _open_quest()
    app.button(key="tqb_start").click().run()
    assert _step(app) == 1
    assert app.button(key="tqb_next_1").disabled
    app.segmented_control(key="tq_account").set_value("no").run()
    assert_clean(app)
    assert app.button(key="tqb_next_1").disabled
    for key in ("tq_setup_broker", "tq_setup_kyc", "tq_setup_bank", "tq_setup_fees"):
        app.checkbox(key=key).check()
    app.run()
    assert not app.button(key="tqb_next_1").disabled


def test_full_quest_records_a_practice_order():
    app = _open_quest()
    app.button(key="tqb_start").click().run()
    app.segmented_control(key="tq_account").set_value("yes").run()
    app.button(key="tqb_next_1").click().run()
    assert _step(app) == 2

    app.segmented_control(key="tq_research").set_value("none").run()
    assert app.button(key="tqb_next_2").disabled
    for key in ("tq_res_business", "tq_res_news", "tq_res_trend", "tq_res_risk"):
        app.checkbox(key=key).check()
    app.run()
    app.button(key="tqb_next_2").click().run()
    assert _step(app) == 3

    app.segmented_control(key="tq_plan_hold").set_value("months").run()
    app.text_input(key="tq_plan_why").input("Practise a first small order.").run()
    app.button(key="tqb_next_3").click().run()
    assert _step(app) == 4

    app.segmented_control(key="tq_order").set_value("limit").run()
    assert_clean(app)
    app.button(key="tqb_next_4").click().run()
    assert _step(app) == 5
    assert_clean(app)

    assert app.button(key="tqb_submit").disabled
    for key in ("tq_cf_side", "tq_cf_qty", "tq_cf_price", "tq_cf_fees", "tq_cf_loss"):
        app.checkbox(key=key).check()
    app.run()
    app.button(key="tqb_submit").click().run()
    assert_clean(app)
    assert _step(app) == 6
    assert "Trade Quest" in app.session_state["completed_lessons"]
    assert any("Practice order submitted" in item.value for item in app.success)


def test_going_back_keeps_earlier_answers():
    app = _open_quest()
    app.button(key="tqb_start").click().run()
    app.segmented_control(key="tq_account").set_value("yes").run()
    app.button(key="tqb_next_1").click().run()
    app.button(key="tqb_back_2").click().run()
    assert_clean(app)
    assert _step(app) == 1
    assert app.segmented_control(key="tq_account").value == "yes"
    assert not app.button(key="tqb_next_1").disabled


def test_lesson_link_keeps_quest_progress():
    app = _open_quest()
    app.button(key="tqb_start").click().run()
    app.segmented_control(key="tq_account").set_value("yes").run()
    app.button(key="tqb_next_1").click().run()
    app.segmented_control(key="tq_research").set_value("none").run()
    app.button(key="tqb_lesson04").click().run()
    assert_clean(app)
    assert app.session_state["main_nav"] == "04 Researching a Company"
    assert _step(app) == 2


def test_home_and_orders_lesson_open_trade_quest():
    app = AppTest.from_file(str(ROOT / "learn/app.py"), default_timeout=30).run()
    assert_clean(app)
    app.button(key="home_open_trade_quest").click().run()
    assert_clean(app)
    assert app.session_state["main_nav"] == "Trade Quest"

    app.session_state["main_nav"] = "03 How Orders Work"
    app.run()
    assert_clean(app)
    app.button(key="play_trade_quest_from_orders").click().run()
    assert_clean(app)
    assert app.session_state["main_nav"] == "Trade Quest"
    assert "How Orders Work" in app.session_state["completed_lessons"]


def test_embedded_learn_imports_trade_quest_from_the_learn_folder():
    sys.modules.pop("trade_quest", None)
    app = AppTest.from_file(str(ROOT / "dashboard/app.py"), default_timeout=45).run()
    app.button(key="open_study_path").click().run()
    app.button(key="study_lesson_0").click().run()
    assert_clean(app)
    markup = "\n".join(item.value for item in app.markdown)
    assert "<h1>Learning Home</h1>" in markup
    assert app.button(key="home_open_trade_quest")


def test_home_gate_opens_account_and_trade_paths():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py"), default_timeout=45).run()
    assert_clean(app)
    assert app.button(key="home_gate_account")
    assert app.button(key="home_gate_trade")
    app.button(key="home_gate_account").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Lesson"
    assert app.session_state["main_nav"] == "Trade Quest"
    app.button(key="back_to_markets").click().run()
    app.button(key="home_gate_trade").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Lesson"
    assert app.session_state["main_nav"] == "Practice Challenge"
    assert app.pills(key="nav_pills").options == [
        "Home", "Market Overview", "Screener", "Stock Research",
    ]


def test_practice_challenge_locks_until_trade_quest_is_cleared():
    app = AppTest.from_file(str(ROOT / "learn/app.py"), default_timeout=30)
    app.session_state["main_nav"] = "Practice Challenge"
    app.run()
    assert_clean(app)
    markdown = "\n".join(item.value for item in app.markdown)
    assert "Practice Challenge" in markdown
    assert app.button(key="practice_level_0")
    assert app.button(key="practice_level_01").disabled
    app.session_state["completed_lessons"] = ["Trade Quest"]
    app.run()
    assert_clean(app)
    assert not app.button(key="practice_level_01").disabled
    app.button(key="practice_level_0").click().run()
    assert_clean(app)
    assert app.session_state["main_nav"] == "Trade Quest"


def test_study_path_opens_trade_quest_without_changing_markets():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py"), default_timeout=45).run()
    assert_clean(app)
    app.button(key="open_study_path").click().run()
    assert app.button(key="study_lesson_6").label.endswith("Trade Quest")
    app.button(key="study_lesson_6").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Lesson"
    assert app.session_state["main_nav"] == "Trade Quest"
    markdown = "\n".join(item.value for item in app.markdown)
    assert "<h1>Trade Quest</h1>" in markdown
    app.button(key="back_to_markets").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Home"
    assert app.pills(key="nav_pills").options == [
        "Home", "Market Overview", "Screener", "Stock Research",
    ]
