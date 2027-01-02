
import time

from examples.llm import chat, request_scope, text


# ==========================================
# 1. MODEL CONFIGURATION
# ==========================================

PRIMARY_MODEL = "gemini/gemini-3.8-flash"
FALLBACK_MODEL = "gemini/gemini-3.5-flash-lite"

MAX_ATTEMPTS = 3
INITIAL_DELAY = 1


# ==========================================
# 2. CONVERSATION HISTORY
# ==========================================

SYSTEM_PROMPT = {
    "role": "system",
    "content": "Bạn là một trợ lý AI hữu ích. Hãy trả lời bằng tiếng Việt."
}

messages = [SYSTEM_PROMPT.copy()]


# ==========================================
# 3. STATISTICS
# ==========================================

stats = {
    "total_requests": 0,
    "successful_requests": 0,
    "failed_requests": 0,

    "api_attempts": 0,
    "successful_api_calls": 0,
    "failed_api_calls": 0,

    "retries": 0,
    "fallback_attempts": 0,

    "input_tokens": 0,
    "output_tokens": 0,

    "total_latency": 0.0
}


# ==========================================
# 4. ERROR HANDLING
# ==========================================

def get_error_status(error):
    """Lấy HTTP status code nếu exception có cung cấp."""

    status = getattr(error, "status_code", None)

    if status is None:
        response = getattr(error, "response", None)
        status = getattr(response, "status_code", None)

    return status


def is_quota_error(error):
    """Kiểm tra lỗi hết quota hoặc billing."""

    message = str(error).lower()

    keywords = [
        "quota exceeded",
        "quota_exceeded",
        "insufficient_quota",
        "billing",
        "resource_exhausted",
        "limit: 0"
    ]

    return any(keyword in message for keyword in keywords)


def is_retryable(error):
    """
    Chỉ retry lỗi tạm thời:
    - 408: Request Timeout
    - 429: Too Many Requests (nếu không phải hết quota)
    - 500, 502, 503, 504: Server errors
    - Timeout / Connection errors
    """

    status = get_error_status(error)

    if status in [408, 429, 500, 502, 503, 504]:
        if status == 429 and is_quota_error(error):
            return False

        return True

    error_name = type(error).__name__.lower()

    temporary_errors = [
        "timeout",
        "connection",
        "temporarily",
        "serviceunavailable"
    ]

    return any(
        keyword in error_name
        for keyword in temporary_errors
    )


def should_use_fallback(error):
    """
    Fallback khi:
    - Lỗi tạm thời sau khi đã retry hết.
    - Primary model trả về 404 (có thể model không tồn tại).

    Không fallback với lỗi authentication hoặc quota.
    """

    status = get_error_status(error)

    if status in [401, 403]:
        return False

    if status == 429 and is_quota_error(error):
        return False

    if status == 404:
        return True

    return is_retryable(error)


# ==========================================
# 5. CALL LLM
# ==========================================

def call_llm(messages, model):
    """Gọi LLM và lấy token usage."""

    with request_scope() as usage:
        answer = text(chat(messages, model=model))

    token_usage = {
        "input_tokens": usage.get("prompt", 0) or 0,
        "output_tokens": usage.get("completion", 0) or 0
    }

    return answer, token_usage


# ==========================================
# 6. RETRY WITH EXPONENTIAL BACKOFF
# ==========================================

def retry_call(messages, model, max_attempts=MAX_ATTEMPTS):
    """Thử gọi model nhiều lần nếu gặp lỗi tạm thời."""

    attempts = 0
    retries = 0
    last_error = None

    while attempts < max_attempts:

        attempts += 1
        stats["api_attempts"] += 1

        print(
            f"\n[Attempt {attempts}/{max_attempts}] "
            f"Calling {model}..."
        )

        try:
            answer, usage = call_llm(messages, model)

            stats["successful_api_calls"] += 1

            return {
                "success": True,
                "answer": answer,
                "usage": usage,
                "model": model,
                "attempts": attempts,
                "retries": retries,
                "error": None
            }

        except Exception as exc:
            last_error = exc
            stats["failed_api_calls"] += 1

            print(f"[ERROR] {exc}")

            # Không retry nếu lỗi không thể khắc phục bằng retry
            if not is_retryable(exc):
                break

            # Đã hết số lần thử
            if attempts >= max_attempts:
                break

            # Exponential Backoff: 1s, 2s, ...
            delay = INITIAL_DELAY * (2 ** (attempts - 1))

            retries += 1
            stats["retries"] += 1

            print(f"[RETRY] Waiting {delay}s...")
            time.sleep(delay)

    return {
        "success": False,
        "answer": None,
        "usage": None,
        "model": model,
        "attempts": attempts,
        "retries": retries,
        "error": last_error
    }

