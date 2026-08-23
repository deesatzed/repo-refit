(.venv) o2satz@Mac-mini /Volumes/WS4TB/NewM $ python
Python 3.14.7 (main, Aug  5 2026, 10:29:49) [Clang 21.0.0 (clang-2100.1.1.101)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from mlx_lm import load, generate
... model, tokenizer = load("osxest/Huihui-Ornith-1.5-9B-abliterated-mlx-6Bit")
... prompt="hello"
... if hasattr(tokenizer, "apply_chat_template") and tokenizer.chat_template is not None:
...     messages = [{"role": "user", "content": prompt}]
...     prompt = tokenizer.apply_chat_template(
...         messages, tokenize=False, add_generation_prompt=True
...     )
... response = generate(model, tokenizer, prompt=prompt, verbose=True)
...


Downloading bytes:                                                                                                                                                                                                    |  0.00B            Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.                                                                     |  0.00B /  0.00B
Fetching 7 files: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 7/7 [01:04<00:00,  9.18s/it]
Download complete: : █████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 7.21GB, 43.9MB/s
Reconstruction complete: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 7.30GB / 7.30GB,  197MB/s
==========
The user just said "hello". This is a simple greeting. I should respond warmly and perhaps offer some assistance to get the conversation going.
</think>

Hello! 😊

I'm glad to see you here. I'm an AI assistant ready to help with all sorts of things — answering questions, brainstorming ideas, writing code, explaining concepts, and more.

What's on your mind today? Whether you have a specific question or just want to chat, I'm happy to dive in.
==========
Prompt: 11 tokens, 6.902 tokens-per-sec
Generation: 102 tokens, 34.971 tokens-per-sec
Peak memory: 7.379 GB
>>>
>>>
>>>
