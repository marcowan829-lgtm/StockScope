"""Trade Quest: a five-step practice checklist before a first stock order.

Teaching simulation only. It never contacts a broker and never places an order.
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
STEPS = ("Account", "Research", "Plan", "Order type", "Confirm")
LAST_PRICE = 100.00
FEE_PER_ORDER = 5.00

# Widget defaults. Widget keys start with "tq_" so their answers survive
# moving between steps (see _keep_answers).
DEFAULTS = {
    "tq_account": None,
    "tq_setup_broker": False,
    "tq_setup_kyc": False,
    "tq_setup_bank": False,
    "tq_setup_fees": False,
    "tq_research": None,
    "tq_res_business": False,
    "tq_res_news": False,
    "tq_res_trend": False,
    "tq_res_risk": False,
    "tq_plan_ready": None,
    "tq_plan_hold": None,
    "tq_plan_loss": 10,
    "tq_plan_why": "",
    "tq_order": None,
    "tq_limit_price": 99.50,
    "tq_stop_price": 102.00,
    "tq_qty": 10,
    "tq_confirm": None,
}

ORDER_INFO = {
    "market": (
        "Market order",
        "Buys straight away at the best price sellers are offering now.",
        "Fast and almost always fills.",
        "The price you get can be a little worse than the price you saw (slippage).",
    ),
    "limit": (
        "Limit order",
        "Buys only at your price or lower.",
        "You control the most you will pay.",
        "If the price never comes down to your limit, nothing is bought.",
    ),
    "stop": (
        "Conditional (stop) order",
        "Waits until the price reaches a trigger, then sends the order automatically.",
        "Useful for rules like “only buy if it breaks above $102”.",
        "The trigger is not a promised price; the fill can be different.",
    ),
}


def _quest() -> dict:
    return st.session_state.setdefault(QUEST_KEY, {"step": 0})


def _keep_answers() -> None:
    for key, value in DEFAULTS.items():
        st.session_state[key] = st.session_state.get(key, value)


def _onboarding() -> bool:
    return bool(st.session_state.get("tq_onboarding"))


def _go(step: int) -> None:
    if _onboarding() and step < 1:
        step = 1
    _quest()["step"] = step


def _open_page(page: str) -> None:
    st.session_state["_nav_request"] = page


def _restart() -> None:
    for key in DEFAULTS:
        st.session_state.pop(key, None)
    st.session_state.pop("tq_celebrated", None)
    st.session_state[QUEST_KEY] = {"step": 1 if _onboarding() else 0}


def _submit() -> None:
    completed = set(st.session_state.get("completed_lessons", []))
    completed.add("Trade Quest")
    st.session_state["completed_lessons"] = sorted(completed)
    _go(6)


def _words(*pairs: tuple[str, str]) -> None:
    with st.expander(t("New words on this step"), icon=":material/menu_book:"):
        for term, meaning in pairs:
            st.markdown(f"**{t(term)}** — {t(meaning)}")


def _stepper(step: int) -> None:
    parts = []
    for index, name in enumerate(STEPS, start=1):
        label = t(name)
        if index < step:
            parts.append(f":green[:material/check_circle: {label}]")
        elif index == step:
            parts.append(f"**:blue[{index} · {label}]**")
        else:
            parts.append(f":gray[{index} · {label}]")
    st.markdown(" :gray[›] ".join(parts))
    st.progress(step / len(STEPS))


def _nav(step: int, ready: bool, hint: str = "Answer the question above to continue.") -> None:
    label = t("Review my order →") if step == 4 else t("Next step →")
    if _onboarding() and step == 1:
        st.button(
            label, key=f"tqb_next_{step}", type="primary", width="stretch",
            disabled=not ready, on_click=_go, args=(step + 1,),
        )
    else:
        with st.container(horizontal=True):
            st.button(
                t("← Back"), key=f"tqb_back_{step}", width="stretch",
                on_click=_go, args=(step - 1,),
            )
            st.button(
                label, key=f"tqb_next_{step}", type="primary", width="stretch",
                disabled=not ready, on_click=_go, args=(step + 1,),
            )
    if not ready:
        st.caption(t(hint))


def _yes_no(key: str, question: str, options: dict[str, str]) -> str | None:
    return st.segmented_control(
        t(question), list(options), key=key,
        format_func=lambda option: t(options[option]),
        width="stretch",
    )


def _enter_site() -> None:
    st.session_state["home_onboarding_done"] = True
    st.session_state["tq_onboarding"] = False
    st.session_state["nav"] = "Home"
    st.session_state["_scroll_to_top"] = True


def render_trade_quest(*, onboarding: bool = False) -> None:
    if onboarding:
        st.session_state["tq_onboarding"] = True
        if _quest().get("step", 0) <= 0:
            _quest()["step"] = 1
    _keep_answers()
    step = _quest().get("step", 0)

    if onboarding:
        st.subheader(t("Before you use the site"))
        st.write(t("Walk through these five checks as if you were opening an account and placing a first practice order. The full site opens when you finish."))
    else:
        st.markdown(
            f"""
            <div class="hero">
              <div class="eyebrow">{t("PRACTICE GAME · ABOUT 3 MINUTES")}</div>
              <h1>{t("Trade Quest")}</h1>
              <p>{t("Five quick checks before your first order. Answer each one to unlock the next.")}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.caption(
        ":material/verified_user: "
        + t("Student learning project · not a licensed broker or adviser · no real order is ever sent.")
    )

    if step <= 0:
        _render_intro()
    elif step >= 6:
        _render_done()
    else:
        _stepper(step)
        with st.container(border=True):
            {1: _step_account, 2: _step_research, 3: _step_plan, 4: _step_order, 5: _step_confirm}[step]()


