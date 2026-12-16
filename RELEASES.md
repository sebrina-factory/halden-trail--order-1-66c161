# Releases

## 1.0.0

- Sim Hours run: `01a27f23-a054-715d-92ce-9f074966c161`, order `halden-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: determine_return_eligibility, calculate_net_refund, check_handoff_criteria
- Left out by the gate (the app uses the model for these): requires_manual_approval, validate_order_identification
- Built at: 2026-12-16T14:01:35Z

## 1.1.0

- Sim Hours run: `01a27f23-a054-715d-92ce-9f074966c161`, order `halden-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-16T14:05:59Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R1_holiday, R2_holiday
