# استفاده از ایمیج پایه رسمی vLLM
FROM docker.arvancloud.ir/vllm/vllm-openai:v0.4.2

# ۱. نصب lmcache
# ۲. اصلاح نسخه numpy برای جلوگیری از خطای ModuleNotFoundError
# ۳. اصلاح نسخه transformers برای سازگاری با PyTorch 2.3
RUN pip install --no-cache-dir lmcache && \
    pip install --no-cache-dir "numpy<2.0" "transformers==4.41.2" "lm-format-enforcer==0.10.1"

# تنظیم پوشه کاری
WORKDIR /app