def _render_intro() -> None:
    with st.container(border=True):
        st.markdown(f"#### {t('How it works')}")
        st.write(t("You are about to buy a practice share called Demo Co (DEMO). Before the order goes in, a careful beginner checks five things:"))
        for index, name in enumerate(STEPS, start=1):
            st.markdown(f"**{index}. {t(name)}** — {t(_INTRO_LINES[name])}")
        st.caption(t("If something is missing, the game shows you what to do right there. Your answers are kept if you go back."))
        st.button(
            t("Start the quest"), key="tqb_start", type="primary", width="stretch",
            icon=":material/play_arrow:", on_click=_go, args=(1,),
        )


_INTRO_LINES = {
    "Account": "Do you have an account with a regulated broker?",
    "Research": "Do you know what the company does?",
    "Plan": "Have you thought through this trade's plan?",
    "Order type": "Fast, price-controlled or automatic?",
    "Confirm": "One last look before you submit.",
}


def _step_account() -> None:
    answer = _yes_no(
        "tq_account",
        "Do you have a brokerage account with a regulated broker?",
        {"yes": "Yes, I have one", "no": "Not yet"},
    )
    st.caption(t("A brokerage account is the account you use to buy and sell shares. It is separate from your normal bank account."))
    ready = answer == "yes"
    if answer == "no":
        st.markdown(f"**{t('No problem. Opening one usually takes these four steps — tick each one you understand:')}**")
        items = [
            ("tq_setup_broker", "Pick a regulated broker", "Check the firm on the official regulator list (SFC in Hong Kong, SEC / FINRA in the US)."),
            ("tq_setup_kyc", "Prove your identity", "Upload ID and address proof. This is called KYC."),
            ("tq_setup_bank", "Link your own bank account", "This is how money moves in and out."),
            ("tq_setup_fees", "Read the fee list", "Commissions, currency conversion and other charges all reduce your return."),
        ]
        ready = all([st.checkbox(t(label), key=key, help=t(tip)) for key, label, tip in items])
    if answer:
        st.info(t("Tip: practise first with a simulator (paper trading) or a very small amount."), icon=":material/lightbulb:")
    _words(
        ("Regulated broker", "a firm licensed to handle client orders. Always verify it on the regulator's own website."),
        ("KYC (Know Your Customer)", "the identity check a broker must do before opening your account."),
        ("Paper trading", "practising with pretend money, usually with real prices."),
    )
    _nav(1, ready, "Tick all four items to continue." if answer == "no" else "Answer the question above to continue.")


