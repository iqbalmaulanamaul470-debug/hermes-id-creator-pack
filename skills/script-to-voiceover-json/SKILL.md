---
name: script-to-voiceover-json
description: Convert a voiceover script into timestamped JSON segments for TTS or editing, with tone, pace, and timecode fields.
version: 1.0.0
metadata:
  hermes:
    tags: [voiceover, tts, scripting, video]
    category: creator-workflow
---

# Script to Voiceover JSON

Use this skill when a script needs to be turned into structured voiceover segments: text, start time, duration, timecode, tone notes, and optional pause markers. The output should be useful for TTS, an editor, or a handoff to another agent.

## Output contract

Return a JSON object like:

```json
{
  "schema": "voiceover-segments/v1",
  "language": "id-ID",
  "voice": "default",
  "wpm": 140,
  "segments": [
    {
      "index": 1,
      "start": 0.0,
      "duration": 4.2,
      "text": "Halo, selamat datang di channel ini.",
      "timecode": "00:00:00",
      "tone": "friendly",
      "notes": null
    }
  ],
  "total_duration": 4.2
}
```

Rules:

- `index` starts at 1.
- `start` and `duration` are seconds, numeric.
- `timecode` is `HH:MM:SS` (or `HH:MM:SS:FF` if the editor uses frames; state the format).
- Do not overlap segments unless the script explicitly has overlapping voice/music.
- Keep text close to the spoken script; do not add claims or jokes that are not in the source.
- If the source has pauses or directions, preserve them in `notes` or split segments.

## Conversion steps

1. Split the script into natural spoken units: paragraphs, sentences, or pre-written VO lines.
2. Count words (Indonesian contractions and abbreviations still count roughly as words).
3. Estimate duration with `duration = words / wpm * 60`. Add a small pause between segments if the style needs it.
4. Accumulate `start` times.
5. Preserve headings/notes as `notes` or separate metadata, not as spoken text unless the script says to read them.
6. Validate: total duration equals the sum of durations, no negative times, indices sequential.

## Tone and pace

Ask for:

- `wpm` (words per minute). A natural Indonesian narration often lands around 130–160 WPM; use the client's spec if given.
- Tone per segment: `friendly`, `professional`, `energetic`, `documentary`, `playful`.
- Pauses: `--` or `[pause 0.5s]` in the source can become `notes` or a short gap.
- Pronunciation notes for names/brand words; put them in `notes` for the TTS/engraver.

## Example input

```text
Selamat datang. Di video ini kita akan lihat tiga hal sederhana yang bisa dilakukan hari ini.
Pertama, siapkan ruang kerja Anda.
Kedua, pilih satu prioritas saja.
Ketiga, kerjakan 25 menit pertama tanpa notifikasi.
```

Example output should have three segments with sequential timestamps and a total equal to the sum.

## Script helper

The repo includes `scripts/script_to_voiceover.py`. It uses a simple words-per-minute estimate and is intended as a starting point, not a prosody engine.

```bash
python3 scripts/script_to_voiceover.py script.txt --wpm 140 --out voiceover.json
```

## Guardrails

- Do not auto-generate claims, data, or creative content that is not in the source.
- If timing must be exact (broadcast, ads, captions), verify with the actual TTS/editor; estimates are not final.
- Respect platform ad limits and copyright/licensing for music/voice.
