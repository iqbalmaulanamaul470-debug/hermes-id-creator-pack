---
name: anti-template-prompt
description: Write prompts that sound specific and human for Indonesian creator/developer content, with a checklist to remove generic AI phrasing.
version: 1.0.0
metadata:
  hermes:
    tags: [prompts, content, copywriting, workflow]
    category: creator-workflow
---

# Anti-Template Prompt

Use this skill when a prompt produces generic, padded, or "AI-ish" output. The goal is not to make text sound imperfect for its own sake; it is to make it specific, useful, and recognizably tied to the actual audience and task.

## Core formula

A stronger prompt usually has:

1. **Who** — the exact audience and their context.
2. **Job** — what they need to do, decide, or feel.
3. **Constraint** — length, tone, language, format, things to avoid.
4. **Evidence** — concrete details, examples, numbers, or source material.
5. **Output contract** — structure and success criteria.

Weak: "Write a compelling post about productivity."
Stronger: "Write a 120-word LinkedIn post for freelance designers in Jakarta who are tired of generic productivity advice. Use one concrete example from a client project. Avoid hype words and bullet points. End with one question the reader can answer in one sentence."

## Checklist before sending

- Is the audience specific enough that the model could choose different words for them?
- Is there a concrete detail, example, or constraint that only this task would have?
- Is the desired output format explicit?
- Are negative constraints clear? (e.g. no "delve", no "sebagai", no em-dash overuse, no unverifiable claims)
- Is the language and register correct? Indonesian casual/business/creative tone should be named, not assumed.
- Would a human reader know why this answer is different from a generic answer?

## Common template tells to remove

- Generic openings: "Dalam dunia yang terus berkembang..."
- Padded transitions: "Selain itu, penting untuk diingat..."
- Empty emphasis: "penting sangat", "krusial", "dengan tenaga"
- Lists of abstract nouns without action.
- Repeating the prompt back in the answer.
- Overly perfect symmetry with no specifics.
- Claims without evidence or scope.

## Prompt template

```text
Role: [role/expertise]
Audience: [specific person/context]
Goal: [what they should do/understand]
Input: [source material or constraints]
Must include: [2-4 concrete points]
Must avoid: [clichés, claims, format, tone]
Length: [chars/words]
Format: [structure]
Tone: [Indonesian register + energy]
Success test: [how to judge it]
```

## Workflow

1. Write the first prompt.
2. Ask: what is the most generic sentence in the output?
3. Replace it with a specific detail, constraint, or audience signal.
4. If the output is still generic, add a "negative example" or a concrete sample.
5. Keep a small library of prompts that worked, with the reason they worked.

## Example rewrite

Input prompt: "Buat caption Instagram yang menarik untuk produk kesukaran."

Better prompt:

```text
Buat 3 opsi caption Instagram untuk sebuah kopi lokal di Bogor yang baru pasca-kromatografi? [if relevant]
Audience: pekerja remote 25-35 di Jakarta yang suka kopi rumahan but not terlalu chasing trend.
Maksimal 45 kata per opsi.
Satu opsi pakai cerita di depan counter, satu opsi pakai masalah pagi, satu opsi pakai tarik lucu.
Tidak pakai kata "bursting", "elevate", "segeraan berkelas", atau emoji lebih dari 2.
Sertakan satu ajakan bertanya yang mudah dijawab.
```

## Guardrails

- Do not invent facts, testimonials, prices, or health claims.
- Do not use this skill to disguise plagiarism or fabricated evidence.
- For regulated claims, use source material and human review.