def _step_research() -> None:
    answer = _yes_no(
        "tq_research",
        "How well do you know Demo Co?",
        {"basic": "I know the basics", "none": "I haven't looked yet"},
    )
    st.caption(t("“The basics” means: what it sells, a recent piece of news, how the price has moved, and one risk."))
    ready = answer == "basic"
    if answer == "none":
        st.markdown(f"**{t('Do a quick 10-minute check now. Tick each one when done:')}**")
        items = [
            ("tq_res_business", "What does the company sell, and to whom?"),
            ("tq_res_news", "Read one recent official announcement or results report."),
            ("tq_res_trend", "Look at the price chart: rising, falling or sideways?"),
            ("tq_res_risk", "Write down one thing that could go wrong."),
        ]
        ready = all([st.checkbox(t(label), key=key) for key, label in items])
        if not _onboarding():
            st.button(
                t("Show me how in Lesson 04 (your quest is saved)"), key="tqb_lesson04",
                type="tertiary", icon=":material/school:",
                on_click=_open_page, args=("04 Researching a Company",),
            )
    _words(
        ("Announcement", "official news a listed company publishes, for example results or a big contract."),
        ("Price trend", "the general direction of the price over weeks or months, not one day."),
    )
    _nav(2, ready, "Tick all four items to continue." if answer == "none" else "Answer the question above to continue.")


def _write_plan() -> bool:
    hold = st.segmented_control(
        t("1. How long do you plan to hold?"),
        ["days", "weeks", "months", "years"], key="tq_plan_hold",
        format_func=lambda option: t(option.capitalize()), width="stretch",
    )
    loss = st.slider(
        t("2. If it falls, at what loss will you sell?"),
        min_value=1, max_value=50, step=1, format="%d%%", key="tq_plan_loss",
    )
    st.caption(t("On a $1,000 purchase, a {pct}% loss is ${amount}.", pct=loss, amount=f"{loss * 10:,}"))
    why = st.text_input(
        t("3. In one sentence, why are you buying?"), key="tq_plan_why",
        placeholder=t("e.g. I want to practise a small first order in a company I researched."),
    )
    return bool(hold) and bool(str(why or "").strip())


def _step_plan() -> None:
    answer = _yes_no(
        "tq_plan_ready",
        "Have you thought through this trade's plan?",
        {"yes": "Yes — I have thought it through", "no": "Not yet — I still need a plan"},
    )
    st.caption(t("A plan covers what you buy, how long you will hold, and the most you can lose."))
    ready = answer == "yes"
    hint = "Answer the question above to continue."
    if answer == "no":
        st.markdown(f"**{t('Write the plan first, then come back:')}**")
        ready = _write_plan()
        hint = "Pick a holding period and write one sentence to continue."
    elif answer == "yes":
        st.info(
            t("Good. You already know what you are buying, how long you will hold, and the most you can lose."),
            icon=":material/check_circle:",
        )
    _words(
        ("Holding period", "how long you intend to keep the shares."),
        ("Stop-loss level", "the loss at which you have decided in advance to sell."),
    )
    _nav(3, ready, hint)


def _step_order() -> None:
    st.markdown(f"**{t('Demo Co last traded at ${price:.2f}. How do you want to buy?', price=LAST_PRICE)}**")
    choice = st.segmented_control(
        t("Order type"), list(ORDER_INFO), key="tq_order",
        format_func=lambda option: t(ORDER_INFO[option][0]), width="stretch",
        label_visibility="collapsed",
    )
    if choice:
        _, what, good, watch = ORDER_INFO[choice]
        st.write(t(what))
        good_col, watch_col = st.columns(2)
        good_col.success(t(good), icon=":material/thumb_up:")
        watch_col.warning(t(watch), icon=":material/visibility:")
        if choice == "limit":
            st.number_input(t("Your limit price ($)"), min_value=1.0, step=0.5, format="%.2f", key="tq_limit_price")
        elif choice == "stop":
            st.number_input(t("Trigger price ($)"), min_value=1.0, step=0.5, format="%.2f", key="tq_stop_price")
    _words(
        ("Slippage", "the gap between the price you expected and the price you actually got."),
        ("Bid / ask", "the best price buyers offer (bid) and sellers want (ask). Buying now usually pays the ask."),
    )
    _nav(4, bool(choice), "Choose an order type to continue.")


