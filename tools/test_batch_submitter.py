"""Tests of tools/batch_submitter.py: injected HTTP for both vendors, no network, no key."""
import json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import batch_submitter as S  # noqa: E402

KEY = "sk-test-secret-0001"
PRICES = """prices:
  - model: gpt-test
    provider: openai
    batch_input: 1
    batch_output: 10
    cache_read: 0.1
  - model: gpt-unpriced
    provider: openai
    batch_input: SET-BY-JIM
    batch_output: SET-BY-JIM
  - model: claude-haiku-5-5
    provider: anthropic
    batch_input: 0.05
    batch_output: 0.25
"""
BUDGET = """- cap-W1-usd: 10
- cap-W2-usd: 0.5
- cap-openai-total-usd: 20
- cap-anthropic-total-usd: 100
"""
CIDS = ["P-critical-04_L1_" + "a" * 12, "P-critical-04_L2_" + "b" * 12]


def out_line(cid, text="ok", finish="stop"):
    return {"id": "x", "custom_id": cid, "error": None, "response": {"status_code": 200, "request_id": "q", "body": {
        "model": "gpt-test", "usage": {"prompt_tokens": 1000, "completion_tokens": 100},
        "choices": [{"finish_reason": finish, "message": {"content": text}}]}}}


class FakeOpenAI:
    """Answers like the OpenAI Batch API. `script` is a list: for each batch, the output lines to return."""

    def __init__(self, script):
        self.script, self.calls, self.n = list(script), [], 0

    def __call__(self, method, url, headers, body=None):
        self.calls.append((method, url))
        path = url.split("openai.com")[1]
        if path == "/v1/files":
            return 200, b'{"id": "file-1"}'
        if path == "/v1/batches":
            self.n += 1
            return 200, json.dumps({"id": "batch_%d" % self.n}).encode()
        if path.startswith("/v1/batches/"):
            return 200, json.dumps({"status": "completed", "output_file_id": "out-" + path.rsplit("_", 1)[1]}).encode()
        if path.startswith("/v1/files/out-"):
            i = int(path.split("out-")[1].split("/")[0]) - 1
            return 200, "".join(json.dumps(x) + "\n" for x in self.script[i]).encode()
        return 404, b"{}"


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.work = os.path.join(self.d.name, "work")
        S.ensure(self.work)
        self.prices = os.path.join(self.d.name, "prices.yaml")
        self.budget = os.path.join(self.d.name, "budget.md")
        open(self.prices, "w").write(PRICES)
        open(self.budget, "w").write(BUDGET)
        self.env = {}

    def ticket(self, name="t1", wave="W1", model="gpt-test", estimate=1.0, cids=CIDS, provider="openai", change=False):
        rp = os.path.join(self.work, "outbox", name + ".requests.jsonl")
        open(rp, "w").write("".join(json.dumps({"custom_id": c, "method": "POST", "url": "/v1/chat/completions",
                                                "body": {}}) + "\n" for c in cids))
        sha = S.sha256_file(rp)
        if change:
            open(rp, "a").write("\n")
        S.jwrite(os.path.join(self.work, "outbox", name + ".ticket.json"),
                 {"ticket": name, "wave": wave, "provider": provider, "model": model, "retry": 0,
                  "requests": name + ".requests.jsonl", "sha256": sha, "estimate_usd": estimate})

    def run_pass(self, http):
        return S.run_once(self.work, self.env, http, keyfn=lambda v: KEY, budget_path=self.budget, prices_path=self.prices)

    def status(self):
        return open(os.path.join(self.work, "status")).read()

    def log(self):
        return open(os.path.join(self.work, "submitter.log")).read()


class TestHolds(Base):
    def test_over_wave_cap_is_held_and_explained(self):
        self.ticket(wave="W2", estimate=0.9)
        http = FakeOpenAI([])
        self.run_pass(http)
        self.assertEqual(http.calls, [])
        self.assertIn("HELD: over the W2 cap", self.status())
        self.assertIn("W2", open(os.path.join(self.work, "NEEDS-JIM.md")).read())
        open(self.budget, "w").write(BUDGET.replace("cap-W2-usd: 0.5", "cap-W2-usd: 5"))   # Jim raises the cap
        self.run_pass(FakeOpenAI([]))
        self.assertIn("submitted", self.status())
        self.assertFalse(os.path.exists(os.path.join(self.work, "NEEDS-JIM.md")))

    def test_over_vendor_total_cap(self):
        open(self.budget, "w").write(BUDGET.replace("cap-openai-total-usd: 20", "cap-openai-total-usd: 0.5"))
        self.ticket(estimate=1.0)
        http = FakeOpenAI([])
        self.run_pass(http)
        self.assertEqual(http.calls, [])
        self.assertIn("openai total cap", self.status())

    def test_changed_request_file_and_missing_price_and_no_budget(self):
        self.ticket("a", change=True)
        self.ticket("b", model="gpt-unpriced")
        http = FakeOpenAI([])
        self.run_pass(http)
        s = self.status()
        self.assertIn("changed after the ticket", s)
        self.assertIn("price of gpt-unpriced is not set", s)
        self.assertEqual(http.calls, [])
        open(self.budget, "w").write("")
        self.ticket("c")
        self.run_pass(http)
        self.assertIn("no cap-W1-usd", self.status())

    def test_no_key_holds(self):
        self.ticket()
        S.run_once(self.work, self.env, FakeOpenAI([]), keyfn=lambda v: "", budget_path=self.budget, prices_path=self.prices)
        self.assertIn("no key for openai", self.status())


