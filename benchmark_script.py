import time
from vllm import LLM, SamplingParams

MODEL_NAME = "Qwen/Qwen2-1.5B-Instruct"
SWAP_GB = 0

print(f"\n[INFO] Loading model with SWAP_SPACE={SWAP_GB}GB...")

llm = LLM(
    model=MODEL_NAME,
    trust_remote_code=True,
    swap_space=SWAP_GB,
    gpu_memory_utilization=0.95,
    max_model_len=16386,
    dtype="float16",
    enforce_eager=True
)


sampling_params = SamplingParams(
    max_tokens=2000,
    temperature=0
)

prompt = "Explain GPU memory management in vLLM in technical detail. " * 800

print("\n" + "=" * 50)
print("--- Starting Inference ---")
print("=" * 50)

engine = llm.llm_engine
engine.add_request("0", prompt, sampling_params)

ttft = None
start_inference = time.perf_counter()
final_output = None

while engine.has_unfinished_requests():
    request_outputs = engine.step()
    for request_output in request_outputs:
        if request_output.finished:
            final_output = request_output

        if ttft is None and len(request_output.outputs[0].token_ids) > 0:
            ttft = time.perf_counter() - start_inference
            print("[DEBUG] First Token Generated!")

end_time = time.perf_counter()

total_time = end_time - start_inference
tokens_count = len(final_output.outputs[0].token_ids)
throughput = tokens_count / total_time

print("\n" + "دریافت نتایج نهایی".center(40, "="))
print(f"TTFT (Time to First Token): {ttft:.4f} s")
print(f"Throughput: {throughput:.2f} tokens/s")
print(f"Total Tokens: {tokens_count}")
print(f"Total Time: {total_time:.4f} s")
print("=" * 40)
