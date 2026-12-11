#!/usr/bin/env python3
"""Align a known transcript to a single utterance and print timings in seconds."""

import argparse
import wave

from pocketsphinx import Decoder


def decode(decoder, samples):
    decoder.start_utt()
    decoder.process_raw(samples, full_utt=True)
    decoder.end_utt()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("audio", help="16 kHz, mono, 16-bit PCM WAV file")
parser.add_argument("transcript", help="Quoted transcript with words in the dictionary")
parser.add_argument("--states", action="store_true", help="Include state timings")
args = parser.parse_args()

with wave.open(args.audio, "rb") as audio:
    if (
        audio.getnchannels() != 1
        or audio.getsampwidth() != 2
        or audio.getframerate() != 16000
    ):
        parser.error("expected a 16 kHz, mono, 16-bit PCM WAV file")
    samples = audio.readframes(audio.getnframes())

decoder = Decoder(lm=None, bestpath=False)
decoder.set_align_text(args.transcript)
decode(decoder, samples)  # Find word boundaries.
decoder.set_alignment()
decode(decoder, samples)  # Align phones and states within each word.

frame_rate = decoder.config["frate"]


def print_entry(entry, indent=""):
    start = entry.start / frame_rate
    end = (entry.start + entry.duration) / frame_rate
    print(f"{indent}{entry.name} {start:.3f} {end:.3f}")


for word in decoder.get_alignment():
    print_entry(word)
    for phone in word:
        print_entry(phone, "  ")
        if args.states:
            for state in phone:
                print_entry(state, "    ")
