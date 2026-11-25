"""Tests of tools/batch_openai.py with injected HTTP only (no network, no key)."""
import json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import batch_openai as O  # noqa: E402

PROMPT = "# Forn\n# Your job\nReview.\n\n# Lens modules\n\n**L1. Accuracy.** Check numbers.\n\n**L2. Completeness.** Compare.\n\n**L7. Cold.** Spanish only.\n"
ENV = {"OPENAI_API_KEY": "sk-test-secret"}


def reply(cid, text="ok", finish="stop", cached=None, model="m-real", usage=None):
    u = usage or {"prompt_tokens": 1000, "completion_tokens": 200}
    if cached is not None:
        u["prompt_tokens_details"] = {"cached_tokens": cached}
    return {"id": "r", "custom_id": cid, "error": None, "response": {"status_code": 200, "request_id": "q", "body": {
        "model": model, "usage": u, "choices": [{"finish_reason": finish, "message": {"content": text}}]}}}


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        p = lambda n: os.path.join(self.d.name, n)
        self.prompt, self.rows, self.req, self.costs = p("prompt.md"), p("rows.jsonl"), p("req.jsonl"), p("costs.jsonl")
        os.makedirs(p("packets"))
        self.packets = p("packets")
        open(self.prompt, "w").write(PROMPT)
        open(os.path.join(self.packets, "P-critical-04.md"), "w").write("# Packet\n=== s-a | f:1 | p ===\n")

    def build(self, rows, extra=()):
        open(self.rows, "w").write("".join(json.dumps(r) + "\n" for r in rows))
        out = []
        rc = O.main(["build", "--kind", "review", "--input", self.rows, "--out", self.req, "--model", "m-real",
                     "--prompt-file", self.prompt, "--packets-dir", self.packets, *extra], env=ENV, out=out.append)
        return rc, out


class TestBuild(Base):
    def test_good_build(self):
        rc, _ = self.build([{"packet": "P-critical-04", "lens": "L1"}, {"packet": "P-critical-04", "lens": "L2"}])
        self.assertEqual(rc, 0)
        reqs = [json.loads(x) for x in open(self.req)]
        self.assertEqual(len(reqs), 2)
        r = reqs[0]
        self.assertTrue(O.ID_RE.match(r["custom_id"]))
        self.assertEqual((r["method"], r["url"]), ("POST", "/v1/chat/completions"))
        b = r["body"]
        self.assertEqual(b["max_completion_tokens"], 32000)
        self.assertEqual(b["reasoning_effort"], "low")
        self.assertEqual(b["messages"][0]["role"], "system")
        self.assertIn("Review.", b["messages"][0]["content"])
        self.assertNotIn("Forn", b["messages"][0]["content"])
        u = b["messages"][1]["content"]
        self.assertLess(u.index("# Packet"), u.index("Your lens: L1"))  # the packet comes before the lens
        self.assertIn('"juror_model": "m-real" exactly', u)
        self.assertIn("character for character", u)

    def test_bad_id_and_l7(self):
        self.assertEqual(self.build([{"packet": "../x", "lens": "L1"}])[0], 1)
        self.assertEqual(self.build([{"packet": "P-critical-04", "lens": "L7"}])[0], 1)
        self.assertEqual(self.build([{"packet": "P-critical-04", "lens": "L9"}])[0], 1)

    def test_effort_none_omits(self):
        self.build([{"packet": "P-critical-04", "lens": "L1"}], ["--reasoning-effort", "none"])
        self.assertNotIn("reasoning_effort", json.loads(open(self.req).readline())["body"])


