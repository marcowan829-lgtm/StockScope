"""Interactive pre-trade checklist game for the learning course.

This is a branching teaching simulation. It never contacts a broker and never
places a real order. The live market dashboard is unchanged.
"""
from __future__ import annotations

from pathlib import Path
import sys

import streamlit as st

_dashboard = str(Path(__file__).resolve().parents[1] / "dashboard")
if _dashboard not in sys.path:
    sys.path.insert(0, _dashboard)

from i18n import t


QUEST_KEY = "trade_quest"


def _state() -> dict:
    blob = st.session_state.setdefault(
        QUEST_KEY,
        {
            "node": "intro",
            "order_type": None,
            "plan_text": "",
            "log": [],
        },
    )
    blob.setdefault("node", "intro")
    blob.setdefault("order_type", None)
    blob.setdefault("plan_text", "")
    blob.setdefault("log", [])
    return blob


def _go(node: str, *, order_type: str | None = None) -> None:
    state = _state()
    state["node"] = node
    if order_type:
        state["order_type"] = order_type
    state["log"].append(node)
    st.rerun()


def _reset() -> None:
    st.session_state[QUEST_KEY] = {
        "node": "intro",
        "order_type": None,
        "plan_text": "",
        "log": [],
    }
    for key in list(st.session_state.keys()):
        if str(key).startswith("tq_"):
            del st.session_state[key]
    st.session_state.pop("tq_celebrated", None)
    st.rerun()


def _open_lesson(page: str) -> None:
    st.session_state["_nav_request"] = page
    st.rerun()


def _stage_index(node: str) -> int:
    mapping = {
        "intro": 0,
        "q1": 1,
        "setup_account": 1,
        "practice_tip": 1,
        "q2": 2,
        "research_pause": 2,
        "q3": 3,
        "plan_pause": 3,
        "q4": 4,
        "order_detail": 4,
        "q5": 5,
        "submitted": 5,
    }
    return mapping.get(node, 0)


def _word(term: str, meaning: str) -> None:
    with st.expander(t('What does "{term}" mean?', term=t(term)), icon=":material/menu_book:"):
        st.write(t(meaning))


def _disclaimer() -> None:
    st.info(
        t(
            "StockScope is a student learning project. We are not a licensed broker "
            "or adviser. Nothing here is a recommendation to buy or sell. No real "
            "order is sent."
        ),
        icon=":material/verified_user:",
        title=t("Student project · not a broker"),
    )


def _progress(node: str) -> None:
    stage = _stage_index(node)
    st.progress(stage / 5, text=t("Quest progress: step {n} of 5", n=min(stage, 5)))


def _choice_row(options: list[tuple[str, str, str]]) -> None:
    cols = st.columns(len(options))
    for col, (label, node, key) in zip(cols, options):
        with col:
            if st.button(t(label), key=key, width="stretch"):
                _go(node)


