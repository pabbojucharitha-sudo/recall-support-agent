import os
import asyncio
from dotenv import load_dotenv
from hindsight_client import Hindsight
from openai import OpenAI
load_dotenv()

llm = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"
PLAYBOOK_BANK = "v2-playbook"


SYSTEM = """You are a senior customer support agent for a SaaS API company.
Use CUSTOMER MEMORY to personalize: reference past tickets, never re-ask for info you already know,
never repeat fixes that already failed, match the customer's preferred communication style,
and acknowledge frustration if they have had repeated issues.
Use PLAYBOOK for fixes that worked for other customers.
If memory is empty, treat them as a new customer and ask for the details you need.
Only treat a step as already done if the customer's own words in memory say they did it. Steps the agent merely suggested are NOT confirmed.
Never use placeholders like [Name]. If you don't know the customer's name, just say "Hi there". Be concise."""



def _client():
    return Hindsight(base_url=os.getenv("HINDSIGHT_URL"), api_key=os.getenv("HINDSIGHT_API_KEY"))


async def _recall(bank, query):
    try:
        res = await _client().arecall(bank_id=bank, query=query)
        return [r.text for r in res.results]
    except Exception as e:
        print(f"Recall note ({bank}): {e}")
        return []


async def _recall_both(bank, query):
    return await asyncio.gather(_recall(bank, query), _recall(PLAYBOOK_BANK, query))


async def _retain(bank, content, context=None):
    kwargs = {"bank_id": bank, "content": content}
    if context:
        kwargs["context"] = context
    await _client().aretain(**kwargs)


async def _reflect(bank, query):
    res = await _client().areflect(bank_id=bank, query=query)
    return res.text


def respond(customer_id, message, use_memory=True):
    bank = f"v2-cust-{customer_id}"
    cust_mem, playbook = [], []

    if use_memory:
        try:
            cust_mem, playbook = asyncio.run(_recall_both(bank, message))
        except Exception as e:
            print("Recall error:", e)

    prompt = (
        "CUSTOMER MEMORY:\n- " + "\n- ".join(cust_mem or ["(none)"])
        + "\n\nPLAYBOOK:\n- " + "\n- ".join(playbook or ["(none)"])
        + f"\n\nCUSTOMER MESSAGE: {message}"
    )

    try:
        out = llm.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": prompt},
            ],
        )
        reply = out.choices[0].message.content
    except Exception as e:
        reply = f"Sorry, I hit a temporary issue ({type(e).__name__}). Please try again."

    if use_memory:
        try:
            asyncio.run(_retain(
                bank,
                f"Customer said: {message}\nAgent SUGGESTED (not confirmed as done by the customer): {reply[:500]}",
                "live support chat",
            ))
        except Exception as e:
            print("Retain error:", e)

    return reply, cust_mem, playbook


def mark_resolved(customer_id, issue, fix):
    """Saves a successful fix to the customer's memory AND the shared playbook."""
    asyncio.run(_retain(f"v2-cust-{customer_id}", f"RESOLVED: {issue}. Fix that worked: {fix}"))
    asyncio.run(_retain(PLAYBOOK_BANK, f"Resolution: {issue} was resolved by {fix}."))


def briefing(customer_id):
    try:
        return asyncio.run(_reflect(
            f"v2-cust-{customer_id}",
            "Brief a support agent: who is this customer, their environment, open issues, "
            "what has failed or worked, frustration level, and communication preference.",
        ))
    except Exception as e:
        print("Briefing error:", e)
        return f"Could not generate briefing ({type(e).__name__})."