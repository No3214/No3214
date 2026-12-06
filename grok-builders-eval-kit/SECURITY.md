# Security policy

Do not publish secrets, API keys, private Preuvance source, customer data, or exploit details in issues.

For a vulnerability in this evaluation kit, use GitHub private vulnerability reporting if enabled. Otherwise, open a minimal issue containing no exploit payload or sensitive data and request a private reporting channel.

The live adapter reads XAI_API_KEY from the environment, never writes it to reports, and suppresses provider error bodies. Do not run live evaluations against private or customer evidence.