# ==========================================
# 7. RELIABLE CHAT: PRIMARY + FALLBACK
# ==========================================

def reliable_chat(messages):

    # Bước 1: Gọi Primary Model
    primary_result = retry_call(
        messages,
        PRIMARY_MODEL
    )

    total_attempts = primary_result["attempts"]
    total_retries = primary_result["retries"]

    # Primary thành công
    if primary_result["success"]:

        return {
            **primary_result,
            "total_attempts": total_attempts,
            "total_retries": total_retries,
            "fallback_used": False
        }

    # Không cần fallback nếu lỗi không phù hợp
    if not should_use_fallback(primary_result["error"]):

        return {
            **primary_result,
            "total_attempts": total_attempts,
            "total_retries": total_retries,
            "fallback_used": False
        }

    # Bước 2: Fallback Model
    print("\n[FALLBACK] Switching to fallback model...")

    stats["fallback_attempts"] += 1
    stats["api_attempts"] += 1
    total_attempts += 1

    try:
        answer, usage = call_llm(
            messages,
            FALLBACK_MODEL
        )

        stats["successful_api_calls"] += 1

        print("[SUCCESS] Fallback model responded.")

        return {
            "success": True,
            "answer": answer,
            "usage": usage,
            "model": FALLBACK_MODEL,
            "total_attempts": total_attempts,
            "total_retries": total_retries,
            "fallback_used": True,
            "error": None
        }

    except Exception as error:

        stats["failed_api_calls"] += 1

        print(f"[FALLBACK ERROR] {error}")

        return {
            "success": False,
            "answer": None,
            "usage": None,
            "model": FALLBACK_MODEL,
            "total_attempts": total_attempts,
            "total_retries": total_retries,
            "fallback_used": True,
            "error": error
        }


# ==========================================
# 8. DISPLAY STATISTICS
# ==========================================

def show_stats():

    print("\n========== STATISTICS ==========")

    print(f"Total Requests       : {stats['total_requests']}")
    print(f"Successful Requests  : {stats['successful_requests']}")
    print(f"Failed Requests      : {stats['failed_requests']}")

    print("--------------------------------")

    print(f"API Attempts         : {stats['api_attempts']}")
    print(f"Successful API Calls : {stats['successful_api_calls']}")
    print(f"Failed API Calls     : {stats['failed_api_calls']}")

    print(f"Retries              : {stats['retries']}")
    print(f"Fallback Attempts    : {stats['fallback_attempts']}")

    print("--------------------------------")

    print(f"Input Tokens         : {stats['input_tokens']}")
    print(f"Output Tokens        : {stats['output_tokens']}")

    print("--------------------------------")

    print(f"Total Latency        : {stats['total_latency']:.2f}s")

    if stats["total_requests"] > 0:
        avg_latency = (
            stats["total_latency"] / stats["total_requests"]
        )
    else:
        avg_latency = 0

    print(f"Average Latency      : {avg_latency:.2f}s")

    print("================================")


# ==========================================
# 9. MAIN CHAT LOOP
# ==========================================

def main():

    print("====================================")
    print("       RELIABLE LLM CHATBOT")
    print("====================================")

    print(f"Primary Model : {PRIMARY_MODEL}")
    print(f"Fallback Model: {FALLBACK_MODEL}")

    print("\nCommands: exit | clear | stats")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        # Exit
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Clear conversation history
        if user_input.lower() == "clear":

            messages.clear()
            messages.append(SYSTEM_PROMPT.copy())

            print("[INFO] Conversation history cleared.")
            continue

        # Show statistics
        if user_input.lower() == "stats":
            show_stats()
            continue

        # Add user message
        messages.append({
            "role": "user",
            "content": user_input
        })

        stats["total_requests"] += 1

        start_time = time.perf_counter()

        # Reliable LLM call
        result = reliable_chat(messages)

        latency = time.perf_counter() - start_time

        stats["total_latency"] += latency

        print("\n---------- REQUEST INFO ----------")
        print(f"Model Used    : {result['model']}")
        print(f"API Attempts  : {result['total_attempts']}")
        print(f"Retries       : {result['total_retries']}")
        print(f"Fallback Used : {result['fallback_used']}")
        print(f"Latency       : {latency:.2f}s")

        # Handle result
        if result["success"]:

            stats["successful_requests"] += 1

            stats["input_tokens"] += (
                result["usage"]["input_tokens"]
            )

            stats["output_tokens"] += (
                result["usage"]["output_tokens"]
            )

            messages.append({
                "role": "assistant",
                "content": result["answer"]
            })

            print("\nAssistant:", result["answer"])

        else:

            stats["failed_requests"] += 1

            # Remove unanswered user message
            messages.pop()

            print("\n[FAILED] The request could not be completed.")
            print("Please try again later.")

        print("----------------------------------")


# ==========================================
# 10. RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
