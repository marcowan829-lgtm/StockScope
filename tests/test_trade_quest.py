"""Trade Quest is a Learn-only branching game; it never touches live market pages."""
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


def test_trade_quest_intro_renders_disclaimer_and_start():
    app = _open_quest()
    markdown = "\n".join(item.value for item in app.markdown)
    assert "<h1>Trade Quest</h1>" in markdown
    assert "student learning project" in " ".join(
        item.value for item in app.info
    ).lower() or any("student" in (item.value or "").lower() for item in app.info)
    assert app.button(key="tq_start")
    assert app.session_state["nav"] != "Home" if "nav" in app.session_state else True


def test_trade_quest_happy_path_records_a_practice_order():
    app = _open_quest()
    app.button(key="tq_start").click().run()
    assert_clean(app)
    app.button(key="tq_q1_yes").click().run()
    app.button(key="tq_tip_next").click().run()
    app.button(key="tq_q2_yes").click().run()
    app.button(key="tq_q3_yes").click().run()
    app.button(key="tq_ord_mkt").click().run()
    app.button(key="tq_order_next").click().run()
    assert_clean(app)
    for key in ("tq_cf_side", "tq_cf_qty", "tq_cf_price", "tq_cf_fees", "tq_cf_loss"):
        app.checkbox(key=key).check()
    app.run()
    assert_clean(app)
    app.button(key="tq_cf_submit").click().run()
    assert_clean(app)
    assert "Trade Quest" in app.session_state["completed_lessons"]
    assert app.session_state["trade_quest"]["node"] == "submitted"
    assert any("Practice order recorded" in (item.value or "") for item in app.success)


def test_trade_quest_no_account_branch_requires_setup_checks():
    app = _open_quest()
    app.button(key="tq_start").click().run()
    app.button(key="tq_q1_no").click().run()
    assert_clean(app)
    assert app.button(key="tq_setup_next").disabled
    for key in ("tq_setup_broker", "tq_setup_kyc", "tq_setup_bank", "tq_setup_fees"):
        app.checkbox(key=key).check()
    app.run()
    assert_clean(app)
    assert not app.button(key="tq_setup_next").disabled
    app.button(key="tq_setup_next").click().run()
    assert_clean(app)
    assert app.button(key="tq_tip_next")


def test_trade_quest_research_pause_can_continue():
    app = _open_quest()
    app.button(key="tq_start").click().run()
    app.button(key="tq_q1_yes").click().run()
    app.button(key="tq_tip_next").click().run()
    app.button(key="tq_q2_no").click().run()
    assert_clean(app)
    app.button(key="tq_research_continue").click().run()
    assert_clean(app)
    assert app.button(key="tq_q3_yes")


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


def test_trade_quest_drawer_opens_from_dashboard_without_changing_markets():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py"), default_timeout=45).run()
    assert_clean(app)
    assert app.pills(key="nav_pills").options == [
        "Home", "Market Overview", "Screener", "Stock Research",
    ]
    app.button(key="open_study_path").click().run()
    app.button(key="study_lesson_6").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Lesson"
    assert app.session_state["main_nav"] == "Trade Quest"
    markdown = "\n".join(item.value for item in app.markdown)
    assert "<h1>Trade Quest</h1>" in markdown
    app.button(key="back_to_markets").click().run()
    assert_clean(app)
    assert app.session_state["nav"] == "Home"
    assert app.pills(key="nav_pills").value == "Home"
    assert app.pills(key="nav_pills").options == [
        "Home", "Market Overview", "Screener", "Stock Research",
    ]
