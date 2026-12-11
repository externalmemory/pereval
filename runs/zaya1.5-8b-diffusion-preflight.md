# Preflight, zaya1.5-8b-diffusion, 2026-12-11T12:35:59.726333+00:00

loaded_context_length: 131072  max_context_length: 131072  quantization: Q4_K_M  state: loaded
health completion: '7' in 1.02s, usage {'prompt_tokens': 27, 'completion_tokens': 18, 'total_tokens': 45, 'completion_tokens_details': {'reasoning_tokens': 14}}
overflow probe rejected after 0.16s: {"error":"Engine protocol predict request returned 400: {\"error\":{\"code\":400,\"message\":\"request (146784 tokens) exceeds the available context size (131072 tokens), try increasing it\",\"type\":\"exceed_context_size_error\",\"n_prompt_tokens\":146784,\"n_ctx\":131072}}"}
-> Stop at Limit in force; no silent truncation.