def render_trade_quest() -> None:
    state = _state()
    node = state["node"]

    st.markdown(
        f"""
        <div class="hero">
          <div class="eyebrow">{t("GAME · BEFORE YOU CLICK BUY")}</div>
          <h1>{t("Trade Quest")}</h1>
          <p>{t("Walk through the same questions a careful beginner should ask before placing an order. Each choice opens a short explanation and a plain-language word card.")}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _disclaimer()
    _progress(node)

    if node == "intro":
        _render_intro()
    elif node == "q1":
        _render_q1()
    elif node == "setup_account":
        _render_setup_account()
    elif node == "practice_tip":
        _render_practice_tip()
    elif node == "q2":
        _render_q2()
    elif node == "research_pause":
        _render_research_pause()
    elif node == "q3":
        _render_q3()
    elif node == "plan_pause":
        _render_plan_pause()
    elif node == "q4":
        _render_q4()
    elif node == "order_detail":
        _render_order_detail()
    elif node == "q5":
        _render_q5()
    elif node == "submitted":
        _render_submitted()
    else:
        _render_intro()

    st.caption(t("Replay any time. Your answers stay in this browser session only."))


def _render_intro() -> None:
    st.subheader(t("Your mission"))
    st.write(
        t(
            "Pretend you are about to place a first practice order. The game will "
            "stop you if a step is missing — that pause is the lesson."
        )
    )
    left, right = st.columns(2)
    with left:
        st.markdown("**" + t("You will practise") + "**")
        st.write(t("1. Broker account readiness"))
        st.write(t("2. Basic research on the company"))
        st.write(t("3. A written trading plan"))
        st.write(t("4. Choosing an order type"))
        st.write(t("5. A final confirmation checklist"))
    with right:
        st.markdown("**" + t("You will not") + "**")
        st.write(t("Connect to a real broker"))
        st.write(t("Spend real money"))
        st.write(t("Get a guaranteed profit"))
        st.write(t("Receive personalised investment advice"))
    if st.button(t("Start the quest"), key="tq_start", type="primary", width="stretch", icon=":material/play_arrow:"):
        _go("q1")


def _render_q1() -> None:
    st.subheader(t("Step 1 · Do you already have a compliant brokerage account?"))
    st.write(
        t(
            "A brokerage account is an account at a firm that is allowed to take "
            "stock orders for you. “Compliant” means the firm is regulated and you "
            "have finished its identity checks."
        )
    )
    _word(
        "Brokerage account",
        "An account used to buy and sell stocks through a regulated firm. "
        "It is not your everyday bank account, though the two can be linked.",
    )
    _word(
        "Regulated broker",
        "A firm that is licensed to handle client orders in its market. "
        "In Hong Kong, check the SFC public register. In the US, check SEC / FINRA. "
        "Always verify on the official site, not from a chat-group link.",
    )
    _choice_row([
        ("No — I need to set this up", "setup_account", "tq_q1_no"),
        ("Yes — I already have one", "practice_tip", "tq_q1_yes"),
    ])


def _render_setup_account() -> None:
    st.subheader(t("Set up the account first"))
    st.write(t("Tick each item when you understand it. This is a rehearsal, not an application form."))
    items = [
        ("tq_setup_broker", t("Choose a regulated broker"), t("Look up the firm on the official regulator website.")),
        ("tq_setup_kyc", t("Open an account and complete identity verification"), t("This KYC step is how the firm checks you are a real person.")),
        ("tq_setup_bank", t("Link your bank account"), t("This is how cash moves in and out. Only use your own account.")),
        ("tq_setup_fees", t("Understand the fee structure"), t("Commissions, spreads, FX fees and inactivity fees all reduce your result.")),
    ]
    ready = True
    for key, label, help_text in items:
        checked = st.checkbox(label, key=key, help=help_text)
        ready = ready and bool(checked)
    _word("KYC", "Know Your Customer: the identity documents a regulated firm must collect before it can open an account.")
    _word("Fee structure", "The list of charges the broker takes. A $0 commission can still hide a wide bid-ask spread or FX cost.")
    if st.button(t("I have reviewed these steps"), key="tq_setup_next", type="primary", width="stretch", disabled=not ready):
        _go("practice_tip")
    if st.button(t("Back"), key="tq_setup_back"):
        _go("q1")


def _render_practice_tip() -> None:
    st.subheader(t("Tip · Practise before you use real size"))
    st.success(
        t(
            "A simulator, a paper-trading account, or a very small first order "
            "lets you see how fills, fees and emotions feel — without risking money you cannot afford to lose."
        ),
        icon=":material/school:",
    )
    _word(
        "Simulator / paper trading",
        "A practice mode that uses live or delayed prices but no real money. "
        "Fills can look cleaner than in a real market, so treat it as rehearsal, not proof.",
    )
    if st.button(t("Continue to research"), key="tq_tip_next", type="primary", width="stretch"):
        _go("q2")


def _render_q2() -> None:
    st.subheader(t("Step 2 · Have you done some basic research on this stock?"))
    st.write(t("At minimum: what the company does, recent news, the general price trend, and a few official facts."))
    _word(
        "Basic research",
        "A short, evidence-based picture: the business model, latest results or news, "
        "and where the price has been. It is not a hot tip and it is not a full valuation.",
    )
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button(t("Not at all — I should review first"), key="tq_q2_no", width="stretch"):
            _go("research_pause")
    with col_b:
        if st.button(t("Somewhat familiar"), key="tq_q2_yes", type="primary", width="stretch"):
            _go("q3")


def _render_research_pause() -> None:
    st.subheader(t("Pause · Gather a few facts, then come back"))
    st.warning(
        t(
            "Buying a name you cannot describe is guessing. Open Lesson 04 to practise "
            "reading a company, then return to this quest."
        )
    )
    st.write(t("A 10-minute review can include:"))
    st.write(t("• What the company sells"))
    st.write(t("• One recent official announcement"))
    st.write(t("• Whether the price has been rising, falling or moving sideways"))
    st.write(t("• One risk you still do not understand"))
    if st.button(t("Open Lesson 04 · Researching a Company"), key="tq_open_l04", type="primary", width="stretch"):
        _open_lesson("04 Researching a Company")
    if st.button(t("I have reviewed — continue"), key="tq_research_continue", width="stretch"):
        _go("q3")
    if st.button(t("Back"), key="tq_research_back"):
        _go("q2")


def _render_q3() -> None:
    st.subheader(t("Step 3 · Have you clearly thought through your trading plan?"))
    st.write(t("Write three things: what you might buy, how long you can hold, and the largest loss you can accept."))
    _word(
        "Trading plan",
        "A short written rule made before you click buy. It names the idea, the holding period, "
        "and the loss you will not exceed. A plan is not a prediction.",
    )
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button(t("Not yet — I should write it down"), key="tq_q3_no", width="stretch"):
            _go("plan_pause")
    with col_b:
        if st.button(t("Yes — I have a plan"), key="tq_q3_yes", type="primary", width="stretch"):
            _go("q4")


def _render_plan_pause() -> None:
    st.subheader(t("Write a one-screen plan"))
    st.write(t("Keep it plain. If you cannot write it, you are not ready to click buy."))
    plan = st.text_area(
        t("My practice plan"),
        key="tq_plan_box",
        height=140,
        placeholder=t("Example: I am practising a buy of Demo Co for learning only. I will hold at most 1 month. I will stop if I am down 10%."),
    )
    _state()["plan_text"] = plan or ""
    enough = len((plan or "").strip()) >= 20
    if st.button(t("Save plan and continue"), key="tq_plan_next", type="primary", width="stretch", disabled=not enough):
        _go("q4")
    if st.button(t("Back"), key="tq_plan_back"):
        _go("q3")


def _render_q4() -> None:
    st.subheader(t("Step 4 · Which order type do you want to use?"))
    st.write(t("An order type is the instruction you give the broker about speed versus price control."))
    _word(
        "Order type",
        "The rule that tells a broker how to handle your instruction. Common beginner types are market, limit and some conditional orders.",
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**" + t("Market order") + "**")
        st.caption(t("Execute immediately at the current market price. Fast, but the fill can differ from the last price you saw."))
        if st.button(t("Choose market order"), key="tq_ord_mkt", width="stretch"):
            _go("order_detail", order_type="market")
    with c2:
        st.markdown("**" + t("Limit order") + "**")
        st.caption(t("Set your own price. It only executes at that price or better — and it may never execute."))
        if st.button(t("Choose limit order"), key="tq_ord_lmt", width="stretch"):
            _go("order_detail", order_type="limit")
    with c3:
        st.markdown("**" + t("Other conditional orders") + "**")
        st.caption(t("Automatic buy/sell rules such as a stop. Triggers are not a promised fill price."))
        if st.button(t("Choose a conditional order"), key="tq_ord_stp", width="stretch"):
            _go("order_detail", order_type="stop")


def _render_order_detail() -> None:
    kind = _state().get("order_type") or "market"
    titles = {
        "market": "Market order",
        "limit": "Limit order",
        "stop": "Conditional / stop order",
    }
    bodies = {
        "market": "A market order tries to fill now. In a quiet or fast market, the actual price can be worse than the last printed trade. That gap is called slippage.",
        "limit": "A limit order waits for your price. You control the worst price you will accept. The cost is that the order may sit unfilled.",
        "stop": "A stop or stop-limit order waits for a trigger, then becomes a market or limit order. The trigger is not a guaranteed execution price.",
    }
    st.subheader(t(titles[kind]))
    st.write(t(bodies[kind]))
    _word("Slippage", "The difference between the price you expected and the price you actually got. It is more likely in fast or thin markets.")
    _word(
        "Bid-ask spread",
        "The gap between the highest price a buyer is offering (bid) and the lowest price a seller is asking (ask). Crossing the spread is a cost.",
    )
    if st.button(t("Continue to final confirmation"), key="tq_order_next", type="primary", width="stretch"):
        _go("q5")
    if st.button(t("Pick a different order type"), key="tq_order_back"):
        _go("q4")


def _render_q5() -> None:
    st.subheader(t("Step 5 · Final confirmation before submitting"))
    st.write(t("This is a practice ticket for a fictional share called Demo Co. Nothing is sent."))
    kind = _state().get("order_type") or "market"
    kind_label = {"market": "Market order", "limit": "Limit order", "stop": "Conditional / stop order"}[kind]
    a, b, c = st.columns(3)
    a.metric(t("Practice symbol"), "DEMO")
    b.metric(t("Side"), t("Buy"))
    c.metric(t("Order type"), t(kind_label))
    checks = [
        ("tq_cf_side", t("The buy/sell direction is correct")),
        ("tq_cf_qty", t("The quantity is correct")),
        ("tq_cf_price", t("The price condition is acceptable")),
        ("tq_cf_fees", t("The estimated amount and fees are clear")),
        ("tq_cf_loss", t("The potential loss is within my acceptable range")),
    ]
    ready = True
    for key, label in checks:
        ready = bool(st.checkbox(label, key=key)) and ready
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button(t("Issues found — modify"), key="tq_cf_back", width="stretch"):
            _go("q4")
    with col_b:
        if st.button(t("All good — submit practice order"), key="tq_cf_submit", type="primary", width="stretch", disabled=not ready):
            completed = set(st.session_state.get("completed_lessons", []))
            completed.add("Trade Quest")
            st.session_state["completed_lessons"] = sorted(completed)
            _go("submitted")


def _render_submitted() -> None:
    if not st.session_state.get("tq_celebrated"):
        st.balloons()
        st.session_state["tq_celebrated"] = True
    st.success(
        t("Practice order recorded. No broker was contacted and no money moved."),
        icon=":material/check_circle:",
    )
    st.subheader(t("What this game was for"))
    st.write(
        t(
            "The point is the pause. A regulated account, a few facts, a written plan, "
            "an order type you can explain, and a last look at size and loss — that is the beginner habit."
        )
    )
    st.write(t("If a step felt unclear, open the matching lesson rather than repeating the click."))
    a, b, c = st.columns(3)
    with a:
        if st.button(t("Replay the quest"), key="tq_replay", width="stretch"):
            _reset()
    with b:
        if st.button(t("Open Lesson 03 · How Orders Work"), key="tq_to_l03", width="stretch"):
            _open_lesson("03 How Orders Work")
    with c:
        if st.button(t("Back to Learning Home"), key="tq_to_home", width="stretch"):
            _open_lesson("Learning Home")
