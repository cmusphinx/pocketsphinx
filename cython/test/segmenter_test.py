"""Tests for speech segmentation at the end of a PCM stream."""

from io import BytesIO
from pathlib import Path
from unittest import TestCase

from pocketsphinx import Segmenter


class SegmenterTest(TestCase):
    def test_speech_ending_at_eof(self):
        # Use a slice of the recorded speech with the last frame still voiced.
        data = Path(__file__).resolve().parents[2] / "test/data/goforward.raw"
        pcm = data.read_bytes()

        for tail_bytes in (0, 10):
            with self.subTest(tail_bytes=tail_bytes):
                segmenter = Segmenter(sample_rate=16000)
                prefix = pcm[: 40 * segmenter.frame_bytes + tail_bytes]
                segment, = segmenter.segment(BytesIO(prefix))
                start_byte = 2 * round(segment.start_time * segmenter.sample_rate)

                self.assertAlmostEqual(
                    segment.end_time, len(prefix) / (2 * segmenter.sample_rate)
                )
                self.assertEqual(segment.pcm, prefix[start_byte:])

    def test_frame_aligned_silence(self):
        segmenter = Segmenter()
        silence = bytes(40 * segmenter.frame_bytes)
        self.assertEqual(list(segmenter.segment(BytesIO(silence))), [])