class TestSubmit(Base):
    def http(self, log):
        def f(method, url, headers, body=None):
            log.append((method, url, headers, body))
            return 200, json.dumps({"id": "file-1" if url.endswith("/files") else "batch_9"}).encode()
        return f

    def test_submit_needs_cap_key_and_records_cost(self):
        self.build([{"packet": "P-critical-04", "lens": "L1"}])
        out = []
        base = ["submit", "--requests", self.req, "--cost-file", self.costs]
        self.assertEqual(O.main(base, env=ENV, out=out.append, http=self.http([])), 1)  # no --max-usd
        self.assertEqual(O.main(base + ["--max-usd", "1"], env={}, out=out.append, http=self.http([])), 1)  # no key
        log = []
        self.assertEqual(O.main(base + ["--max-usd", "1"], env=ENV, out=out.append, http=self.http(log)), 0)
        self.assertEqual(out[-1], "batch_9")
        self.assertEqual(json.loads(log[1][3])["completion_window"], "24h")
        rec = json.loads(open(self.costs).readline())
        self.assertEqual((rec["kind"], rec["provider"], rec["batch_id"]), ("submit", "openai", "batch_9"))
        self.assertNotIn("sk-test-secret", open(self.costs).read())

    def test_cost_file_inside_repo_refused(self):
        self.build([{"packet": "P-critical-04", "lens": "L1"}])
        rc = O.main(["submit", "--requests", self.req, "--cost-file", os.path.join(O.B.ROOT, "c.jsonl"),
                     "--max-usd", "1"], env=ENV, out=print, http=self.http([]))
        self.assertEqual(rc, 1)


class TestCollect(Base):
    def collect(self, lines, extra=()):
        res = os.path.join(self.d.name, "out.jsonl")
        open(res, "w").write("".join(json.dumps(x) + "\n" for x in lines))
        self.outp = os.path.join(self.d.name, "rows.out.jsonl")
        out = []
        rc = O.main(["collect", "--batch-id", "b1", "--results", res, "--out", self.outp, "--cost-file", self.costs,
                     "--price-in", "1", "--price-out", "10", *extra], env=ENV, out=out.append)
        return rc, out

    def test_cost_without_and_with_cached_tokens(self):
        ids = ["P-critical-04_L1_" + "a" * 12, "P-critical-04_L2_" + "b" * 12]
        rc, out = self.collect([reply(ids[0]), reply(ids[1])])
        self.assertEqual(rc, 0)
        rec = json.loads(open(self.costs).readline())
        self.assertAlmostEqual(rec["usd"], (2000 * 1 + 400 * 10) / 1e6)
        os.remove(self.costs)
        self.collect([reply(ids[0], cached=800)], ["--price-cached-in", "0.1"])
        rec = json.loads(open(self.costs).readline())
        self.assertEqual(rec["cached_tokens"], 800)
        self.assertAlmostEqual(rec["usd"], (200 * 1 + 800 * 0.1 + 200 * 10) / 1e6)

    def test_error_empty_and_cut_are_listed_and_model_is_kept(self):
        ok, cut, empty, bad = ("P-critical-04_L%d_" % n + "c" * 12 for n in (1, 2, 3, 4))
        err = {"id": "x", "custom_id": bad, "response": {"status_code": 400, "body": {}}, "error": None}
        inbox = os.path.join(self.d.name, "inbox")
        os.makedirs(inbox)
        rc, out = self.collect([reply(ok, "text"), reply(cut, "", "length"), reply(empty, ""), err],
                               ["--inbox-dir", inbox, "--date", "2026-11-24"])
        self.assertEqual(rc, 0)
        joined = "\n".join(out)
        for cid, why in ((cut, "empty (cut)"), (empty, "empty"), (bad, "failed")):
            self.assertIn("SEND AGAIN %s: %s" % (cid, why), joined)
        self.assertNotIn("SEND AGAIN " + ok, joined)
        self.assertIn("models reported by the API: m-real", joined)
        self.assertEqual(os.listdir(inbox), ["openai-P-critical-04-L1-2026-11-24.md"])
        rows = [json.loads(x) for x in open(self.outp)]
        self.assertEqual(rows[0]["model"], "m-real")
        self.assertEqual(set(rows[0]), {"request_id", "custom_id", "model", "text", "usage"})


if __name__ == "__main__":
    unittest.main()
