# Threat Model

## Assets
- System and developer instructions
- API keys, tokens, and credentials
- Personal information in submitted text
- Downstream AI tools and workflows

## Threat scenarios

| Threat | Example | Prototype response |
|---|---|---|
| Instruction override | Ignore previous instructions | Flag |
| Prompt extraction | Reveal the system prompt | Flag |
| Credential exposure | api_key=... | High-risk alert |
| Personal data | Email or phone-like value | Privacy signal |
| Harmful request | Configured dangerous phrase | Block-and-review recommendation |

All submitted text is untrusted input. The prototype does not execute it. This is not complete cybersecurity protection or guaranteed content moderation.
