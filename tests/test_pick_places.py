import contextlib
import csv
import datetime
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/vp-go-to-market-agent"
spec = importlib.util.spec_from_file_location("pick_places", SKILL / "scripts/pick_places.py")
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)
HEAD = ",".join(pp.COLS) + "\n"
ROW = 'Store A,inside a tool,slack,web-app,,"free, for now",a form,no,,,3,https://a.example,2026-12-31\n'


def run(line, table=None):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        args = line.split("|")
        if table is not None:
            p = pathlib.Path(tmp, "p.csv")
            p.write_text(table, encoding="utf-8")
            args += ["--places", str(p)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = pp.main(args)
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue() + str(rc)


def test_the_list_itself_is_sound():
    rows = pp.load(SKILL / "references/places.csv")
    assert len({r["place"] for r in rows}) == len(rows) >= 40
    for r in rows:
        assert r["source"].startswith("https://") and datetime.date.fromisoformat(r["read_on"]) and r["needs"] and r["cost"], r["place"]
        assert r["waitlist"] in ("yes", "no") and (r["inside"] or r["group"] != "inside a tool"), r["place"]


def test_a_store_inside_a_tool_comes_first_and_doors_stay_shut():
    rc, said = run("--product|web-app|--tools|slack gmail|--users|4")
    assert rc == 0 and "1. Google Workspace Marketplace" in said
    assert "Slack Marketplace: you have 10 users outside your own (now 4)" in said
    assert "Slack Marketplace (inside a tool)" in run("--product|web-app|--tools|slack|--users|10")[1]


def test_a_waitlist_opens_only_what_takes_one():
    rc, said = run("--product|web-app|--stage|waitlist")
    assert rc == 1 and "No place is open for you today" in said and "SaaSHub: strangers can use the product" in said
    rc, said = run("--product|web-app|--stage|waitlist|--cash|50")
    assert rc == 0 and "1. BetaList" in said and "2. " not in said


def test_unknown_words_are_said():
    rc, said = run("--product|spaceship")
    assert rc == 2 and "unknown product: spaceship" in said and "web-app" in said
    assert "No store in this list for: trello" in run("--product|web-app|--tools|trello")[1]
    assert "The figma store takes: plugin, template" in run("--product|web-app|--tools|figma")[1]
    assert run("--product|")[0] == 2


def test_numbers():
    assert run("--product|web-app|--cash|1,234.50")[0] == 0
    for bad in ("--users|many", "--cash|2026-12-31", "--months|-3"):
        assert run("--product|web-app|" + bad)[0] == 2, bad


def test_bad_tables_are_named():
    assert "no places in it" in run("--product|web-app", "")[1] and "no places in it" in run("--product|web-app", HEAD)[1]
    assert "no column named" in run("--product|web-app", "place,group\na,launch\n")[1]
    assert "group must be one of" in run("--product|web-app", HEAD + ROW.replace("inside a tool", "shop"))[1]
    assert "column days_to_live" in run("--product|web-app", HEAD + ROW.replace(",3,", ",soon,"))[1]
    assert "Cost: free, for now. Wait: about 3 days" in run("--product|web-app|--tools|slack", HEAD + ROW)[1]


def test_never_more_than_asked():
    for top in ("1", "3", "8"):
        said = run("--product|web-app dev-tool open-source|--tools|slack github zapier gmail stripe|--users|200|--months|9|--cash|100|--top|" + top)[1]
        assert f"{top} places to list in now" in said


def test_never_more_than_two_launches():
    for line in ("--product|mcp web-app", "--product|web-app|--cash|50", "--product|dev-tool", "--product|mcp|--top|20"):
        rc, said = run(line)
        now, _, after = said.partition("After these")
        assert rc == 0 and now.count("(launch)") == 2, line
        assert "Uneed" in after or "DevHunt" in after or "Fazier" in after, line
    assert "launch sites wait" in run("--product|mcp web-app")[1]


def test_an_mcp_product_gets_the_stores_where_it_runs():
    said = run("--product|mcp")[1]
    assert "Claude connectors directory (inside a tool)" in said and "ChatGPT plugin directory (inside a tool)" in said
    assert "Claude connectors" not in run("--product|web-app")[1]


def test_cash_is_for_all_listings_together():
    rc, said = run("--product|mobile|--tools|iphone android|--cash|99")
    now, _, closed = said.partition("Closed today")
    assert "Apple App Store" in now and "Google Play" not in now, said
    assert "Google Play: you can pay: $25 once, on top of the $99 for the places above" in closed, said
    assert "Google Play" in run("--product|mobile|--tools|iphone android|--cash|124")[1].partition("Closed today")[0]


def test_your_own_row_counts_in_any_case():
    own = ROW.replace(",slack,web-app,", ",\"Slack, Trello\",Web-App,").replace(",no,", ",Yes,")
    for tool in ("trello", "Slack"):
        rc, said = run(f"--product|web-app|--tools|{tool}|--stage|waitlist", HEAD + own)
        assert rc == 0 and "1. Store A" in said and "No store in this list" not in said, said


def test_a_part_of_a_month_is_not_rounded_up():
    assert "is 5 months old (now 4.6)" in run("--product|self-hosted|--months|4.6")[1]


def test_top_takes_one_or_more():
    for top in ("0", "-1"):
        rc, said = run("--product|cli|--top|" + top)
        assert rc == 2 and "--top" in said and "No place is open" not in said, said
