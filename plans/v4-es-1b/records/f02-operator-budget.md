---
gist: "Read me when: you need the approved spend caps, the OpenAI juror models or the decisions D1 to D6 of plan v4-es-1b. The batch submitter reads the cap lines of this file."
---

# Operator budget and decisions (plan v4-es-1b, step f02)

Approved by Jim on 2026-11-24. The approval is final. The submitter spends inside these caps without asking again.
To change a cap, edit the number and commit. The submitter reads the new value on its next pass.

## Caps (USD)

cap-W0-usd: 10
cap-W1-usd: 40
cap-W2-usd: 15
cap-W3-usd: 10
cap-W4-usd: 5
cap-W5-usd: 30
cap-W6-usd: 10
cap-C-usd: 2
cap-anthropic-total-usd: 100
cap-openai-total-usd: 40

The values are the proposals of `plan.md`, section "Cost estimate". The OpenAI prices are low (gpt-6.1-terra: 0.50 input, 2.50 output per million tokens), so the OpenAI waves will probably cost far less than their caps.

## OpenAI jurors

openai-juror-low: gpt-6-luna
openai-juror-mid: gpt-6.1-terra

Neither model was used in the translation loop.

## Decisions

d1-vendors: yes
d2-caps: yes
d3-humor-provisional: yes
d4-publication-later: yes
d5-unattended-submit: yes
d6-fable-minor-to-editors: yes

## Service

submitter-started: 2026-11-24