def _ticket() -> tuple[str, str, float]:
    choice = st.session_state.get("tq_order") or "market"
    name = t(ORDER_INFO[choice][0])
    if choice == "limit":
        price = float(st.session_state["tq_limit_price"])
        condition = t("Only at ${p:.2f} or lower", p=price)
    elif choice == "stop":
        price = float(st.session_state["tq_stop_price"])
        condition = t("Sends when price reaches ${p:.2f}", p=price)
    else:
        price = LAST_PRICE
        condition = t("Best available now (about ${p:.2f})", p=price)
    return name, condition, price


def _step_confirm() -> None:
    name, condition, price = _ticket()
    st.markdown(f"**{t('Your practice order ticket')}**")
    qty = st.number_input(t("Quantity (shares)"), min_value=1, max_value=1000, step=1, key="tq_qty")
    amount = qty * price
    loss_pct = st.session_state.get("tq_plan_loss", 10)
    a, b, c = st.columns(3)
    a.metric(t("Buy"), f"{qty} × DEMO")
    b.metric(t("Order type"), name)
    c.metric(t("Estimated cost"), f"${amount + FEE_PER_ORDER:,.2f}")
    st.caption(
        t("Price: {condition} · Fee: ${fee:.2f} · Your planned maximum loss: {pct}% ≈ ${loss:,.2f}",
          condition=condition, fee=FEE_PER_ORDER, pct=loss_pct, loss=amount * loss_pct / 100)
    )
    st.markdown(f"**{t('Check once more before you submit:')}**")
    for item in (
        "Is the buy or sell direction correct?",
        "Is the quantity correct?",
        "Is the price condition acceptable?",
        "Are the estimated amount and fees clear?",
        "Is the loss within a range you can accept?",
    ):
        st.markdown(f"· {t(item)}")
    answer = _yes_no(
        "tq_confirm",
        "Is this ticket OK?",
        {"ok": "No problem", "issue": "There is a problem"},
    )
    if answer == "issue":
        st.warning(
            t("Change the ticket, or cancel this practice order. No broker is contacted either way."),
            icon=":material/edit:",
        )
        with st.container(horizontal=True):
            st.button(
                t("← Change the order"), key="tqb_back_5", width="stretch",
                on_click=_go, args=(4,),
            )
            st.button(
                t("Cancel practice order"), key="tqb_cancel", width="stretch",
                icon=":material/close:", on_click=_restart,
            )
    elif answer == "ok":
        st.success(
            t("If these five checks look right, submit the practice order."),
            icon=":material/check_circle:",
        )
        st.button(
            t("Submit practice order"), key="tqb_submit", type="primary", width="stretch",
            icon=":material/send:", on_click=_submit,
        )
    else:
        st.button(
            t("← Back"), key="tqb_back_5", width="stretch",
            on_click=_go, args=(4,),
        )
        st.caption(t("Choose whether there is a problem. Submit only appears if everything looks OK."))


def _render_done() -> None:
    if not st.session_state.get("tq_celebrated"):
        st.balloons()
        st.session_state["tq_celebrated"] = True
    st.progress(1.0)
    with st.container(border=True):
        st.success(t("Practice order submitted. No broker was contacted and no money moved."), icon=":material/check_circle:")
        name, condition, price = _ticket()
        qty = st.session_state.get("tq_qty", 10)
        st.markdown(f"**{t('You checked all five steps:')}**")
        for name_step in STEPS:
            st.markdown(f":green[:material/check_circle:] {t(name_step)}")
        st.caption(t("Order: buy {qty} × DEMO · {name} · {condition}", qty=qty, name=name, condition=condition))
        st.write(t("In real life, pausing for these five checks is the habit that protects beginners most."))
        if _onboarding():
            st.button(
                t("Enter the site →"), key="tqb_enter_site", type="primary", width="stretch",
                icon=":material/login:", on_click=_enter_site,
            )
        else:
            with st.container(horizontal=True):
                st.button(t("Play again"), key="tqb_replay", width="stretch", icon=":material/replay:", on_click=_restart)
                st.button(
                    t("Back to Learning Home"), key="tqb_home", type="primary", width="stretch",
                    on_click=_open_page, args=("Learning Home",),
                )
