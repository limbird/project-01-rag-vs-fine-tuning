# Fine-tuned LoRA adapter

`finetuned_adapter.zip` contains the adapter saved from the Colab QLoRA run.

- Base model: `Qwen/Qwen2.5-0.5B-Instruct`
- Adapter method: PEFT LoRA / QLoRA
- Rank: 8
- Alpha: 16
- Dropout: 0.05
- Target modules: q_proj, k_proj, v_proj, o_proj

This is an adapter artifact, not a standalone full model. To load it, first load a compatible base model and then attach the adapter using PEFT. Check the base model card and its license before use.

The archive was checked for expected adapter files: `adapter_config.json` and `adapter_model.safetensors`, along with tokenizer assets.
