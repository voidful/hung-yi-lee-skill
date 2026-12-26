"""Offline checks for the bundled corpus and incremental sync."""

import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import networkx as nx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import hungyi_graph as graph
import hungyi_kb as kb


class CourseSearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json.loads((kb.GRAPH_DIR / "graph.json").read_text())
        cls.graph = nx.node_link_graph(data, edges="links")

    def test_graph_and_search_reach_lecture_passages(self):
        for query, expected in [
            ("Harness Engineering", {"R6fZR_9kmIw"}),
            ("AI 為什麼會自我修正？", {"m3i2mk5hs8U"}),
            ("Self-Improving", {"s06mSAGN4gM", "cQLKVzbwN7I"}),
            ("什麼是上下文工程？", {"lVdajtNpaGI"}),
            ("KV cache", {"fDQaadKysSA"}),
        ]:
            with self.subTest(query=query):
                result = kb.search(query, limit=2)
                hits = {v["video_id"] for v in result["results"] if v["passages"]}
                self.assertTrue(expected <= hits, hits)
                nodes = graph.query_graph(self.graph, {}, query, tokens=result["tokens"])["results"]
                self.assertTrue({f"video_{vid}" for vid in expected} <= {n["id"] for n in nodes})

    def test_short_chinese_question_reaches_timestamped_passage(self):
        for query in ("什麼是自注意力？", "SelfAttention", "自注意力機制"):
            with self.subTest(query=query):
                hit = kb.search(query, limit=1)["results"][0]
                passage = hit["passages"][0]
                h, m, s = map(int, passage["start"].split(":"))
                self.assertEqual(passage["url"], f"{hit['url']}&t={h * 3600 + m * 60 + s}s")
                self.assertIn(passage["lines"][0], (kb.ROOT / hit["transcript_path"]).read_text())

    def test_introductory_passage_contains_the_explanation(self):
        for query, expected in [
            ("自注意力", "考慮全部的輸入"),
            ("attention", "理解上下文"),
            ("注意力機制", "理解上下文"),
        ]:
            with self.subTest(query=query):
                top = kb.search(query, limit=1)["results"][0]
                passage = top["passages"][0]
                self.assertIn(expected, "".join(passage["lines"]))
                source = (kb.ROOT / top["transcript_path"]).read_text()
                self.assertIn("\n".join(passage["lines"]), source)
                self.assertTrue(passage["lines"][-1].startswith(f"- [{passage['end']}]"))
        flash = kb.search("flash attention", limit=1)["results"][0]
        self.assertIn("flash attention", flash["title"].lower())

    def test_english_term_in_mixed_captions(self):
        tokens = kb.tokenize_query("attention")
        self.assertTrue(kb.matches_transcript("這個Attention的作用", tokens))
        self.assertTrue(kb.matches_transcript("Self-Attention", tokens))
        self.assertFalse(kb.matches_transcript("SashAttention", tokens))
        self.assertTrue(kb.matches_transcript("FlashAttention", kb.tokenize_query("flash attention")))

    def test_invalid_cli_requests_cannot_start_an_unbounded_sync(self):
        for argv in (["sync-transcripts", "--limit", "0"], ["search", "AI", "--limit", "-1"],
                     ["build-brief", "　 "], ["graph", "query", "？"]):
            with self.subTest(argv=argv), patch("sys.stderr"), self.assertRaises(SystemExit) as cm:
                kb.parse_args(argv)
            self.assertEqual(cm.exception.code, 2)

    def test_teaching_cases_reach_explanations(self):
        for query, video, times in [
            ("為什麼照抄原句也能在改寫測驗中拿高分？", "dWQVY_h0YXU", {"00:21:09"}),
            ("Parrot", "dWQVY_h0YXU", {"00:21:09"}),
            ("鸚鵡模型", "dWQVY_h0YXU", {"00:21:09"}),
            ("小金改論文", "VqB8zMujdjM", {"00:17:26", "00:17:54"}),
            ("論文回饋", "VqB8zMujdjM", {"00:17:26", "00:17:54"}),
        ]:
            with self.subTest(query=query):
                result = kb.search(query, limit=1)
                top = result["results"][0]
                self.assertEqual(video, top["video_id"])
                for stamp in times:
                    self.assertTrue(any(p["start"] <= stamp <= p["end"] for p in top["passages"]), stamp)
                nodes = graph.query_graph(self.graph, {}, query, tokens=result["tokens"])["results"]
                self.assertEqual(nodes[0]["id"], f"video_{video}")

    def test_case_hints_are_one_way(self):
        for aliases, hints in kb.COURSE_CASE_HINTS.items():
            with self.subTest(title=hints[0]):
                self.assertTrue(set(aliases).isdisjoint(kb.tokenize_query(hints[0])))

    def test_distinct_chinese_concepts(self):
        for label in ("語音合成", "語音辨識", "自我成長", "自我修正"):
            self.assertEqual(self.graph.nodes[f"concept_{label}"]["label"], label)

    def test_title_matching(self):
        for title in ("AI 能自我修正嗎？從 workflow 到 reasoning", "Tensorflow"):
            self.assertNotIn("diffusion-and-generation", kb.infer_topics(title))
        self.assertIn("diffusion-and-generation", kb.infer_topics("Flow-based Generative Model"))


class SyncTests(unittest.TestCase):
    def test_block_stops_batch_and_preserves_cache(self):
        videos = kb.metadata_entries()[:3]
        with TemporaryDirectory() as temp:
            root = Path(temp)
            index = root / "index.json"
            old = {videos[0]["video_id"]: {"status": "fetched", "language": "zh-TW"}}
            kb.save_json(index, {"videos": old})
            cached = root / (videos[0]["video_id"] + ".md")
            cached.write_text("cached")
            with (
                patch.object(kb, "TRANSCRIPTS_DIR", root),
                patch.object(kb, "TRANSCRIPT_INDEX_PATH", index),
                patch.object(kb, "ensure_dirs"),
                patch.object(kb, "append_log_entry"),
                patch.object(kb, "fetch_transcript", return_value=(None, None, "IpBlocked")) as fetch,
            ):
                kb.sync_transcripts(3, None, True, kb.DEFAULT_LANGUAGES)
                fetch.assert_called_once_with(videos[0]["video_id"], kb.DEFAULT_LANGUAGES)
                self.assertEqual(kb.transcript_index()["videos"], old)
                self.assertEqual(cached.read_text(), "cached")


if __name__ == "__main__":
    unittest.main()