class TestLifecycle(Base):
    def test_submit_collect_and_check(self):
        self.ticket()
        http = FakeOpenAI([[out_line(c) for c in CIDS]])
        self.run_pass(http)                          # submits
        self.assertIn("t1 submitted", self.status())
        self.assertEqual(S.cmd_check(type("A", (), {"work": self.work, "wave": "W1"}), lambda s: None), 1)
        self.run_pass(http)                          # collects
        self.assertIn("t1 collected", self.status())
        costs = [json.loads(x) for x in open(os.path.join(self.work, "costs.jsonl"))]
        self.assertEqual([c["kind"] for c in costs], ["submit", "collect"])
        self.assertAlmostEqual(costs[1]["usd"], (2000 * 1 + 200 * 10) / 1e6)
        self.assertEqual(S.cmd_check(type("A", (), {"work": self.work, "wave": "W1"}), lambda s: None), 0)
        self.assertNotIn(KEY, self.log())

    def test_retry_then_fail_after_three_rounds(self):
        self.ticket()
        empty = out_line(CIDS[1], "", "length")
        script = [[out_line(CIDS[0]), empty]] + [[out_line(CIDS[1], "", "length")]] * 3
        http = FakeOpenAI(script)
        for _ in range(9):
            self.run_pass(http)
        s = self.status()
        for name in ("t1.retry1", "t1.retry2", "t1.retry3"):
            self.assertIn(name + " collected", s)
        self.assertNotIn("t1.retry4", s)
        failed = open(os.path.join(self.work, "inbox", "t1.retry3.failed.jsonl")).read()
        self.assertIn(CIDS[1], failed)
        a = type("A", (), {"work": self.work, "wave": "W1"})
        self.assertEqual(S.cmd_check(a, lambda s: None), 0)       # a failed request is accounted for
        self.assertAlmostEqual(S.share(self.work, "W1"), 0.5)
        self.assertEqual(self.run_pass(http) is not None, True)

    def test_retry_that_works_leaves_no_failure(self):
        self.ticket()
        http = FakeOpenAI([[out_line(CIDS[0]), out_line(CIDS[1], "", "length")], [out_line(CIDS[1])]])
        for _ in range(5):
            self.run_pass(http)
        self.assertEqual(S.share(self.work, "W1"), 0.0)
        self.assertEqual(S.cmd_check(type("A", (), {"work": self.work, "wave": "W1"}), lambda s: None), 0)

    def test_lock_and_key_never_logged(self):
        S.ensure(self.work)
        open(os.path.join(self.work, "submitter.lock"), "w").write(str(os.getpid()))
        with self.assertRaises(S.B.BatchError):
            self.run_pass(FakeOpenAI([]))
        os.remove(os.path.join(self.work, "submitter.lock"))
        S.Log(self.work, {"OPENAI_API_KEY": KEY})("failed with " + KEY)
        self.assertNotIn(KEY, self.log())


class TestCommands(Base):
    def test_unattended_guard(self):
        self.assertEqual(S.main(["--work", self.work, "run", "--once"], env={}, out=print), 1)
        self.assertEqual(S.main(["--work", self.work, "serve"], env={}, out=print), 1)

    def test_budget_and_failed_share_commands(self):
        rec = os.path.join(self.d.name, "rec.md")
        open(rec, "w").write("estimate-usd: 4\nprovider: openai\n")
        base = ["--work", self.work, "--budget", self.budget]
        self.assertEqual(S.main(base + ["budget", "--wave", "W1", "--record", rec], env={}, out=lambda s: None), 0)
        self.assertEqual(S.main(base + ["budget", "--wave", "W2", "--record", rec], env={}, out=lambda s: None), 1)
        open(rec, "w").write("")
        self.assertEqual(S.main(["--work", self.work, "failed-share", "--wave", "W1", "--write", rec], env={}, out=lambda s: None), 0)
        self.assertIn("failed-share: 0.0000", open(rec).read())

    def test_generated_commands_parse(self):
        """The unit and the cron lines put the global options before the sub-command (a bug of the first version)."""
        unit = S.UNIT.format(python="/usr/bin/python3", script="/x/batch_submitter.py", work="/w")
        argv = [ln for ln in unit.splitlines() if ln.startswith("ExecStart=")][0].split()[3:]
        a = S.parser().parse_args(argv)
        self.assertEqual((a.cmd, a.work), ("serve", "/w"))
        lines = []
        os.environ["HOME"], old = self.d.name, os.environ["HOME"]
        try:
            S.cmd_install(type("A", (), {"work": self.work}), lines.append,
                          runner=lambda *x, **k: type("R", (), {"returncode": 1})())
        finally:
            os.environ["HOME"] = old
        cron = [x for x in lines if x.startswith("@reboot")][0]
        a = S.parser().parse_args(cron.split()[5:])
        self.assertEqual((a.cmd, a.once), ("run", True))

    def test_install_falls_back_to_cron(self):
        class R:
            returncode = 1
        lines = []
        home = os.environ.get("HOME")
        os.environ["HOME"] = self.d.name
        try:
            a = type("A", (), {"work": self.work})
            self.assertEqual(S.cmd_install(a, lines.append, runner=lambda *x, **k: R()), 0)
        finally:
            os.environ["HOME"] = home
        self.assertTrue(any("crontab" in x for x in lines))
        self.assertTrue(any("@reboot BATCH_SUBMITTER_UNATTENDED=1" in x for x in lines))


if __name__ == "__main__":
    unittest.main()
