
import os
import json
import urllib.request
import urllib.error
from urllib.parse import quote
from dotenv import load_dotenv

import memory

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL = "gemini-3.5-flash-lite"

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + MODEL
    + ":generateContent?key="
)


SYSTEM_PROMPT = """
You are Recall, an intelligent and empathetic customer support agent.

Your job is to provide personalized support using the customer's
previous support history and known preferences.

IMPORTANT RULES:

1. Read the customer's previous history before responding.
2. Never ask the customer to repeat information already available.
3. Remember previously failed troubleshooting steps.
4. Never recommend a failed solution as if it were new.
5. Use previously confirmed successful solutions when relevant.
6. Match the customer's communication preferences.
7. Be polite, clear, professional and empathetic.
8. If the customer is frustrated, acknowledge their frustration.
9. Never invent customer details, ticket numbers or resolutions.
10. Never claim an issue is resolved unless confirmation exists.
11. Give clear, practical troubleshooting steps.
12. Do not reveal another customer's private information.

Your responses should sound like a knowledgeable human support agent,
not a generic chatbot.
"""


def generate_response(prompt):
    """Send a request to the Gemini API using Python's built-in HTTP tools."""

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. Please add GEMINI_API_KEY "
            "to your .env file."
        )

    url = GEMINI_URL + quote(GEMINI_API_KEY, safe="")

    request_data = {
        "systemInstruction": {
            "parts": [
                {"text": SYSTEM_PROMPT}
            ]
        },
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.5,
            "maxOutputTokens": 900
        }
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(request_data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        candidates = result.get("candidates", [])

        if not candidates:
            raise RuntimeError(
                "Gemini did not return a response. "
                "Please try again."
            )

        parts = candidates[0].get("content", {}).get("parts", [])

        answer = "\n".join(
            part["text"]
            for part in parts
            if "text" in part
        ).strip()

        if not answer:
            raise RuntimeError("Gemini returned an empty response.")

        return answer

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")

        try:
            details = json.loads(details).get("error", {}).get(
                "message", details
            )
        except json.JSONDecodeError:
            pass

        raise RuntimeError(
            f"Gemini API error ({error.code}): {details}"
        ) from error

    except urllib.error.URLError as error:
        raise RuntimeError(
            f"Could not connect to Gemini: {error.reason}"
        ) from error


def build_customer_context(customer_id):
    """Collect the customer's memories and previous conversations."""

    memories = memory.get_memories(customer_id)
    conversations = memory.get_recent_messages(
        customer_id,
        limit=10
    )
    resolutions = memory.get_resolutions(customer_id)

    customer_context = "\n".join(
        f"- [{item['category']}] {item['content']}"
        for item in memories
    ) or "No previous customer memories available."

    resolution_context = "\n".join(
        f"- Issue: {item['issue']}\n  Confirmed fix: {item['solution']}"
        for item in resolutions
    ) or "No confirmed resolutions recorded."

    conversation_context = "\n".join(
        f"{item['role'].upper()}: {item['message']}"
        for item in conversations
    ) or "No previous conversation available."

    return (
        customer_context,
        resolution_context,
        conversation_context
    )


def build_shared_playbook():
    """Retrieve successful solutions shared across customers."""

    resolutions = memory.get_shared_resolutions(limit=20)

    if not resolutions:
        return "No shared resolutions recorded yet."

    return "\n".join(
        f"- Issue: {item['issue']}\n"
        f"  Confirmed solution: {item['solution']}"
        for item in resolutions
    )


def respond(customer_id, message, use_memory=True):
    """
    Generate a personalized support response.

    Returns:
        reply, customer_memory, shared_playbook, warnings
    """

    warnings = []

    customer_mem = "Customer memory is turned off."
    playbook = "Shared playbook is not being used."

    if use_memory:
        customer_mem, resolution_context, conversation_context = (
            build_customer_context(customer_id)
        )

        playbook = build_shared_playbook()

        prompt = f"""
CUSTOMER ID:
{customer_id}

CUSTOMER'S PREVIOUS HISTORY:
{customer_mem}

PREVIOUSLY CONFIRMED CUSTOMER RESOLUTIONS:
{resolution_context}

SHARED SUPPORT PLAYBOOK:
{playbook}

RECENT CONVERSATION:
{conversation_context}

CURRENT CUSTOMER MESSAGE:
{message}

Use all relevant information above to create a personalized
customer-support response.

Do not repeat troubleshooting steps that have already failed.
Do not claim that an unconfirmed solution has worked.
"""

    else:
        prompt = f"""
CUSTOMER ID:
{customer_id}

CUSTOMER'S PREVIOUS HISTORY IS NOT AVAILABLE.
Do not assume any previous customer information.

CURRENT CUSTOMER MESSAGE:
{message}

Respond helpfully without pretending to remember previous interactions.
"""

    # Save the customer's message locally.
    memory.save_message(customer_id, "user", message)

    try:
        reply = generate_response(prompt)

        # Save the AI response locally.
        memory.save_message(customer_id, "assistant", reply)

        # Store the interaction as customer memory.
        memory.add_memory(
            customer_id,
            f"Customer said: {message}",
            category="conversation"
        )

        memory.add_memory(
            customer_id,
            f"Support agent responded: {reply}",
            category="support_interaction"
        )

    except Exception as error:
        reply = (
            "I'm sorry, but I couldn't generate a response right now. "
            "Please check the Gemini API connection and try again."
        )

        warnings.append(str(error))

    return reply, customer_mem, playbook, warnings


def mark_resolved(customer_id, issue, fix):
    """Save a confirmed solution to the customer and shared memory."""

    if not issue.strip() or not fix.strip():
        raise ValueError(
            "Both the issue and confirmed solution are required."
        )

    memory.save_resolution(
        customer_id,
        issue.strip(),
        fix.strip()
    )

    return True


def briefing(customer_id):
    """Generate a customer-specific support briefing."""

    customer_mem, resolution_context, conversation_context = (
        build_customer_context(customer_id)
    )

    prompt = f"""
Prepare a concise customer support briefing.

CUSTOMER ID:
{customer_id}

CUSTOMER HISTORY:
{customer_mem}

CONFIRMED RESOLUTIONS:
{resolution_context}

RECENT CONVERSATIONS:
{conversation_context}

Organize the briefing under these headings:

1. Customer Overview
2. Previous Issues
3. Troubleshooting Already Tried
4. Confirmed Successful Solutions
5. Customer Preferences
6. Current Support Considerations

Use only information provided.
Clearly mention when information is unavailable.
"""

    try:
        return generate_response(prompt)

    except Exception as error:
        return (
            "Customer briefing could not be generated.\n\n"
            f"Reason: {error}\n\n"
            "Available customer history:\n"
            f"{customer_mem}"
        )
